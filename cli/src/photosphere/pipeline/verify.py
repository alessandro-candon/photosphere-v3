"""Headless remote database verification service."""

from __future__ import annotations

from pydantic import BaseModel, ValidationError

from photosphere.config import PhotosphereSettings
from photosphere.models.database import (
    ALBUMS_DB_FILENAME,
    CAPTIONS_DB_SUFFIX,
    DELETED_DB_FILENAME,
    LABELS_DB_SUFFIX,
    AlbumRecord,
    DeletedDatabase,
    KeyValueDictionary,
)
from photosphere.pipeline.common import (
    load_remote_kv_store,
    load_remote_media_db,
    verify_buckets,
)
from photosphere.storage.gcs_client import GCSStorageClient, StorageSyncError


class VerifyDbSummary(BaseModel):
    """Validated record counts returned by verify_remote_databases()."""

    media_count: int
    labels_count: int
    captions_count: int
    albums_count: int
    deleted_count: int


def verify_remote_databases(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    *,
    lang: str = "en",
) -> VerifyDbSummary:
    """Download and validate all four JSON databases from the Standard bucket."""
    verify_buckets(gcs, settings)

    db_records, _ = load_remote_media_db(gcs, settings, init_db=False)
    labels_store, _ = load_remote_kv_store(
        gcs,
        settings,
        f"{lang}_{LABELS_DB_SUFFIX}",
        allow_missing=False,
        flush=False,
    )
    captions_store, _ = load_remote_kv_store(
        gcs,
        settings,
        f"{lang}_{CAPTIONS_DB_SUFFIX}",
        allow_missing=False,
        flush=False,
    )
    albums_raw, _ = gcs.download_json(
        settings.data_bucket, ALBUMS_DB_FILENAME, init_db=True
    )
    deleted_raw, _ = gcs.download_json(
        settings.data_bucket, DELETED_DB_FILENAME, init_db=True
    )

    try:
        labels_db = KeyValueDictionary.model_validate(labels_store.store)
        captions_db = KeyValueDictionary.model_validate(captions_store.store)
        if albums_raw is not None and not isinstance(albums_raw, list):
            raise TypeError(
                f"Expected JSON array in {ALBUMS_DB_FILENAME}, "
                f"got {type(albums_raw).__name__}."
            )
        albums = [AlbumRecord.model_validate(item) for item in (albums_raw or [])]
        deleted_db = DeletedDatabase.model_validate(
            [] if deleted_raw is None else deleted_raw
        )
    except (ValidationError, TypeError) as exc:
        raise StorageSyncError(f"Invalid database schema in GCS: {exc}") from exc

    return VerifyDbSummary(
        media_count=len(db_records),
        labels_count=len(labels_db.root),
        captions_count=len(captions_db.root),
        albums_count=len(albums),
        deleted_count=len(deleted_db.root),
    )
