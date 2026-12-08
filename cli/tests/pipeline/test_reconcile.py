"""Unit tests for photosphere.pipeline.reconcile."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from photosphere.config import PhotosphereSettings
from photosphere.pipeline.common import (
    ALBUMS_DB_FILENAME,
    DELETED_DB_FILENAME,
    MEDIA_DB_FILENAME,
)
from photosphere.pipeline.reconcile import ReconcileDeletionsPipeline
from tests.conftest import make_gcs

HASH_1 = "a" * 40
HASH_2 = "b" * 40
HASH_3 = "c" * 40
HASH_MISSING = "d" * 40


def _seed_sample_dbs(
    gcs: Any,
    settings: PhotosphereSettings,
    *,
    deleted_hashes: list[str],
) -> None:
    media_db = {
        HASH_1: {
            "hash": HASH_1,
            "average_hash": None,
            "source_bucket_uri": f"gs://{settings.media_bucket}/2024/05/09/pic1.jpg",
            "thumbnail_bucket_uri": f"gs://{settings.media_bucket}/thumbnails/pic1.jpg",
            "file_type": "IMAGE",
            "created_at": "2024-05-09T12:00:00",
            "created_at_timestamp": 1715256000,
            "latitude": None,
            "longitude": None,
            "geohash": None,
            "label_indexes": [0],
            "caption_index": 0,
        },
        HASH_2: {
            "hash": HASH_2,
            "average_hash": None,
            "source_bucket_uri": f"gs://{settings.media_bucket}/2024/05/10/pic2.jpg",
            "thumbnail_bucket_uri": None,
            "file_type": "IMAGE",
            "created_at": "2024-05-10T12:00:00",
            "created_at_timestamp": 1715342400,
            "latitude": None,
            "longitude": None,
            "geohash": None,
            "label_indexes": [],
            "caption_index": None,
        },
    }
    albums = [
        {"name": "Trips", "hashes": [HASH_1, HASH_2]},
        {"name": "Untouched", "hashes": [HASH_2]},
    ]
    gcs.upload_json_atomic(settings.data_bucket, MEDIA_DB_FILENAME, media_db)
    gcs.upload_json_atomic(settings.data_bucket, ALBUMS_DB_FILENAME, albums)
    gcs.upload_json_atomic(settings.data_bucket, DELETED_DB_FILENAME, deleted_hashes)


def test_reconcile_dry_run_previews_without_mutating_gcs(
    cli_settings: PhotosphereSettings, tmp_path: Path
) -> None:
    gcs, media_bkt, _ = make_gcs()
    _seed_sample_dbs(gcs, cli_settings, deleted_hashes=[HASH_1, HASH_1, HASH_MISSING])

    src = tmp_path / "pic1.jpg"
    src.write_bytes(b"source-bytes")
    th = tmp_path / "thumb1.jpg"
    th.write_bytes(b"thumb-bytes")
    gcs.upload_blob(cli_settings.media_bucket, src, "2024/05/09/pic1.jpg")
    gcs.upload_blob(cli_settings.media_bucket, th, "thumbnails/pic1.jpg")

    summary = ReconcileDeletionsPipeline(cli_settings, gcs).run(
        dry_run=True, show_progress=False
    )
    assert summary.dry_run is True
    assert summary.requested == 2
    assert summary.deleted_media_records == 1
    assert summary.deleted_source_blobs == 1
    assert summary.deleted_thumbnail_blobs == 1
    assert summary.missing_records == 1
    assert summary.cleaned_albums == 1

    assert "2024/05/09/pic1.jpg" in media_bkt.objects
    assert "thumbnails/pic1.jpg" in media_bkt.objects
    media_raw, _ = gcs.download_json(cli_settings.data_bucket, MEDIA_DB_FILENAME)
    assert HASH_1 in media_raw
    deleted_raw, _ = gcs.download_json(cli_settings.data_bucket, DELETED_DB_FILENAME)
    assert deleted_raw == [HASH_1, HASH_1, HASH_MISSING]


def test_reconcile_deletes_blobs_prunes_dbs_and_handles_missing_blobs_idempotently(
    cli_settings: PhotosphereSettings, tmp_path: Path
) -> None:
    gcs, media_bkt, _ = make_gcs()
    _seed_sample_dbs(gcs, cli_settings, deleted_hashes=[HASH_1, HASH_MISSING])

    # Only upload source blob (thumbnail missing to test idempotency).
    src = tmp_path / "pic1.jpg"
    src.write_bytes(b"source-bytes")
    gcs.upload_blob(cli_settings.media_bucket, src, "2024/05/09/pic1.jpg")

    summary = ReconcileDeletionsPipeline(cli_settings, gcs).run(
        dry_run=False, show_progress=False
    )
    assert summary.dry_run is False
    assert summary.requested == 2
    assert summary.deleted_media_records == 1
    assert summary.deleted_source_blobs == 1
    assert summary.deleted_thumbnail_blobs == 0
    assert summary.missing_records == 1
    assert summary.cleaned_albums == 1
    assert "2024/05/09/pic1.jpg" not in media_bkt.objects

    media_raw, _ = gcs.download_json(cli_settings.data_bucket, MEDIA_DB_FILENAME)
    assert HASH_1 not in media_raw
    assert HASH_2 in media_raw

    albums_raw, _ = gcs.download_json(cli_settings.data_bucket, ALBUMS_DB_FILENAME)
    assert albums_raw == [
        {"name": "Trips", "hashes": [HASH_2]},
        {"name": "Untouched", "hashes": [HASH_2]},
    ]

    deleted_raw, _ = gcs.download_json(cli_settings.data_bucket, DELETED_DB_FILENAME)
    assert deleted_raw == []


def test_reconcile_retries_once_on_412_conflict_preserving_additions(
    cli_settings: PhotosphereSettings, tmp_path: Path
) -> None:
    gcs, _, _ = make_gcs()
    _seed_sample_dbs(gcs, cli_settings, deleted_hashes=[HASH_1])

    src = tmp_path / "pic1.jpg"
    src.write_bytes(b"source-bytes")
    gcs.upload_blob(cli_settings.media_bucket, src, "2024/05/09/pic1.jpg")

    original_upload = gcs.upload_json_atomic
    injected_conflict = False

    def _racy_upload(
        bucket_name: str,
        object_name: str,
        payload: object,
        *,
        if_generation_match: int | None = None,
    ) -> int | None:
        nonlocal injected_conflict
        if object_name == DELETED_DB_FILENAME and not injected_conflict:
            injected_conflict = True
            # Simulate app appending HASH_3 concurrently before CLI commits deleted list
            _, current_gen = gcs.download_json(bucket_name, DELETED_DB_FILENAME)
            original_upload(
                bucket_name,
                DELETED_DB_FILENAME,
                [HASH_1, HASH_3],
                if_generation_match=current_gen,
            )
        return original_upload(
            bucket_name,
            object_name,
            payload,
            if_generation_match=if_generation_match,
        )

    gcs.upload_json_atomic = _racy_upload  # type: ignore[method-assign]

    summary = ReconcileDeletionsPipeline(cli_settings, gcs).run(
        dry_run=False, show_progress=False
    )
    assert summary.deleted_media_records == 1
    assert injected_conflict is True

    deleted_raw, _ = gcs.download_json(cli_settings.data_bucket, DELETED_DB_FILENAME)
    assert deleted_raw == [HASH_3]


def test_reconcile_aborts_on_missing_media_db_or_invalid_albums(
    cli_settings: PhotosphereSettings,
) -> None:
    import pytest

    from photosphere.storage.gcs_client import StorageSyncError

    gcs, _, _ = make_gcs()
    gcs.upload_json_atomic(cli_settings.data_bucket, DELETED_DB_FILENAME, [HASH_1])
    with pytest.raises(StorageSyncError, match="not found"):
        ReconcileDeletionsPipeline(cli_settings, gcs).run(show_progress=False)

    gcs.upload_json_atomic(cli_settings.data_bucket, MEDIA_DB_FILENAME, {})
    gcs.upload_json_atomic(cli_settings.data_bucket, ALBUMS_DB_FILENAME, {"bad": 1})
    with pytest.raises(StorageSyncError, match="Expected JSON array"):
        ReconcileDeletionsPipeline(cli_settings, gcs).run(show_progress=False)
