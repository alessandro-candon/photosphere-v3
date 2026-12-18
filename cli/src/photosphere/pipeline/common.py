"""Shared database sync, AI provider, and translation helpers for pipelines."""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING, Any

from pydantic import BaseModel, ValidationError

from photosphere.config import PhotosphereSettings
from photosphere.models.database import (
    ALBUMS_DB_FILENAME,
    CAPTIONS_DB_SUFFIX,
    DELETED_DB_FILENAME,
    LABELS_DB_SUFFIX,
    MEDIA_DB_FILENAME,
    MediaDatabase,
    MediaRecord,
)
from photosphere.storage.gcs_client import GCSStorageClient, StorageSyncError
from photosphere.storage.kv_store import KeyValueStore

if TYPE_CHECKING:
    from photosphere.ai.protocol import AIProvider
    from photosphere.ai.translator import OpusMTTranslator

__all__ = [
    "ALBUMS_DB_FILENAME",
    "CAPTIONS_DB_SUFFIX",
    "DELETED_DB_FILENAME",
    "LABELS_DB_SUFFIX",
    "MEDIA_DB_FILENAME",
    "TranslateSummary",
    "commit_media_and_english_dbs",
    "create_ai_provider",
    "load_remote_kv_store",
    "load_remote_media_db",
    "serialize_media_db",
    "sync_target_language_dictionaries",
    "verify_buckets",
]


class TranslateSummary(BaseModel):
    """Summary returned by sync_target_language_dictionaries()."""

    target_lang: str
    labels_translated: int = 0
    captions_translated: int = 0
    total_translated: int = 0


def verify_buckets(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    *,
    strict: bool = True,
) -> None:
    """Verify configured media and data GCS buckets match expected storage classes."""
    gcs.verify_bucket_classes(
        settings.media_bucket,
        settings.data_bucket,
        expected_media_class=settings.media_storage_class,
        expected_data_class=settings.data_storage_class,
        strict=strict,
    )


def serialize_media_db(db_records: dict[str, MediaRecord]) -> dict[str, Any]:
    """Serialize MediaRecord mapping into JSON-ready dict."""
    return {sha1: rec.model_dump(mode="json") for sha1, rec in db_records.items()}


def create_ai_provider(
    settings: PhotosphereSettings,
    *,
    loader: Callable[..., AIProvider] | None = None,
) -> AIProvider:
    """Instantiate the configured vision AI provider from runtime settings."""
    if loader is None:
        from photosphere.ai.protocol import load_optional_ai_provider

        loader = load_optional_ai_provider
    return loader(
        settings.device,
        dtype=settings.ai_dtype,
        cache_dir=settings.models_dir,
        max_image_size=settings.ai_max_image_size,
        provider_mode=settings.ai_provider,
        api_url=settings.ai_api_url,
        api_key=settings.ai_api_key,
        api_timeout=settings.ai_api_timeout,
        offline=settings.ai_offline,
    )


def load_remote_media_db(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    *,
    init_db: bool,
) -> tuple[dict[str, MediaRecord], int | None]:
    """Download and validate photosphere_database_cloud.json from GCS."""
    raw_db, generation = gcs.download_json(
        settings.data_bucket, MEDIA_DB_FILENAME, init_db=init_db
    )
    if raw_db is None:
        return {}, generation
    try:
        validated = MediaDatabase.model_validate(raw_db)
    except (ValidationError, TypeError) as exc:
        raise StorageSyncError(
            f"Invalid {MEDIA_DB_FILENAME} in gs://{settings.data_bucket}: {exc}"
        ) from exc
    return dict(validated.root), generation


def load_remote_kv_store(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    object_name: str,
    *,
    allow_missing: bool,
    flush: bool = True,
) -> tuple[KeyValueStore, int | None]:
    """Download a JSON dictionary from GCS into a local KeyValueStore."""
    local_path = settings.cache_dir / object_name
    raw, gen = gcs.download_json(
        settings.data_bucket, object_name, init_db=allow_missing
    )
    if raw is not None and not isinstance(raw, dict):
        raise StorageSyncError(
            f"Expected JSON object in gs://{settings.data_bucket}/{object_name}, "
            f"got {type(raw).__name__}."
        )
    try:
        store = KeyValueStore.from_mapping(local_path, raw, flush=flush)
    except (ValidationError, ValueError, TypeError) as exc:
        raise StorageSyncError(
            f"Invalid dictionary schema in "
            f"gs://{settings.data_bucket}/{object_name}: {exc}"
        ) from exc
    return store, gen


def commit_media_and_english_dbs(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    db_records: dict[str, MediaRecord],
    db_gen: int | None,
    en_labels: KeyValueStore,
    en_labels_gen: int | None,
    en_captions: KeyValueStore,
    en_captions_gen: int | None,
) -> tuple[int | None, int | None, int | None]:
    """Flush en_* dictionaries, validate media_db, and upload atomically to GCS."""
    serialized_db = serialize_media_db(db_records)
    MediaDatabase.model_validate(serialized_db)
    en_labels.flush_to_disk()
    en_captions.flush_to_disk()
    new_labels_gen = gcs.upload_json_atomic(
        settings.data_bucket,
        f"en_{LABELS_DB_SUFFIX}",
        en_labels.store,
        if_generation_match=en_labels_gen if en_labels_gen is not None else 0,
    )
    new_captions_gen = gcs.upload_json_atomic(
        settings.data_bucket,
        f"en_{CAPTIONS_DB_SUFFIX}",
        en_captions.store,
        if_generation_match=en_captions_gen if en_captions_gen is not None else 0,
    )
    new_db_gen = gcs.upload_json_atomic(
        settings.data_bucket,
        MEDIA_DB_FILENAME,
        serialized_db,
        if_generation_match=db_gen if db_gen is not None else 0,
    )
    return new_db_gen, new_labels_gen, new_captions_gen


def _translate_store(
    active_translator: Any,
    source_store: KeyValueStore,
    target_store: KeyValueStore,
    lang: str,
    *,
    show_progress: bool,
) -> int:
    from photosphere.ai.translator import OpusMTTranslator

    if isinstance(active_translator, OpusMTTranslator):
        return active_translator.translate_missing_entries(
            source_store, target_store, lang, show_progress=show_progress
        )
    return int(
        active_translator.translate_missing_entries(source_store, target_store, lang)
    )


def sync_target_language_dictionaries(
    gcs: GCSStorageClient,
    settings: PhotosphereSettings,
    en_labels: KeyValueStore | None = None,
    en_captions: KeyValueStore | None = None,
    *,
    translator: OpusMTTranslator | Any | None = None,
    target_lang: str | None = None,
    verify_bucket_classes: bool | None = None,
    show_progress: bool = True,
) -> TranslateSummary:
    """Translate missing en_ label/caption entries into target_lang and upload."""
    raw_lang = target_lang if target_lang is not None else settings.target_lang
    lang = raw_lang.strip().lower()
    if not lang:
        raise ValueError("target_lang must be a non-empty language code.")

    should_verify = (
        (en_labels is None or en_captions is None)
        if verify_bucket_classes is None
        else verify_bucket_classes
    )
    if should_verify:
        verify_buckets(gcs, settings)

    if lang == "en":
        return TranslateSummary(target_lang="en")

    if en_labels is None:
        en_labels, _ = load_remote_kv_store(
            gcs, settings, f"en_{LABELS_DB_SUFFIX}", allow_missing=False
        )
    if en_captions is None:
        en_captions, _ = load_remote_kv_store(
            gcs, settings, f"en_{CAPTIONS_DB_SUFFIX}", allow_missing=False
        )

    owns_translator = translator is None
    if owns_translator:
        from photosphere.ai.translator import OpusMTTranslator

        active_translator: Any = OpusMTTranslator(
            settings.models_dir / "opus_mt",
            device=settings.device,
            offline=settings.ai_offline,
        )
    else:
        active_translator = translator

    try:
        tgt_labels, tgt_l_gen = load_remote_kv_store(
            gcs, settings, f"{lang}_{LABELS_DB_SUFFIX}", allow_missing=True
        )
        tgt_captions, tgt_c_gen = load_remote_kv_store(
            gcs, settings, f"{lang}_{CAPTIONS_DB_SUFFIX}", allow_missing=True
        )

        labels_count = _translate_store(
            active_translator,
            en_labels,
            tgt_labels,
            lang,
            show_progress=show_progress,
        )
        captions_count = _translate_store(
            active_translator,
            en_captions,
            tgt_captions,
            lang,
            show_progress=show_progress,
        )

        tgt_labels.flush_to_disk()
        tgt_captions.flush_to_disk()
        gcs.upload_json_atomic(
            settings.data_bucket,
            f"{lang}_{LABELS_DB_SUFFIX}",
            tgt_labels.store,
            if_generation_match=tgt_l_gen if tgt_l_gen is not None else 0,
        )
        gcs.upload_json_atomic(
            settings.data_bucket,
            f"{lang}_{CAPTIONS_DB_SUFFIX}",
            tgt_captions.store,
            if_generation_match=tgt_c_gen if tgt_c_gen is not None else 0,
        )
    finally:
        if owns_translator:
            release_fn = getattr(active_translator, "release", None)
            if callable(release_fn):
                release_fn()

    return TranslateSummary(
        target_lang=lang,
        labels_translated=labels_count,
        captions_translated=captions_count,
        total_translated=labels_count + captions_count,
    )
