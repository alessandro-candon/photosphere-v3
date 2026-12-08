"""Headless environment, config, credentials, and media library diagnostics."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field

from photosphere.ai.prefetch import CachedModelsStatus, inspect_cached_models
from photosphere.ai.protocol import resolve_device
from photosphere.config import (
    DEFAULT_PROFILE,
    ConfigFileError,
    PhotosphereSettings,
    resolve_photosphere_config_path,
)
from photosphere.storage.gcs_client import StorageSyncError, resolve_credentials_source


class DoctorReport(BaseModel):
    """Structured diagnostic report returned by run_doctor()."""

    profile: str
    config_path: str | None = None
    gcp_project_id: str | None = None
    media_bucket: str | None = None
    data_bucket: str | None = None
    skipped_dir: str
    cache_dir: str
    models_dir: str
    ai_offline: bool
    cached_models: CachedModelsStatus
    compute_device: str
    credentials_source: str | None = None
    av_version: str | None = None
    pillow_heif_version: str | None = None
    errors: list[str] = Field(default_factory=list)


def run_doctor(
    *,
    profile: str = DEFAULT_PROFILE,
    config_path: Path | None = None,
    credentials_path: Path | None = None,
) -> DoctorReport:
    """Diagnose config, GCP credentials, media libraries, and compute device."""
    errors: list[str] = []
    resolved_cfg_str: str | None = None
    gcp_project_id: str | None = None
    media_bucket: str | None = None
    data_bucket: str | None = None

    try:
        resolved_cfg = resolve_photosphere_config_path(config_path, profile=profile)
        resolved_cfg_str = str(resolved_cfg) if resolved_cfg else None
        settings = PhotosphereSettings.require_runtime_config(
            config_path=config_path, profile=profile
        )
        gcp_project_id = settings.gcp_project_id
        media_bucket = settings.media_bucket
        data_bucket = settings.data_bucket
        compute_device = resolve_device(settings.device)
    except ConfigFileError as exc:
        errors.append(f"config: {exc}")
        settings = PhotosphereSettings(profile=profile)
        compute_device = resolve_device()

    try:
        cred_source, _ = resolve_credentials_source(credentials_path)
    except StorageSyncError as exc:
        errors.append(f"credentials: {exc}")
        cred_source = None

    try:
        import av  # noqa: PLC0415

        av_version: str | None = av.__version__
    except ImportError as exc:
        errors.append(f"av: {exc}")
        av_version = None

    try:
        import pillow_heif  # noqa: PLC0415

        pillow_heif_version: str | None = pillow_heif.__version__
    except ImportError as exc:
        errors.append(f"pillow_heif: {exc}")
        pillow_heif_version = None

    return DoctorReport(
        profile=profile,
        config_path=resolved_cfg_str,
        gcp_project_id=gcp_project_id,
        media_bucket=media_bucket,
        data_bucket=data_bucket,
        skipped_dir=str(settings.skipped_dir),
        cache_dir=str(settings.cache_dir),
        models_dir=str(settings.models_dir),
        ai_offline=settings.ai_offline,
        cached_models=inspect_cached_models(settings.models_dir),
        compute_device=compute_device,
        credentials_source=cred_source,
        av_version=av_version,
        pillow_heif_version=pillow_heif_version,
        errors=errors,
    )
