# Photosphere v3 CLI — Architecture

This document describes the internal architecture, dependency boundaries, core execution logic, invariants, assumptions, and engineering best practices of the `photosphere` Python 3.12 CLI package (`cli/src/photosphere`).

---

## 1. Architectural Goals & Layering

The CLI is structured around two primary design goals:

1. **Strict separation between terminal I/O and domain logic:** `main.py` and the Click command adapters handle argument parsing, interactive confirmation prompts, Rich tables, and exit codes. Every operational workflow lives in a pure, headless Python service or pipeline returning typed Pydantic/dataclass models.
2. **Dual-mode readiness for a future Web View:**
   - **In-process Python integration** (e.g., FastAPI, Starlette, PyWebView): import and call headless services directly (`run_doctor`, `verify_remote_databases`, `prefetch_all_models`, `sync_target_language_dictionaries`, `IngestPipeline`, `AnnotatePipeline`, `ReconcileDeletionsPipeline`, `BootstrapProvisioner`, `CloudRunDeployer`) with `show_progress=False`, zero `ClickException`/`SystemExit` surprises, and safe repeated in-process calls.
   - **Subprocess JSON integration** (e.g., Node/Nuxt or Tauri): invoke `photosphere --yes <command> --json` and parse structured JSON from `stdout` (`stderr` carries structured JSON logs and optional `tqdm` bars).

```mermaid
flowchart TD
    WV_PY["Future Python Web View (In-Process)"] --> SVC
    WV_SUB["Future Subprocess Web View (--yes --json)"] --> MAIN

    subgraph CLI_LAYER["CLI Presentation Layer (Click + Rich)"]
        MAIN["main.py (~128 LOC): Root group & registration"]
        CTX["cli_context.py: Typed CliContext, profile prompt, shared options"]
        CMD_SYS["commands/system.py: version, profiles, doctor, prefetch-models"]
        CMD_PIPE["commands/pipeline.py: ingest, annotate, translate, verify-db, reconcile"]
        CMD_INIT["init/command.py: init + interactive console prompts"]
        CMD_DEP["deploy/command.py: deploy + human/JSON renderer"]
    end

    subgraph SVC["Headless Services & Pipelines (No Click/Rich/SystemExit)"]
        INGEST["pipeline/ingest.py"]
        ANNOTATE["pipeline/annotate.py"]
        RECONCILE["pipeline/reconcile.py"]
        VERIFY["pipeline/verify.py"]
        COMMON["pipeline/common.py (translate + DB sync)"]
        DOCTOR["doctor.py"]
        PREFETCH["ai/prefetch.py"]
        PROV["init/provisioner.py"]
        DEPLOYER["deploy/deployer.py"]
    end

    subgraph DOMAIN["Core Domain Modules"]
        MEDIA["media/ (base, gps, image, video)"]
        DEDUP["dedup/ (hashing, skipped)"]
        AI["ai/ (protocol, normalize, moondream2, remote, translator)"]
    end

    subgraph FOUNDATION["Foundation Layer (Zero upward dependencies)"]
        STORAGE["storage/ (gcs_client, rest_client, kv_store, checkpoint)"]
        MODELS["models/ (database, config)"]
        CFG["config.py (PhotosphereSettings, profiles)"]
        PROG["progress.py (tqdm helpers)"]
    end

    MAIN --> CTX
    MAIN --> CMD_SYS & CMD_PIPE & CMD_INIT & CMD_DEP
    CMD_SYS --> DOCTOR & PREFETCH & CFG
    CMD_PIPE --> INGEST & ANNOTATE & RECONCILE & VERIFY & COMMON
    CMD_INIT --> PROV
    CMD_DEP --> DEPLOYER
    SVC --> DOMAIN & FOUNDATION
    DOMAIN --> FOUNDATION
```

### Allowed Dependency Rules

- **Foundation (`config.py`, `models/`, `storage/`, `progress.py`)** must never import from `commands/`, `pipeline/`, `init/`, `deploy/`, or `ai/`.
- **`deploy/`** must never import from **`init/`** (shared config schemas live in `models/config.py`; shared GCP REST logic lives in `storage/rest_client.py`).
- **`init/provisioner.py`** must never import from **`pipeline/`** (canonical GCS database filenames live in `models/database.py`).
- **Non-AI workflows (`verify-db`, `ingest --no-ai`, `reconcile-deletions`, `init`, `deploy`)** must never eagerly import `photosphere.ai` (`KeyValueStore` lives in `storage/kv_store.py`).
- **Headless services and pipelines** must never import `click` or `rich`, read `sys.argv`, call `input()`, or raise `SystemExit`.

---

## 2. Package & Module Map

| Module | Responsibility |
| :--- | :--- |
| `main.py` | Root `@click.group()`, logging setup (lazy `structlog`), global flags (`--profile`, `-y/--yes`, `--config-file`, `--creds`, `-v`, `--no-progress`), and `cli.add_command(...)` registrations. |
| `cli_context.py` | Typed `CliContext` dataclass, `get_cli_context()`, `is_interactive_tty()`, `confirm_active_profile()`, `require_settings()`, lazy `build_gcs_client()`, and shared `@ai_runtime_options` decorator. |
| `commands/system.py` | Click adapters + Rich/JSON formatters for `version`, `profiles`, `doctor`, and `prefetch-models`. |
| `commands/pipeline.py` | Click adapters for `ingest`, `annotate`, `translate`, `verify-db`, and `reconcile-deletions`. |
| `config.py` | `PhotosphereSettings` (`pydantic-settings`), profile discovery/validation (`discover_profiles`, `normalize_profile_name`), read path resolution (`resolve_photosphere_config_path`), and init write target resolution (`resolve_init_target_config_path`). |
| `doctor.py` | Headless `run_doctor() -> DoctorReport` inspecting config, credentials, cached models, compute device, `av`, and `pillow_heif`. |
| `models/config.py` | Canonical `PhotosphereConfig` Pydantic schema (`photosphere.config.json` v1), `load_and_validate_config()`, and atomic `write_config_atomic()`. |
| `models/database.py` | Canonical GCS DB Pydantic models (`MediaRecord`, `MediaDatabase`, `KeyValueDictionary`, `AlbumRecord`, `DeletedDatabase`, `SkippedManifest`), DB filename constants, and `parse_gs_uri()`. |
| `storage/gcs_client.py` | `GCSStorageClient` (bucket storage-class verification, conditional `if_generation_match` atomic JSON/blob uploads) and `resolve_credentials_source()`. |
| `storage/rest_client.py` | `GoogleRestClient` (GCP/Firebase REST calls, 403 quota-header retry, LRO polling, shared `enable_services()`). |
| `storage/kv_store.py` | `KeyValueStore`: O(1) reverse-indexed, schema-validated minified JSON dictionary store with atomic disk flush. |
| `storage/checkpoint.py` | `CheckpointStore` & `CheckpointEntry`: append-only NDJSON write-ahead log for crash-safe ingestion resume. |
| `media/` | `base.py` (SHA-1, extension routing, `MediaMetadata`), `gps.py` (geohash & DMS conversion), `image.py` (lazy `pillow-heif`, EXIF, 16×16 `average_hash`, 280×280 JPEG thumbnails, in-memory AI resize), `video.py` (PyAV metadata, rotation, wavelet collage hash, optional first-frame thumbnail). |
| `dedup/` | `hashing.py` (`PerceptualHashIndex` for pre-decoded Hamming similarity reuse) and `skipped.py` (`SkippedManager` moving rejected/duplicate files into `skipped/` with atomic `skipped_manifest.json`). |
| `ai/` | `protocol.py` (`AIProvider` `Protocol`, device/dtype resolution, `configure_hf_cache_env`, `analyze_with_retry`, `release_ai_provider`), `normalize.py` (shared `TAGS_PROMPT`, caption/tag normalization), `moondream2.py` (local vision provider), `remote.py` (HTTP vision provider), `translator.py` (`OpusMTTranslator` via `transformers` Marian), `prefetch.py` (`inspect_cached_models`, `prefetch_all_models`). |
| `pipeline/` | `common.py` (shared DB load/commit/serialize, bucket verification, `sync_target_language_dictionaries`), `ingest.py`, `annotate.py`, `reconcile.py`, `verify.py`. |
| `init/` | `command.py` (`photosphere init` Click command + `prompt_console_step`), `provisioner.py` (`BootstrapProvisioner` idempotent GCP/Firebase setup + config backup/restore), `templates/` (`cors.json`, `storage.rules`). |
| `deploy/` | `command.py` (`photosphere deploy` Click command with `--dry-run` and `--json`) and `deployer.py` (`CloudRunDeployer` idempotent Cloud Run v2 deployment + Firebase Auth authorized domain sync). |
| `progress.py` | `TqdmPrintLogger` (structlog compatibility with active bars), `tqdm_progress()`, and `truncate_label()`. |

---

## 3. Core Logic & Execution Flows

### 3.1 Configuration, Profiles & Credentials

- **Profile isolation:** Per-profile state lives under `~/.photosphere/profiles/<profile>/` (`photosphere.config.json`, `cache/`, `skipped/`). AI model weights are shared across profiles under `~/.photosphere/cache/` (`huggingface/`, `opus_mt/`, overrideable via `PHOTOSPHERE_MODELS_DIR`). `PHOTOSPHERE_CACHE_DIR` and `PHOTOSPHERE_MODELS_DIR` are strictly orthogonal.
- **Read path precedence (`resolve_photosphere_config_path`):**
  1. Explicit `--config-file <path>` (fails fast if missing)
  2. `PHOTOSPHERE_CONFIG_PATH` environment variable (fails fast if missing)
  3. `~/.photosphere/profiles/<profile>/photosphere.config.json`
  4. *Default profile only:* `./photosphere.config.json`, then `../photosphere.config.json` (retained for Docker `/app/photosphere.config.json` and repo-root workflows).
- **Write path precedence (`resolve_init_target_config_path`):**
  1. Explicit `--config-file <path>`
  2. `PHOTOSPHERE_CONFIG_PATH`
  3. `~/.photosphere/profiles/<profile>/photosphere.config.json` (never implicitly overwrites `CWD/photosphere.config.json`).
- **Single-parse JSON loading & safe fallback:** `_PhotosphereJsonSource` reads exclusively from a `_PRELOADED_JSON_SETTINGS` `ContextVar` populated inside `PhotosphereSettings.require_runtime_config()`. Direct `PhotosphereSettings(profile=...)` instantiation (used by `run_doctor()` error fallbacks, `prefetch_all_models()`, and `STORAGE_EMULATOR_HOST`) never touches disk JSON, preventing crashes on corrupt config files or cross-profile leakage.
- **GCP credential precedence (`resolve_credentials_source`):**
  `STORAGE_EMULATOR_HOST` (when `allow_emulator=True`) > `--creds` > `GOOGLE_APPLICATION_CREDENTIALS` > `~/.photosphere/credentials.json` > `gcloud` ADC.

### 3.2 Ingestion Pipeline (`IngestPipeline`)

1. **Pre-flight:** Verify bucket storage classes (`strict=not dry_run`), validate checkpoint `routing_mode`, download remote `photosphere_database_cloud.json` and `en_*` dictionaries (`flush=not dry_run`), and build `PerceptualHashIndex` + `known_target_uris`.
2. **Per-file processing:**
   - Classify extension (`IMAGE` / `VIDEO` / unsupported -> `skipped/`).
   - Compute raw byte SHA-1; check `resumable_sha1s` (from checkpoint) and `db_records` (exact duplicate -> `skipped/`).
   - Single-pass media decode (`ImageProcessor.process_for_ingest` or `VideoProcessor.process`), skipping thumbnail generation on duplicates, resumed items, and non-preview `--dry-run` runs.
   - Check `target_key_collision` under the active routing mode (`chronological`: `result/YYYY/MM/DD/<name>` or `no_datetime/<name>`; `preserve`: relative path from `input_dir`).
   - For novel items: reuse annotations via `PerceptualHashIndex` (`>= 90%` Hamming similarity), or run `analyze_with_retry` using the in-memory `ai_image` (zero double-decode for both `Moondream2Provider` and `RemoteMoondreamProvider`).
   - Upload media (`if_generation_match=0`) + thumbnail to `media_bucket`, append a string-based `CheckpointEntry` (`labels: list[str]`, `caption: str | None`) to `ingest_checkpoint.ndjson`.
3. **Crash-safe resume & commits:**
   - Resuming after an interruption before `commit_every` re-registers `entry.labels` and `entry.caption` strings against the remote `en_*` dictionaries, eliminating dangling or colliding integer indexes.
   - Every `commit_every` uploads, `commit_media_and_english_dbs()` flushes and atomically uploads `en_labels`, `en_captions`, and `photosphere_database_cloud.json` (in that order, using `if_generation_match`) and clears the checkpoint.
4. **Post-loop finalization:** Commits any residual records, releases vision model weights (`release_ai_provider`) even when total uploads were an exact multiple of `commit_every`, and runs `sync_target_language_dictionaries` whenever `target_lang != "en"` and either fresh AI annotations ran or `en_*` dictionaries grew (including from resumed checkpoints).

### 3.3 Backfill Annotation (`AnnotatePipeline`)

- Seeds `PerceptualHashIndex` **only with fully annotated records** (both `label_indexes` and `caption_index` present), preventing `--include-partial` candidates from self-matching at 100% similarity and skipping backfill.
- Resolves input images locally first (`--local-media-dir`), falling back to GCS thumbnails (or originals only with `--use-source-bucket`).
- Commits periodically every `commit_every` updates, releases vision weights, and translates newly added English entries.

### 3.4 Translation, Verification & Soft-Delete Reconciliation

- **Translation (`sync_target_language_dictionaries`):** Shared by `photosphere translate`, `IngestPipeline`, `AnnotatePipeline`, and future Web View callers. Rejects blank `target_lang`, verifies bucket classes when invoked standalone, short-circuits on `target_lang == "en"` without overwriting `en_*`, sanitizes MT meta-notes, and calls `OpusMTTranslator.release()` in `finally:`.
- **Verification (`verify_remote_databases`):** Validates bucket classes and all 5 remote JSON databases (`media`, `labels`, `captions`, `albums`, `deleted`) without writing local cache files or importing `photosphere.ai`, wrapping any Pydantic `ValidationError` or unexpected JSON shape in `StorageSyncError`.
- **Reconciliation (`ReconcileDeletionsPipeline`):** Deduplicates `photosphere_deleted.json`, requires `photosphere_database_cloud.json` to exist (`init_db=False`) when deletion targets are present (preventing accidental queue wipe on wrong bucket/404), deletes source and thumbnail blobs idempotently, prunes album references, and retries once on HTTP 412 conflict while updating `photosphere_deleted.json` so concurrent web-app deletions are preserved.

---

## 4. Error-Handling Contract

Domain modules raise typed runtime exceptions; **only the Click command boundary** translates them into `click.ClickException`, `click.BadParameter`, or `SystemExit(1)`:

| Exception | Module | Meaning |
| :--- | :--- | :--- |
| `ConfigFileError` | `config.py` | Missing, unreadable, or schema-invalid `photosphere.config.json` / init templates. |
| `StorageSyncError` | `storage/gcs_client.py` | Missing/invalid GCP credentials, GCS I/O failures, invalid remote DB schemas. |
| `BucketClassError` | `storage/gcs_client.py` | Subclass of `StorageSyncError`: bucket storage class mismatch (`ARCHIVE` vs `STANDARD`). |
| `StorageConflictError` | `storage/gcs_client.py` | Subclass of `StorageSyncError`: HTTP 412 `if_generation_match` concurrent-write conflict. |
| `RestApiError` | `storage/rest_client.py` | Non-allowed HTTP error from GCP/Firebase REST APIs or LRO timeout (`504 DEADLINE_EXCEEDED`). |
| `AINotConfiguredError` | `ai/protocol.py` | Missing `[ai]` extras, failed model load, or remote HTTP 401/403 auth failure (never retried). |
| `AIInferenceError` | `ai/protocol.py` | Transient per-item vision failure or empty caption+tags (retried up to `ai_max_retries`). |
| `MediaDecodeError` | `media/base.py` | Corrupt/unreadable image or video container (moved to `skipped/` as `processing_error`). |
| `CheckpointModeMismatchError` | `storage/checkpoint.py` | Resuming an existing checkpoint under a different `--routing-mode`. |
| `DeployError` | `deploy/deployer.py` | Invalid Cloud Run region/service name or missing service URL after deployment. |

---

## 5. Key Invariants & Assumptions

1. **Fast startup & strict lazy imports:** Package `__init__.py` files (`ai/`, `storage/`, `init/`, `deploy/`) use PEP 562 `__getattr__` lazy exports, and Click commands/pipelines import heavy libraries inside function bodies. Importing `photosphere.main` must never load `av`, `pillow_heif`, `imagehash`, `google.cloud.storage`, `requests`, `google.auth`, `rich`, or `photosphere.ai` (enforced by a subprocess `sys.modules` test in `tests/test_main.py`).
2. **Core CLI requires zero ML dependencies:** Running core commands and tests must never require `torch`, `transformers`, or downloaded model weights.
3. **In-process multi-call safety (Web View assumption):** Calling services repeatedly in one Python process with different options (e.g., `offline=True` followed by `offline=False`) must not leak process state: `configure_hf_cache_env(..., offline=False)` explicitly clears `HF_HUB_OFFLINE` / `TRANSFORMERS_OFFLINE`, and both `Moondream2Provider` and `OpusMTTranslator` release accelerator memory via `release()`.
4. **PIL image ownership across retries:** `analyze(image_path)` owns and closes its decoded `Image.Image`; `analyze_image(rgb_image)` borrows the caller's image and must never close or mutate it in place so `analyze_with_retry` can safely reuse it on retry.
5. **Graceful metadata degradation:** Non-finite or out-of-range EXIF / QuickTime ISO-6709 GPS coordinates (`lat ∉ [-90, 90]`, `lon ∉ [-180, 180]`) degrade to `(None, None)` during extraction instead of failing `MediaRecord` validation after blobs are uploaded.
6. **Optimistic concurrency assumption:** Remote JSON databases in GCS are designed for low-concurrency single-admin CLI writes coordinated with the SSR web app via GCS object generations (`if_generation_match`). Concurrent CLI writers fail fast with `StorageConflictError` (HTTP 412) rather than silently clobbering updates.
7. **Contract parity:** All JSON databases conform strictly to `contracts/*.schema.json` (flat SHA-1-keyed objects, stringified unsigned-integer KV dictionaries, no legacy v2 TinyDB `_default` wrappers or `.pb` files).

---

## 6. Best Practices & Development Rules

- **Keep `main.py` minimal:** Add new commands in `commands/` (or a domain `command.py`) and register them via `cli.add_command(...)`. Put all business logic in Click-free service functions returning Pydantic models.
- **Support both human and machine consumers:** Every command that renders Rich tables or human prose (`profiles`, `doctor`, `translate`, `deploy`) should expose `--json` emitting a deterministic JSON payload.
- **No `sys.argv` scraping:** Handle subcommand-specific confirmation behavior inside the subcommand (e.g., `init` skips the root profile prompt and calls `confirm_active_profile()` only when `not non_interactive`).
- **Keep complexity low & types strict:** Enforced by `ruff.toml` (`max-complexity = 10`, line length `88`), `pyright`, and `mypy`.
- **Mirrored test suite:** Every source package under `src/photosphere/<pkg>/` has a corresponding offline test module under `tests/<pkg>/`. Patch canonical source modules (not re-exports) when writing unit tests.
- **Standard verification gate:**
  ```bash
  cd cli
  uv run ruff check .
  uv run ruff format --check .
  uv run pyright src tests
  uv run mypy src tests
  uv run pytest --cov=photosphere tests
  ```
