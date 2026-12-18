"""GCS-only soft-delete reconciliation pipeline."""

from __future__ import annotations

import structlog
from pydantic import BaseModel, Field, ValidationError

from photosphere.config import PhotosphereSettings
from photosphere.models.database import (
    ALBUMS_DB_FILENAME,
    DELETED_DB_FILENAME,
    MEDIA_DB_FILENAME,
    AlbumRecord,
    DeletedDatabase,
    MediaDatabase,
    MediaRecord,
    parse_gs_uri,
)
from photosphere.pipeline.common import (
    load_remote_media_db,
    serialize_media_db,
    verify_buckets,
)
from photosphere.progress import tqdm_progress, truncate_label
from photosphere.storage.gcs_client import (
    GCSStorageClient,
    StorageConflictError,
    StorageSyncError,
)

logger = structlog.get_logger(__name__)


class PlannedDeletion(BaseModel):
    """Single soft-deleted hash inspection or execution entry."""

    hash: str
    source_bucket_uri: str | None = None
    thumbnail_bucket_uri: str | None = None
    in_media_db: bool


class ReconcileSummary(BaseModel):
    """Counters and planned items returned by ReconcileDeletionsPipeline.run."""

    dry_run: bool = False
    requested: int = 0
    deleted_media_records: int = 0
    deleted_source_blobs: int = 0
    deleted_thumbnail_blobs: int = 0
    missing_records: int = 0
    cleaned_albums: int = 0
    planned_deletions: list[PlannedDeletion] = Field(default_factory=list)


def _parse_gs_uri_or_raise(uri: str) -> tuple[str, str]:
    try:
        return parse_gs_uri(uri)
    except ValueError as exc:
        raise StorageSyncError(str(exc)) from exc


def _deduplicate_preserving_order(hashes: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for digest in hashes:
        if digest not in seen:
            seen.add(digest)
            result.append(digest)
    return result


class ReconcileDeletionsPipeline:
    """Reconcile photosphere_deleted.json by deleting GCS blobs and DB references."""

    def __init__(
        self,
        settings: PhotosphereSettings,
        gcs_client: GCSStorageClient,
    ) -> None:
        self.settings = settings
        self.gcs = gcs_client

    def _reconcile_single_hash(
        self,
        sha1: str,
        db_records: dict[str, MediaRecord],
        summary: ReconcileSummary,
        *,
        dry_run: bool,
    ) -> None:
        rec = db_records.get(sha1)
        if rec is None:
            summary.missing_records += 1
            summary.planned_deletions.append(
                PlannedDeletion(hash=sha1, in_media_db=False)
            )
            return

        summary.planned_deletions.append(
            PlannedDeletion(
                hash=sha1,
                source_bucket_uri=rec.source_bucket_uri,
                thumbnail_bucket_uri=rec.thumbnail_bucket_uri,
                in_media_db=True,
            )
        )
        summary.deleted_media_records += 1
        if dry_run:
            summary.deleted_source_blobs += 1
            if rec.thumbnail_bucket_uri is not None:
                summary.deleted_thumbnail_blobs += 1
            return

        src_bkt, src_key = _parse_gs_uri_or_raise(rec.source_bucket_uri)
        if self.gcs.delete_blob(src_bkt, src_key, ignore_missing=True):
            summary.deleted_source_blobs += 1

        if rec.thumbnail_bucket_uri is not None:
            th_bkt, th_key = _parse_gs_uri_or_raise(rec.thumbnail_bucket_uri)
            if self.gcs.delete_blob(th_bkt, th_key, ignore_missing=True):
                summary.deleted_thumbnail_blobs += 1

        del db_records[sha1]

    def _commit_deleted_list(
        self,
        initial_deleted: list[str],
        initial_gen: int | None,
        reconciled_set: set[str],
    ) -> None:
        """Persist updated photosphere_deleted.json, retrying once on 412 conflict."""
        remaining = [h for h in initial_deleted if h not in reconciled_set]
        DeletedDatabase.model_validate(remaining)
        try:
            self.gcs.upload_json_atomic(
                self.settings.data_bucket,
                DELETED_DB_FILENAME,
                remaining,
                if_generation_match=initial_gen if initial_gen is not None else 0,
            )
        except StorageConflictError:
            latest_raw, latest_gen = self.gcs.download_json(
                self.settings.data_bucket, DELETED_DB_FILENAME, init_db=True
            )
            latest_validated = DeletedDatabase.model_validate(latest_raw or [])
            retried_remaining = [
                h for h in latest_validated.root if h not in reconciled_set
            ]
            DeletedDatabase.model_validate(retried_remaining)
            self.gcs.upload_json_atomic(
                self.settings.data_bucket,
                DELETED_DB_FILENAME,
                retried_remaining,
                if_generation_match=latest_gen if latest_gen is not None else 0,
            )

    def _commit_databases(
        self,
        db_records: dict[str, MediaRecord],
        db_gen: int | None,
        albums: list[AlbumRecord],
        albums_gen: int | None,
        initial_deleted: list[str],
        deleted_gen: int | None,
        reconciled_set: set[str],
        summary: ReconcileSummary,
    ) -> None:
        if summary.deleted_media_records > 0:
            serialized_db = serialize_media_db(db_records)
            MediaDatabase.model_validate(serialized_db)
            self.gcs.upload_json_atomic(
                self.settings.data_bucket,
                MEDIA_DB_FILENAME,
                serialized_db,
                if_generation_match=db_gen if db_gen is not None else 0,
            )

        if summary.cleaned_albums > 0:
            serialized_albums = [album.model_dump(mode="json") for album in albums]
            self.gcs.upload_json_atomic(
                self.settings.data_bucket,
                ALBUMS_DB_FILENAME,
                serialized_albums,
                if_generation_match=albums_gen if albums_gen is not None else 0,
            )

        self._commit_deleted_list(initial_deleted, deleted_gen, reconciled_set)

    def run(
        self,
        *,
        dry_run: bool = False,
        show_progress: bool = True,
    ) -> ReconcileSummary:
        """Delete GCS media/thumbnail blobs and prune DBs for marked hashes."""
        verify_buckets(self.gcs, self.settings, strict=not dry_run)

        deleted_raw, deleted_gen = self.gcs.download_json(
            self.settings.data_bucket, DELETED_DB_FILENAME, init_db=True
        )
        try:
            deleted_db = DeletedDatabase.model_validate(
                [] if deleted_raw is None else deleted_raw
            )
        except (ValidationError, TypeError) as exc:
            raise StorageSyncError(
                f"Invalid {DELETED_DB_FILENAME} in "
                f"gs://{self.settings.data_bucket}: {exc}"
            ) from exc
        target_hashes = _deduplicate_preserving_order(list(deleted_db.root))

        summary = ReconcileSummary(dry_run=dry_run, requested=len(target_hashes))
        if not target_hashes:
            logger.info("reconcile_deletions_finished", **summary.model_dump())
            return summary

        db_records, db_gen = load_remote_media_db(
            self.gcs, self.settings, init_db=False
        )
        albums_raw, albums_gen = self.gcs.download_json(
            self.settings.data_bucket, ALBUMS_DB_FILENAME, init_db=True
        )
        try:
            if albums_raw is not None and not isinstance(albums_raw, list):
                raise TypeError(
                    f"Expected JSON array in {ALBUMS_DB_FILENAME}, "
                    f"got {type(albums_raw).__name__}."
                )
            albums = [AlbumRecord.model_validate(item) for item in (albums_raw or [])]
        except (ValidationError, TypeError) as exc:
            raise StorageSyncError(
                f"Invalid {ALBUMS_DB_FILENAME} in "
                f"gs://{self.settings.data_bucket}: {exc}"
            ) from exc

        reconciled_set: set[str] = set()
        with tqdm_progress(
            target_hashes,
            desc="Reconcile",
            unit="file",
            total=len(target_hashes),
            enabled=show_progress,
        ) as pbar:
            for sha1 in pbar:
                pbar.set_postfix_str(truncate_label(sha1), refresh=True)
                self._reconcile_single_hash(sha1, db_records, summary, dry_run=dry_run)
                reconciled_set.add(sha1)

        for album in albums:
            filtered = [h for h in album.hashes if h not in reconciled_set]
            if len(filtered) != len(album.hashes):
                album.hashes = filtered
                summary.cleaned_albums += 1

        if not dry_run:
            self._commit_databases(
                db_records,
                db_gen,
                albums,
                albums_gen,
                list(deleted_db.root),
                deleted_gen,
                reconciled_set,
                summary,
            )

        logger.info("reconcile_deletions_finished", **summary.model_dump())
        return summary
