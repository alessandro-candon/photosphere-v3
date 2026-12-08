"""Runtime configuration loaded via pydantic-settings and photosphere.config.json."""

from __future__ import annotations

import contextvars
import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal

from pydantic import Field, field_validator
from pydantic.fields import FieldInfo
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
)

DEFAULT_CONFIG_FILENAME = "photosphere.config.json"
DEFAULT_PROFILE = "default"
_PROFILE_NAME_RE = re.compile(r"^[a-z0-9_-]+$")
StorageClass = Literal["ARCHIVE", "STANDARD"]
RoutingMode = Literal["chronological", "preserve"]
AIProviderMode = Literal["local", "remote"]
ProfileStatus = Literal["ok", "missing_config", "invalid_config"]
_PRELOADED_JSON_SETTINGS: contextvars.ContextVar[dict[str, Any] | None] = (
    contextvars.ContextVar("_PRELOADED_JSON_SETTINGS", default=None)
)


class ConfigFileError(RuntimeError):
    """Raised when photosphere.config.json is missing or invalid at runtime."""


def normalize_profile_name(profile: str | None) -> str:
    """Normalize and validate a Photosphere profile name."""
    if profile is None or not profile.strip():
        return DEFAULT_PROFILE
    normalized = profile.strip().lower()
    if not _PROFILE_NAME_RE.match(normalized):
        raise ValueError(
            f"Invalid profile name '{profile}'. "
            "Use lowercase letters, digits, '-' or '_'."
        )
    return normalized


def profile_display_name(profile: str) -> str:
    """Return user-facing display label for a profile ('DEFAULT' for default)."""
    normalized = normalize_profile_name(profile)
    return "DEFAULT" if normalized == DEFAULT_PROFILE else normalized


def profiles_root_dir() -> Path:
    """Return the root directory containing per-profile subdirectories."""
    return Path.home() / ".photosphere" / "profiles"


def profile_root_dir(profile: str | None = None) -> Path:
    """Return the per-profile root directory under ~/.photosphere/profiles."""
    normalized = normalize_profile_name(profile)
    return profiles_root_dir() / normalized


@dataclass(frozen=True)
class ProfileInfo:
    """Metadata for a discovered Photosphere CLI profile."""

    name: str
    display_name: str
    config_path: Path | None
    status: ProfileStatus
    gcp_project_id: str | None = None
    error: str | None = None


def _default_fallback_config_candidates() -> list[Path]:
    """Return non-profile read fallback locations checked for the default profile."""
    return [
        Path.cwd() / DEFAULT_CONFIG_FILENAME,
        Path.cwd().parent / DEFAULT_CONFIG_FILENAME,
    ]


def _inspect_profile_config(name: str, config_path: Path | None) -> ProfileInfo:
    display = profile_display_name(name)
    if config_path is None or not config_path.exists():
        return ProfileInfo(
            name=name,
            display_name=display,
            config_path=None,
            status="missing_config",
            gcp_project_id=None,
            error="photosphere.config.json not found",
        )
    resolved = config_path.resolve()
    try:
        extracted = _extract_settings_from_json(resolved)
    except (ConfigFileError, OSError, KeyError, TypeError, ValueError) as exc:
        return ProfileInfo(
            name=name,
            display_name=display,
            config_path=resolved,
            status="invalid_config",
            gcp_project_id=None,
            error=str(exc),
        )
    project_id = extracted.get("gcp_project_id")
    return ProfileInfo(
        name=name,
        display_name=display,
        config_path=resolved,
        status="ok",
        gcp_project_id=str(project_id) if project_id else None,
        error=None,
    )


def discover_profiles() -> list[ProfileInfo]:
    """Discover configured or initialized Photosphere profiles on this machine.

    Scans ``~/.photosphere/profiles/<name>/`` and checks default-profile fallback
    locations without consulting ``PHOTOSPHERE_CONFIG_PATH``.
    """
    discovered: dict[str, Path | None] = {}
    root = profiles_root_dir()
    if root.is_dir():
        for entry in root.iterdir():
            if not entry.is_dir():
                continue
            raw_name = entry.name
            if not _PROFILE_NAME_RE.match(raw_name):
                continue
            cfg_file = entry / DEFAULT_CONFIG_FILENAME
            discovered[raw_name] = cfg_file if cfg_file.is_file() else None

    if discovered.get(DEFAULT_PROFILE) is None:
        for candidate in _default_fallback_config_candidates():
            if candidate.is_file():
                discovered[DEFAULT_PROFILE] = candidate
                break

    ordered_names = sorted(
        discovered.keys(),
        key=lambda n: (0 if n == DEFAULT_PROFILE else 1, n),
    )
    return [_inspect_profile_config(name, discovered[name]) for name in ordered_names]


def default_models_dir() -> Path:
    """Return the shared AI model cache directory under ~/.photosphere/cache."""
    return Path.home() / ".photosphere" / "cache"


def resolve_init_target_config_path(
    explicit_path: Path | None = None,
    *,
    profile: str | None = None,
) -> Path:
    """Resolve destination path when writing photosphere.config.json in init."""
    if explicit_path is not None:
        return explicit_path.expanduser().resolve()
    env_path = os.getenv("PHOTOSPHERE_CONFIG_PATH")
    if env_path:
        return Path(env_path).expanduser().resolve()
    active_profile = normalize_profile_name(profile)
    return (profile_root_dir(active_profile) / DEFAULT_CONFIG_FILENAME).resolve()


def resolve_photosphere_config_path(
    explicit_path: Path | None = None,
    *,
    profile: str | None = None,
) -> Path | None:
    """Locate photosphere.config.json from explicit, env, profile, or fallback."""
    if explicit_path is not None:
        resolved = explicit_path.expanduser().resolve()
        if not resolved.exists():
            raise ConfigFileError(f"Config file not found: {resolved}")
        return resolved
    env_path = os.getenv("PHOTOSPHERE_CONFIG_PATH")
    if env_path:
        candidate = Path(env_path).expanduser().resolve()
        if not candidate.exists():
            raise ConfigFileError(f"PHOTOSPHERE_CONFIG_PATH not found: {candidate}")
        return candidate
    active_profile = normalize_profile_name(profile)
    candidates: list[Path] = [
        profile_root_dir(active_profile) / DEFAULT_CONFIG_FILENAME
    ]
    if active_profile == DEFAULT_PROFILE:
        candidates.extend(_default_fallback_config_candidates())
    for candidate in candidates:
        if candidate.exists():
            return candidate.resolve()
    return None


def _require_non_empty_str(section: dict[str, Any], key: str, section_name: str) -> str:
    value = section[key]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"'{section_name}.{key}' must be a non-empty string")
    return value


def _extract_settings_from_json(path: Path) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError(f"Expected JSON object in {path}")
        for key in ("version", "gcp", "storage", "firebase", "auth", "pipeline"):
            if key not in raw:
                raise ValueError(f"Missing required section '{key}' in {path}")
        gcp = raw["gcp"]
        storage = raw["storage"]
        pipeline = raw["pipeline"]
        if not isinstance(gcp, dict):
            raise ValueError("'gcp' must be a JSON object")
        if not isinstance(storage, dict):
            raise ValueError("'storage' must be a JSON object")
        if not isinstance(pipeline, dict):
            raise ValueError("'pipeline' must be a JSON object")
        return {
            "gcp_project_id": _require_non_empty_str(gcp, "project_id", "gcp"),
            "media_bucket": _require_non_empty_str(storage, "media_bucket", "storage"),
            "media_storage_class": _require_non_empty_str(
                storage, "media_storage_class", "storage"
            ),
            "data_bucket": _require_non_empty_str(storage, "data_bucket", "storage"),
            "data_storage_class": _require_non_empty_str(
                storage, "data_storage_class", "storage"
            ),
            "target_lang": _require_non_empty_str(pipeline, "target_lang", "pipeline"),
        }
    except ConfigFileError:
        raise
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        raise ConfigFileError(
            f"Invalid photosphere.config.json at {path}: {exc}"
        ) from exc


class _PhotosphereJsonSource(PydanticBaseSettingsSource):
    def __init__(self, settings_cls: type[BaseSettings]) -> None:
        super().__init__(settings_cls)
        self._data: dict[str, Any] = dict(_PRELOADED_JSON_SETTINGS.get() or {})

    def get_field_value(
        self, field: FieldInfo, field_name: str
    ) -> tuple[Any, str, bool]:
        value = self._data.get(field_name)
        return value, field_name, False

    def __call__(self) -> dict[str, Any]:
        return dict(self._data)


class PhotosphereSettings(BaseSettings):
    """Configuration settings for Photosphere v3 CLI operations."""

    model_config = SettingsConfigDict(
        env_prefix="PHOTOSPHERE_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    gcp_project_id: str | None = Field(
        default=None,
        description="GCP project ID loaded from photosphere.config.json.",
    )
    media_bucket: str = Field(
        default="photosphere-media-archive",
        description="Media GCS bucket holding original media and thumbnails.",
    )
    media_storage_class: StorageClass = Field(
        default="ARCHIVE",
        description="Expected GCS storage class for the media bucket.",
    )
    data_bucket: str = Field(
        default="photosphere-data-standard",
        description="Data GCS bucket holding the four JSON databases.",
    )
    data_storage_class: StorageClass = Field(
        default="STANDARD",
        description="Expected GCS storage class for the data bucket.",
    )
    profile: str = Field(
        default=DEFAULT_PROFILE,
        description="Active Photosphere profile name.",
    )
    skipped_dir: Path = Field(
        default_factory=lambda: profile_root_dir(DEFAULT_PROFILE) / "skipped",
        description="Local directory for unsupported and duplicate files.",
    )
    cache_dir: Path = Field(
        default_factory=lambda: profile_root_dir(DEFAULT_PROFILE) / "cache",
        description=(
            "Per-profile local cache for checkpoints, DB snapshots, and thumbnails."
        ),
    )
    models_dir: Path = Field(
        default_factory=default_models_dir,
        description="Shared local cache for Hugging Face and EasyNMT AI models.",
    )

    @field_validator("profile")
    @classmethod
    def _validate_profile(cls, value: str) -> str:
        return normalize_profile_name(value)

    def model_post_init(self, __context: Any) -> None:
        """Scope default cache_dir/skipped_dir to active profile unless overridden."""
        default_cache = profile_root_dir(DEFAULT_PROFILE) / "cache"
        default_skipped = profile_root_dir(DEFAULT_PROFILE) / "skipped"
        if (
            self.profile != DEFAULT_PROFILE
            and not os.getenv("PHOTOSPHERE_CACHE_DIR")
            and self.cache_dir == default_cache
        ):
            self.cache_dir = profile_root_dir(self.profile) / "cache"

        if (
            self.profile != DEFAULT_PROFILE
            and not os.getenv("PHOTOSPHERE_SKIPPED_DIR")
            and self.skipped_dir == default_skipped
        ):
            self.skipped_dir = profile_root_dir(self.profile) / "skipped"

    missing_date_prefix: str = Field(
        default="no_datetime",
        description="Object key prefix used when media lacks creation timestamp.",
    )
    target_lang: str = Field(
        default="it",
        description="Target ISO language code for dictionary translation.",
    )
    device: Literal["auto", "cuda", "mps", "cpu"] = Field(
        default="auto",
        description="Compute device preference for optional AI inference.",
    )
    ai_dtype: Literal["auto", "float16", "bfloat16", "float32"] = Field(
        default="auto",
        description="Floating-point dtype override for local AI inference.",
    )
    ai_max_image_size: int = Field(
        default=378,
        ge=256,
        description="Max pixel dimension for in-memory photo resizing before AI.",
    )
    ai_max_retries: int = Field(
        default=1,
        ge=0,
        le=5,
        description="Maximum retry attempts on transient AI inference failures.",
    )
    ai_provider: AIProviderMode = Field(
        default="local",
        description="Vision AI backend: local (MPS/CUDA/CPU) or remote HTTP API.",
    )
    ai_offline: bool = Field(
        default=False,
        description=(
            "Load local AI and translation models strictly from cache "
            "without contacting huggingface.co."
        ),
    )
    ai_api_url: str | None = Field(
        default=None,
        description="Base URL for remote Moondream HTTP API (Cloud Run or Moondream).",
    )
    ai_api_key: str | None = Field(
        default=None,
        description="API key sent as x-api-key header for remote AI inference.",
    )
    ai_api_timeout: float = Field(
        default=60.0,
        gt=0,
        description="HTTP timeout in seconds for remote AI requests.",
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        """Prioritize init kwargs, env vars, photosphere.config.json, then dotenv."""
        return (
            init_settings,
            env_settings,
            _PhotosphereJsonSource(settings_cls),
            dotenv_settings,
            file_secret_settings,
        )

    @classmethod
    def require_runtime_config(
        cls,
        config_path: Path | None = None,
        *,
        profile: str | None = None,
        **overrides: Any,
    ) -> PhotosphereSettings:
        """Load settings and fail fast if photosphere.config.json is absent."""
        active_profile = normalize_profile_name(profile)
        if os.getenv("STORAGE_EMULATOR_HOST"):
            return cls(profile=active_profile, **overrides)
        resolved = resolve_photosphere_config_path(config_path, profile=active_profile)
        if resolved is None:
            expected_profile_cfg = (
                profile_root_dir(active_profile) / DEFAULT_CONFIG_FILENAME
            )
            raise ConfigFileError(
                f"Missing photosphere.config.json for profile '{active_profile}'. "
                f"Place it at {expected_profile_cfg}, pass --config-file <path>, "
                "or run `photosphere init`."
            )
        extracted = _extract_settings_from_json(resolved)
        token = _PRELOADED_JSON_SETTINGS.set(extracted)
        try:
            return cls(profile=active_profile, **overrides)
        finally:
            _PRELOADED_JSON_SETTINGS.reset(token)

    @property
    def skipped_manifest_path(self) -> Path:
        """Return path to the local skipped audit manifest JSON."""
        return self.skipped_dir / "skipped_manifest.json"

    @property
    def checkpoint_path(self) -> Path:
        """Return path to the local NDJSON ingest write-ahead checkpoint."""
        return self.cache_dir / "ingest_checkpoint.ndjson"
