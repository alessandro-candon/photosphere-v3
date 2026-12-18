"""Unit tests for photosphere.config."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from photosphere.config import (
    ConfigFileError,
    PhotosphereSettings,
    discover_profiles,
    normalize_profile_name,
    resolve_init_target_config_path,
    resolve_photosphere_config_path,
)


def test_default_cache_dir_uses_home_photosphere_cache(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.delenv("PHOTOSPHERE_CACHE_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_MODELS_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_SKIPPED_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_AI_OFFLINE", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_AI_MAX_IMAGE_SIZE", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_AI_DTYPE", raising=False)
    settings = PhotosphereSettings()
    assert (
        settings.cache_dir
        == Path.home() / ".photosphere" / "profiles" / "default" / "cache"
    )
    assert (
        settings.skipped_dir
        == Path.home() / ".photosphere" / "profiles" / "default" / "skipped"
    )
    assert settings.models_dir == Path.home() / ".photosphere" / "cache"
    assert settings.ai_offline is False
    assert settings.ai_max_image_size == 378
    assert settings.ai_dtype == "auto"

    custom_cache = tmp_path / "custom-cache"
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(custom_cache))
    monkeypatch.setenv("PHOTOSPHERE_AI_OFFLINE", "1")
    monkeypatch.setenv("PHOTOSPHERE_AI_DTYPE", "bfloat16")
    overridden = PhotosphereSettings()
    assert overridden.cache_dir == custom_cache
    assert overridden.models_dir == Path.home() / ".photosphere" / "cache"
    assert overridden.ai_offline is True
    assert overridden.ai_dtype == "bfloat16"

    custom_models = tmp_path / "custom-models"
    monkeypatch.setenv("PHOTOSPHERE_MODELS_DIR", str(custom_models))
    assert PhotosphereSettings().models_dir == custom_models


def test_require_runtime_config_missing_and_invalid(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_CONFIG_PATH", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    with pytest.raises(ConfigFileError, match="Missing photosphere.config.json"):
        PhotosphereSettings.require_runtime_config()

    bad_cfg = tmp_path / "bad.json"
    bad_cfg.write_text('{"version": 1}', encoding="utf-8")
    with pytest.raises(ConfigFileError, match="Missing required section 'gcp'"):
        PhotosphereSettings.require_runtime_config(config_path=bad_cfg)

    null_section_cfg = tmp_path / "null_section.json"
    null_section_cfg.write_text(
        json.dumps(
            {
                "version": 1,
                "gcp": None,
                "storage": {},
                "firebase": {},
                "auth": {},
                "pipeline": {},
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ConfigFileError, match="Invalid photosphere.config.json"):
        PhotosphereSettings.require_runtime_config(config_path=null_section_cfg)

    # Direct PhotosphereSettings(profile=...) must never parse disk JSON or fail
    # even when PHOTOSPHERE_CONFIG_PATH points to a missing file.
    monkeypatch.setenv("PHOTOSPHERE_CONFIG_PATH", str(tmp_path / "missing.json"))
    direct = PhotosphereSettings(profile="work")
    assert direct.gcp_project_id is None
    assert direct.profile == "work"
    monkeypatch.delenv("PHOTOSPHERE_CONFIG_PATH", raising=False)

    with pytest.raises(ConfigFileError, match="Config file not found"):
        resolve_photosphere_config_path(tmp_path / "missing.json")


def test_legacy_home_config_ignored_and_init_targets_profile_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_CONFIG_PATH", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    # Legacy ~/.photosphere/photosphere.config.json is no longer discovered.
    legacy_dir = tmp_path / ".photosphere"
    legacy_dir.mkdir(parents=True)
    (legacy_dir / "photosphere.config.json").write_text(
        json.dumps(
            {
                "version": 1,
                "gcp": {"project_id": "legacy-proj", "location": "europe-west1"},
                "storage": {
                    "media_bucket": "m-bkt",
                    "media_storage_class": "ARCHIVE",
                    "data_bucket": "d-bkt",
                    "data_storage_class": "STANDARD",
                },
                "firebase": {},
                "auth": {},
                "pipeline": {"default_lang": "en", "target_lang": "fr"},
            }
        ),
        encoding="utf-8",
    )
    assert resolve_photosphere_config_path() is None
    assert (
        resolve_init_target_config_path(profile="default")
        == (
            tmp_path
            / ".photosphere"
            / "profiles"
            / "default"
            / "photosphere.config.json"
        ).resolve()
    )

    # CWD config is still a read fallback for default profile.
    (tmp_path / "photosphere.config.json").write_text(
        json.dumps(
            {
                "version": 1,
                "gcp": {"project_id": "cwd-proj", "location": "europe-west1"},
                "storage": {
                    "media_bucket": "m-bkt",
                    "media_storage_class": "ARCHIVE",
                    "data_bucket": "d-bkt",
                    "data_storage_class": "STANDARD",
                },
                "firebase": {},
                "auth": {},
                "pipeline": {"default_lang": "en", "target_lang": "fr"},
            }
        ),
        encoding="utf-8",
    )
    loaded = PhotosphereSettings.require_runtime_config()
    assert loaded.gcp_project_id == "cwd-proj"
    assert loaded.target_lang == "fr"


def test_profile_isolation_shared_models_and_emulator_safety(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_CONFIG_PATH", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_CACHE_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_MODELS_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_SKIPPED_DIR", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    def _cfg_payload(project_id: str) -> str:
        return json.dumps(
            {
                "version": 1,
                "gcp": {"project_id": project_id, "location": "europe-west1"},
                "storage": {
                    "media_bucket": f"{project_id}-media",
                    "media_storage_class": "ARCHIVE",
                    "data_bucket": f"{project_id}-data",
                    "data_storage_class": "STANDARD",
                },
                "firebase": {},
                "auth": {},
                "pipeline": {"default_lang": "en", "target_lang": "it"},
            }
        )

    # CWD config should not shadow an explicit non-default profile.
    (tmp_path / "photosphere.config.json").write_text(
        _cfg_payload("cwd-proj"), encoding="utf-8"
    )
    work_dir = tmp_path / ".photosphere" / "profiles" / "work"
    work_dir.mkdir(parents=True)
    (work_dir / "photosphere.config.json").write_text(
        _cfg_payload("work-proj"), encoding="utf-8"
    )

    default_settings = PhotosphereSettings.require_runtime_config(profile="default")
    work_settings = PhotosphereSettings.require_runtime_config(profile="Work")
    assert default_settings.gcp_project_id == "cwd-proj"
    assert work_settings.gcp_project_id == "work-proj"
    assert work_settings.profile == "work"
    assert work_settings.cache_dir == work_dir / "cache"
    assert work_settings.skipped_dir == work_dir / "skipped"
    assert (
        work_settings.checkpoint_path == work_dir / "cache" / "ingest_checkpoint.ndjson"
    )
    assert default_settings.models_dir == tmp_path / ".photosphere" / "cache"
    assert work_settings.models_dir == default_settings.models_dir

    # Under STORAGE_EMULATOR_HOST, non-default profile must not bleed CWD config.
    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    emu_other = PhotosphereSettings.require_runtime_config(profile="other")
    assert emu_other.gcp_project_id is None
    assert (
        emu_other.cache_dir
        == tmp_path / ".photosphere" / "profiles" / "other" / "cache"
    )

    with pytest.raises(ValueError, match="Invalid profile name"):
        normalize_profile_name("../bad")


def test_discover_profiles_handles_empty_fallbacks_and_corrupt_configs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)
    # Stale PHOTOSPHERE_CONFIG_PATH must never crash or pollute discover_profiles().
    monkeypatch.setenv("PHOTOSPHERE_CONFIG_PATH", str(tmp_path / "does-not-exist.json"))

    assert discover_profiles() == []

    def _valid_cfg(project_id: str) -> str:
        return json.dumps(
            {
                "version": 1,
                "gcp": {"project_id": project_id, "location": "europe-west8"},
                "storage": {
                    "media_bucket": "m-bkt",
                    "media_storage_class": "ARCHIVE",
                    "data_bucket": "d-bkt",
                    "data_storage_class": "STANDARD",
                },
                "firebase": {},
                "auth": {},
                "pipeline": {"default_lang": "en", "target_lang": "it"},
            }
        )

    # CWD config in parent/cwd is a read fallback for default profile
    cwd_cfg = tmp_path / "photosphere.config.json"
    cwd_cfg.write_text(_valid_cfg("fallback-proj"), encoding="utf-8")

    profiles_dir = tmp_path / ".photosphere" / "profiles"
    profiles_dir.mkdir(parents=True)
    # Stray file and invalid directory name should be ignored
    (profiles_dir / ".DS_Store").write_text("x", encoding="utf-8")
    (profiles_dir / "Invalid Name").mkdir()

    # Valid named profile
    work_dir = profiles_dir / "work"
    work_dir.mkdir()
    (work_dir / "photosphere.config.json").write_text(
        _valid_cfg("work-proj"), encoding="utf-8"
    )

    # Incomplete profile directory (no config file)
    (profiles_dir / "incomplete").mkdir()

    # Corrupt profile with null section (TypeError)
    null_dir = profiles_dir / "broken_null"
    null_dir.mkdir()
    (null_dir / "photosphere.config.json").write_text(
        json.dumps(
            {
                "version": 1,
                "gcp": None,
                "storage": {},
                "firebase": {},
                "auth": {},
                "pipeline": {},
            }
        ),
        encoding="utf-8",
    )

    # Corrupt profile with invalid UTF-8 bytes (UnicodeDecodeError)
    bin_dir = profiles_dir / "broken_utf8"
    bin_dir.mkdir()
    (bin_dir / "photosphere.config.json").write_bytes(b"\xff\xfe\x00")

    found = discover_profiles()
    by_name = {item.name: item for item in found}
    assert [item.name for item in found] == [
        "default",
        "broken_null",
        "broken_utf8",
        "incomplete",
        "work",
    ]

    assert by_name["default"].display_name == "DEFAULT"
    assert by_name["default"].status == "ok"
    assert by_name["default"].gcp_project_id == "fallback-proj"
    assert by_name["default"].config_path == cwd_cfg.resolve()

    assert by_name["work"].status == "ok"
    assert by_name["work"].gcp_project_id == "work-proj"

    assert by_name["incomplete"].status == "missing_config"
    assert by_name["incomplete"].config_path is None

    assert by_name["broken_null"].status == "invalid_config"
    assert by_name["broken_utf8"].status == "invalid_config"

    # Explicit ~/.photosphere/profiles/default/photosphere.config.json wins and
    # does not duplicate the default entry.
    default_dir = profiles_dir / "default"
    default_dir.mkdir()
    explicit_default = default_dir / "photosphere.config.json"
    explicit_default.write_text(_valid_cfg("explicit-default-proj"), encoding="utf-8")

    found_dedup = discover_profiles()
    defaults = [item for item in found_dedup if item.name == "default"]
    assert len(defaults) == 1
    assert defaults[0].gcp_project_id == "explicit-default-proj"
    assert defaults[0].config_path == explicit_default.resolve()
