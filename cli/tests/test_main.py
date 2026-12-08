"""Unit tests for photosphere.main Click CLI commands."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from photosphere.main import cli
from photosphere.storage.gcs_client import GCSStorageClient, StorageSyncError
from tests.conftest import create_sample_jpeg, make_gcs


def test_version_and_doctor_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    runner = CliRunner()
    ver = runner.invoke(cli, ["-v", "version"])
    assert ver.exit_code == 0
    assert "photosphere 0.1.0" in ver.output

    from photosphere.ai.moondream2 import (
        moondream2_snapshot_dir,
        moondream2_tokenizer_snapshot_dir,
    )

    cache_dir = tmp_path / "cache"
    md_snap = moondream2_snapshot_dir(cache_dir)
    md_snap.mkdir(parents=True)
    (md_snap / "config.json").write_text("{}", encoding="utf-8")
    (md_snap / "model.safetensors").write_bytes(b"weights")
    tok_snap = moondream2_tokenizer_snapshot_dir(cache_dir)
    tok_snap.mkdir(parents=True)
    (tok_snap / "tokenizer.json").write_text("{}", encoding="utf-8")
    (cache_dir / "huggingface" / "modules" / "transformers_modules").mkdir(parents=True)
    (cache_dir / "opus_mt" / "models--Helsinki-NLP--opus-mt-en-it").mkdir(parents=True)

    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(cache_dir))
    monkeypatch.setenv("PHOTOSPHERE_MODELS_DIR", str(cache_dir))
    monkeypatch.setenv("PHOTOSPHERE_AI_OFFLINE", "1")
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    doc_json = runner.invoke(cli, ["doctor", "--json"])
    assert doc_json.exit_code == 1
    payload = json.loads(doc_json.output)
    assert payload["cache_dir"] == str(cache_dir)
    assert payload["models_dir"] == str(cache_dir)
    assert payload["ai_offline"] is True
    assert payload["cached_models"] == {
        "moondream2": True,
        "moondream2_tokenizer": True,
        "moondream2_modules": True,
        "opus_mt_models": ["models--Helsinki-NLP--opus-mt-en-it"],
    }

    doc_table = runner.invoke(cli, ["doctor"])
    assert doc_table.exit_code == 1
    assert "Photosphere Doctor" in doc_table.output
    assert "Cache Dir" in doc_table.output
    assert "Skipped Dir" in doc_table.output
    assert "Models Dir" in doc_table.output
    assert "Errors" in doc_table.output


def test_translate_and_verify_db_catch_storage_sync_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    monkeypatch.setenv("PHOTOSPHERE_MEDIA_BUCKET", "test-media-archive")
    monkeypatch.setenv("PHOTOSPHERE_DATA_BUCKET", "test-data-standard")
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(
        GCSStorageClient,
        "verify_bucket_classes",
        lambda *args, **kwargs: (_ for _ in ()).throw(
            StorageSyncError("bucket class mismatch")
        ),
    )

    runner = CliRunner()
    res_t = runner.invoke(cli, ["translate", "--target-lang", "it"])
    assert res_t.exit_code != 0
    assert "bucket class mismatch" in res_t.output

    res_v = runner.invoke(cli, ["verify-db"])
    assert res_v.exit_code != 0
    assert "bucket class mismatch" in res_v.output


def test_ingest_cli_dry_run_and_routing_mode(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    media_dir = tmp_path / "media"
    (media_dir / "album").mkdir(parents=True)
    create_sample_jpeg(
        media_dir / "album" / "pic.jpg", size=(32, 32), color=(90, 90, 90)
    )
    gcs, _, _ = make_gcs(media_class="ARCHIVE", data_class="STANDARD")
    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    monkeypatch.setenv("PHOTOSPHERE_MEDIA_BUCKET", "test-media-archive")
    monkeypatch.setenv("PHOTOSPHERE_DATA_BUCKET", "test-data-standard")
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setenv("PHOTOSPHERE_SKIPPED_DIR", str(tmp_path / "skipped"))
    monkeypatch.setattr(
        "photosphere.storage.gcs_client._build_storage_client",
        lambda *args, **kwargs: gcs._client,
    )

    runner = CliRunner()
    res = runner.invoke(
        cli,
        [
            "ingest",
            str(media_dir),
            "--routing-mode",
            "preserve",
            "--init-db",
            "--no-ai",
            "--dry-run",
        ],
    )
    assert res.exit_code == 0, res.output
    payload = json.loads(res.output)
    assert payload["routing_mode"] == "preserve"
    assert payload["planned_uploads"][0]["target_key"] == "album/pic.jpg"


def test_prefetch_models_cli_invokes_provider_and_translator(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: dict[str, Any] = {"vision": False, "langs": []}

    class FakePrefetchProvider:
        def __init__(self, **_kwargs: Any) -> None:
            pass

        def prefetch(self) -> None:
            seen["vision"] = True

    class FakePrefetchTranslator:
        def __init__(self, *_args: Any, **_kwargs: Any) -> None:
            pass

        def prefetch(self, lang: str) -> None:
            seen["langs"].append(lang)

    monkeypatch.setattr(
        "photosphere.ai.moondream2.Moondream2Provider", FakePrefetchProvider
    )
    monkeypatch.setattr(
        "photosphere.ai.translator.OpusMTTranslator", FakePrefetchTranslator
    )

    runner = CliRunner()
    res = runner.invoke(
        cli,
        [
            "prefetch-models",
            "--models-dir",
            str(tmp_path / "models"),
            "--lang",
            "it",
            "--lang",
            "fr",
        ],
    )
    assert res.exit_code == 0, res.output
    payload = json.loads(res.output)
    assert payload["models_dir"] == str(tmp_path / "models")
    assert payload["vision"] is True
    assert payload["languages"] == ["it", "fr"]
    assert seen == {"vision": True, "langs": ["it", "fr"]}


def test_verify_db_uses_load_remote_kv_store_and_handles_conflict(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from photosphere.storage.gcs_client import StorageConflictError

    gcs, _, _ = make_gcs(media_class="ARCHIVE", data_class="STANDARD")
    gcs.upload_json_atomic("test-data-standard", "photosphere_database_cloud.json", {})
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_labelling_database_cloud.json",
        {"0": "sky"},
    )
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_caption_database_cloud.json",
        {"0": "a clear sky"},
    )
    gcs.upload_json_atomic("test-data-standard", "photosphere_albums.json", [])

    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    monkeypatch.setenv("PHOTOSPHERE_MEDIA_BUCKET", "test-media-archive")
    monkeypatch.setenv("PHOTOSPHERE_DATA_BUCKET", "test-data-standard")
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(
        "photosphere.storage.gcs_client._build_storage_client",
        lambda *args, **kwargs: gcs._client,
    )

    runner = CliRunner()
    res = runner.invoke(cli, ["verify-db"])
    assert res.exit_code == 0, res.output
    payload = json.loads(res.output)
    assert payload == {
        "media_count": 0,
        "labels_count": 1,
        "captions_count": 1,
        "albums_count": 0,
        "deleted_count": 0,
    }
    assert not (
        tmp_path / "cache" / "en_photosphere_image_labelling_database_cloud.json"
    ).exists()

    monkeypatch.setattr(
        GCSStorageClient,
        "verify_bucket_classes",
        lambda *args, **kwargs: (_ for _ in ()).throw(
            StorageConflictError("concurrent write conflict")
        ),
    )
    res_conflict = runner.invoke(cli, ["verify-db"])
    assert res_conflict.exit_code != 0
    assert "concurrent write conflict" in res_conflict.output


def test_reconcile_deletions_cli_dry_run_and_live(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    sample_hash = "a" * 40
    gcs, media_bkt, _ = make_gcs(media_class="ARCHIVE", data_class="STANDARD")
    img = tmp_path / "photo.jpg"
    img.write_bytes(b"jpeg-bytes")
    gcs.upload_blob("test-media-archive", img, "2024/01/01/photo.jpg")
    gcs.upload_json_atomic(
        "test-data-standard",
        "photosphere_database_cloud.json",
        {
            sample_hash: {
                "hash": sample_hash,
                "average_hash": None,
                "source_bucket_uri": "gs://test-media-archive/2024/01/01/photo.jpg",
                "thumbnail_bucket_uri": None,
                "file_type": "IMAGE",
                "created_at": None,
                "created_at_timestamp": None,
                "latitude": None,
                "longitude": None,
                "geohash": None,
                "label_indexes": [],
                "caption_index": None,
            }
        },
    )
    gcs.upload_json_atomic(
        "test-data-standard", "photosphere_deleted.json", [sample_hash]
    )

    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    monkeypatch.setenv("PHOTOSPHERE_MEDIA_BUCKET", "test-media-archive")
    monkeypatch.setenv("PHOTOSPHERE_DATA_BUCKET", "test-data-standard")
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(
        "photosphere.storage.gcs_client._build_storage_client",
        lambda *args, **kwargs: gcs._client,
    )

    runner = CliRunner()
    dry_res = runner.invoke(cli, ["reconcile-deletions", "--dry-run"])
    assert dry_res.exit_code == 0, dry_res.output
    dry_payload = json.loads(dry_res.output)
    assert dry_payload["dry_run"] is True
    assert dry_payload["deleted_media_records"] == 1
    assert "2024/01/01/photo.jpg" in media_bkt.objects

    live_res = runner.invoke(cli, ["reconcile-deletions"])
    assert live_res.exit_code == 0, live_res.output
    live_payload = json.loads(live_res.output)
    assert live_payload["dry_run"] is False
    assert live_payload["deleted_media_records"] == 1
    assert live_payload["deleted_source_blobs"] == 1
    assert "2024/01/01/photo.jpg" not in media_bkt.objects


def test_profile_confirmation_prompt_and_doctor_propagation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_CACHE_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_MODELS_DIR", raising=False)
    monkeypatch.delenv("PHOTOSPHERE_SKIPPED_DIR", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("photosphere.cli_context.is_interactive_tty", lambda: True)

    runner = CliRunner()

    # Answering 'n' to DEFAULT profile prompt aborts cleanly.
    aborted = runner.invoke(cli, ["doctor"], input="n\n")
    assert aborted.exit_code != 0
    assert 'Do you want to continue with profile "DEFAULT"?' in aborted.output

    # Answering 'y' to explicit profile proceeds and propagates to doctor report.
    confirmed = runner.invoke(
        cli, ["--profile", "work", "doctor", "--json"], input="y\n"
    )
    assert 'Do you want to continue with profile "work"?' in confirmed.output
    json_start = confirmed.output.index("{")
    payload = json.loads(confirmed.output[json_start:])
    assert payload["profile"] == "work"
    assert payload["cache_dir"] == str(
        tmp_path / ".photosphere" / "profiles" / "work" / "cache"
    )
    assert payload["skipped_dir"] == str(
        tmp_path / ".photosphere" / "profiles" / "work" / "skipped"
    )
    assert payload["models_dir"] == str(tmp_path / ".photosphere" / "cache")

    # --yes skips the prompt; version skips the prompt; invalid profile fails.
    auto_yes = runner.invoke(cli, ["--profile", "work", "--yes", "doctor"])
    assert "Do you want to continue" not in auto_yes.output
    ver = runner.invoke(cli, ["version"])
    assert ver.exit_code == 0
    assert "Do you want to continue" not in ver.output
    bad = runner.invoke(cli, ["--profile", "bad/name", "version"])
    assert bad.exit_code != 0
    assert "Invalid profile name" in bad.output


def test_profiles_cli_table_json_empty_and_tty_skip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("photosphere.cli_context.is_interactive_tty", lambda: True)

    runner = CliRunner()

    # Empty state skips TTY confirmation prompt and prints helpful message.
    empty = runner.invoke(cli, ["profiles"])
    assert empty.exit_code == 0, empty.output
    assert "Do you want to continue" not in empty.output
    assert "No profiles found" in empty.output

    # Create two profiles (default + work)
    profiles_dir = tmp_path / ".photosphere" / "profiles"
    for name, proj in (("default", "def-proj"), ("work", "work-proj")):
        pdir = profiles_dir / name
        pdir.mkdir(parents=True)
        (pdir / "photosphere.config.json").write_text(
            json.dumps(
                {
                    "version": 1,
                    "gcp": {"project_id": proj, "location": "europe-west8"},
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
            ),
            encoding="utf-8",
        )

    table_res = runner.invoke(cli, ["--profile", "work", "profiles"])
    assert table_res.exit_code == 0, table_res.output
    assert "Do you want to continue" not in table_res.output
    assert "Photosphere Profiles" in table_res.output
    assert "DEFAULT" in table_res.output
    assert "work" in table_res.output
    assert "work-proj" in table_res.output

    json_res = runner.invoke(cli, ["--profile", "work", "profiles", "--json"])
    assert json_res.exit_code == 0, json_res.output
    data = json.loads(json_res.output)
    assert data["active_profile"] == "work"
    assert [p["name"] for p in data["profiles"]] == ["default", "work"]
    assert data["profiles"][0]["active"] is False
    assert data["profiles"][1]["active"] is True
    assert data["profiles"][1]["gcp_project_id"] == "work-proj"


def test_translate_json_and_blank_lang_validation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    gcs, _, _ = make_gcs(media_class="ARCHIVE", data_class="STANDARD")
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_labelling_database_cloud.json",
        {"0": "sky"},
    )
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_caption_database_cloud.json",
        {"0": "A clear sky."},
    )

    class StubOpusMT:
        def __init__(self, *_args: Any, **_kwargs: Any) -> None:
            pass

        def translate_missing_entries(
            self, src: Any, tgt: Any, lang: str, **_kwargs: Any
        ) -> int:
            for k, v in src.store.items():
                tgt.set_value_at_index(k, f"{lang}:{v}")
            return len(src.store)

        def release(self) -> None:
            pass

    monkeypatch.setenv("STORAGE_EMULATOR_HOST", "http://localhost:4443")
    monkeypatch.setenv("PHOTOSPHERE_MEDIA_BUCKET", "test-media-archive")
    monkeypatch.setenv("PHOTOSPHERE_DATA_BUCKET", "test-data-standard")
    monkeypatch.setenv("PHOTOSPHERE_CACHE_DIR", str(tmp_path / "cache"))
    monkeypatch.setattr(
        "photosphere.storage.gcs_client._build_storage_client",
        lambda *args, **kwargs: gcs._client,
    )
    monkeypatch.setattr("photosphere.ai.translator.OpusMTTranslator", StubOpusMT)

    runner = CliRunner()
    bad_res = runner.invoke(cli, ["translate", "--target-lang", "   "])
    assert bad_res.exit_code != 0
    assert "non-empty" in bad_res.output

    res = runner.invoke(cli, ["translate", "--target-lang", "it", "--json"])
    assert res.exit_code == 0, res.output
    payload = json.loads(res.output)
    assert payload == {
        "target_lang": "it",
        "labels_translated": 1,
        "captions_translated": 1,
        "total_translated": 2,
    }


def test_headless_services_and_doctor_corrupt_config_handling(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from photosphere.ai.prefetch import prefetch_all_models
    from photosphere.config import PhotosphereSettings
    from photosphere.doctor import run_doctor
    from photosphere.pipeline.common import sync_target_language_dictionaries
    from photosphere.pipeline.verify import verify_remote_databases

    monkeypatch.delenv("STORAGE_EMULATOR_HOST", raising=False)
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    bad_cfg = tmp_path / "photosphere.config.json"
    bad_cfg.write_text(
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
    report = run_doctor()
    assert report.config_path == str(bad_cfg.resolve())
    assert any(err.startswith("config:") for err in report.errors)

    gcs, _, _ = make_gcs(media_class="ARCHIVE", data_class="STANDARD")
    gcs.upload_json_atomic("test-data-standard", "photosphere_database_cloud.json", {})
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_labelling_database_cloud.json",
        {"0": "tree"},
    )
    gcs.upload_json_atomic(
        "test-data-standard",
        "en_photosphere_image_caption_database_cloud.json",
        {"0": "Green tree."},
    )
    settings = PhotosphereSettings(
        media_bucket="test-media-archive",
        data_bucket="test-data-standard",
        cache_dir=tmp_path / "cache",
        models_dir=tmp_path / "models",
    )
    verified = verify_remote_databases(gcs, settings, lang="en")
    assert verified.labels_count == 1

    # Corrupt albums_raw shape raises StorageSyncError instead of raw TypeError.
    gcs.upload_json_atomic(
        "test-data-standard", "photosphere_albums.json", {"bad": True}
    )
    with pytest.raises(StorageSyncError, match="Invalid database schema"):
        verify_remote_databases(gcs, settings, lang="en")

    class StubOpusMT:
        def __init__(self, *_args: Any, **_kwargs: Any) -> None:
            pass

        def prefetch(self, _lang: str) -> None:
            pass

        def translate_missing_entries(
            self, src: Any, tgt: Any, lang: str, **_kwargs: Any
        ) -> int:
            for k, v in src.store.items():
                tgt.set_value_at_index(k, f"{lang}:{v}")
            return len(src.store)

        def release(self) -> None:
            pass

    monkeypatch.setattr("photosphere.ai.translator.OpusMTTranslator", StubOpusMT)
    prefetch_summary = prefetch_all_models(
        models_dir=tmp_path / "models", include_vision=False, langs=("it",)
    )
    assert prefetch_summary.languages == ["it"]
    tr_summary = sync_target_language_dictionaries(
        gcs,
        settings,
        target_lang="it",
        verify_bucket_classes=False,
        show_progress=False,
    )
    assert tr_summary.total_translated == 2


def test_main_and_verify_db_lazy_imports_in_subprocess() -> None:
    import subprocess
    import sys

    code = """
import sys
import photosphere.main  # noqa: F401
forbidden = [
    "av",
    "pillow_heif",
    "imagehash",
    "google.cloud.storage",
    "requests",
    "google.auth",
    "rich",
    "photosphere.ai",
]
loaded = [m for m in forbidden if m in sys.modules]
assert not loaded, f"Eagerly imported on photosphere.main: {loaded}"

from photosphere.pipeline.verify import verify_remote_databases  # noqa: F401
assert "photosphere.ai" not in sys.modules, (
    "verify_remote_databases imported photosphere.ai"
)
"""
    res = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr or res.stdout
