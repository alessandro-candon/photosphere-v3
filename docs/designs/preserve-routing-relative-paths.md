# Relative Path Preservation and Absolute Path Rejection in `photosphere ingest --routing-mode preserve`

*   **Author:** alessandro-candon
*   **Status:** Draft
*   **Date:** 2026-12-20

--------------------------------------------------------------------------------

## Overview

`photosphere ingest` supports two cloud object routing modes: `chronological` (default, organizing files under `result/YYYY/MM/DD/<file>` or `no_datetime/<file>`) and `preserve`. Today, `preserve` strips the `input_dir` prefix from every destination key and accepts arbitrary absolute paths without validation.

This design changes `--routing-mode preserve` so that the current working directory (`CWD`) acts as the bucket root anchor. Valid relative paths preserve their normalized `input_dir` prefix plus internal subdirectories in GCS, `.` maps `CWD` directly to the bucket root, and absolute paths, `..` escapes, symlinks, and reserved `thumbnails/` collisions fail fast before any GCS network calls or file scanning.

## The Problem

1. **Prefix Loss on Relative Paths:** `_build_remote_object_key` currently computes `source_path.relative_to(input_dir)`. Running `photosphere ingest --routing-mode preserve vacanze/12-mesi-edo` uploads `foto.jpg` at the bucket root instead of `vacanze/12-mesi-edo/foto.jpg`.
2. **Unbounded Absolute & Escaping Paths:** Passing `/home/utente/12-mesi-edo` or `../12-mesi-edo` is accepted and only strips `input_dir`, rather than rejecting paths that have no unambiguous relative root under `CWD`.
3. **Symlink & Reserved-Prefix Hazards:** Symlinks (either `input_dir` itself or files/subdirectories inside `input_dir`) can escape `CWD` or rewrite keys silently via `.resolve()`. Additionally, uploading files under `thumbnails/` in `preserve` mode can collide with generated thumbnails written to `thumbnails/<name>` in `media_bucket`.

## Goals

*   Preserve the full normalized relative `input_dir` prefix and internal subdirectories in GCS object keys when `--routing-mode preserve` is used (e.g., `vacanze/12-mesi-edo/foto.jpg`).
*   Map `.` in `--routing-mode preserve` directly to the bucket root while preserving internal subdirectories (e.g., `sub/foto.jpg`).
*   Reject absolute paths in `--routing-mode preserve` before any GCS bucket verification, database loading, or file scanning, with an explicit error explaining why and instructing the user to `cd` into the desired root directory and pass a relative path.
*   Reject relative paths escaping `CWD` (via `..` or symlinks), as well as symlinks inside `input_dir`, before uploading.
*   Block and fail when `preserve` mode would upload objects under the reserved `thumbnails/` GCS prefix.
*   Emit a `stderr` warning when non-trivial lexical normalization alters `input_dir` (including `./12-mesi-edo` and `vacanze/../12-mesi-edo`), while keeping trailing slashes (`12-mesi-edo/`) silent.
*   Isolate all `preserve` path validation, normalization, symlink, and reserved-prefix rules in a dedicated, pure helper/module.
*   Keep `--routing-mode chronological` completely unchanged for both relative and absolute paths.

## Non-Goals

*   Migrating or maintaining backward compatibility for `ingest_checkpoint.ndjson` entries created under the previous `preserve` behavior (single-user tool).
*   Adding `--base-dir` or `--prefix` CLI flags to allow absolute paths in `preserve` mode.
*   Modifying local `skipped/` directory behavior or `chronological` routing rules.

## Critical User Journeys (CUJs)

### CUJ 1: Ingesting a Relative Subdirectory in `preserve` Mode

*   **Given**: The user's `CWD` is `/home/utente` and `/home/utente/vacanze/12-mesi-edo/sub/foto.jpg` exists with no symlinks.
*   **When**: The user runs `photosphere ingest vacanze/12-mesi-edo --routing-mode preserve`.
*   **Then**: Validation passes with no warnings, and the file is planned/uploaded with GCS key `vacanze/12-mesi-edo/sub/foto.jpg`.

### CUJ 2: Ingesting Current Directory (`.`) in `preserve` Mode

*   **Given**: The user's `CWD` is `/home/utente/12-mesi-edo` containing `foto.jpg` and `sub/foto2.jpg`, and no `thumbnails/` directory.
*   **When**: The user runs `photosphere ingest . --routing-mode preserve`.
*   **Then**: The files are planned/uploaded at the bucket root as `foto.jpg` and `sub/foto2.jpg`.

### CUJ 3: Rejecting an Absolute Path in `preserve` Mode

*   **Given**: Any `CWD`.
*   **When**: The user runs `photosphere ingest /home/utente/12-mesi-edo --routing-mode preserve`.
*   **Then**: The command fails immediately before GCS verification or scanning, exiting non-zero with a clear message explaining that `preserve` derives bucket keys relative to `CWD` and suggesting `cd` into the root folder followed by a relative path.

### CUJ 4: Rejecting `..` Escapes, Symlinks, and `thumbnails/` Collisions

*   **Given**: An input path such as `../12-mesi-edo`, a symlink `link -> /mnt/nas/12-mesi-edo`, an internal symlink `12-mesi-edo/s -> /outside`, or files under `thumbnails/`.
*   **When**: The user runs `photosphere ingest <path> --routing-mode preserve`.
*   **Then**: The command fails fast with an explicit error identifying the violation (CWD escape, symlink, or reserved `thumbnails/` prefix) without touching GCS.

### CUJ 5: Non-Trivial Relative Path Normalization Warning

*   **Given**: `CWD` is `/home/utente` and `12-mesi-edo/foto.jpg` exists.
*   **When**: The user runs `photosphere ingest ./12-mesi-edo --routing-mode preserve` or `photosphere ingest vacanze/../12-mesi-edo --routing-mode preserve`.
*   **Then**: A warning is emitted to `stderr` showing the normalized prefix `12-mesi-edo`, `stdout` remains clean JSON, and the file is uploaded as `12-mesi-edo/foto.jpg`.

## Technical Plan (Architecture)

All `preserve`-mode path validation, normalization, symlink rejection, reserved-prefix blocking, and key construction are isolated in a dedicated pure module (`cli/src/photosphere/pipeline/preserve_paths.py`). `IngestPipeline.run` invokes this module before any GCS calls, checkpoint checks, or file uploads when `routing_mode == "preserve"`, while `chronological` mode bypasses it completely.

```text
CLI: photosphere ingest <raw_input_dir> --routing-mode <mode>
  │  (click.Path(exists=True, file_okay=False, path_type=str))
  ▼
IngestPipeline.run(input_dir, routing_mode, base_dir=None)
  │
  ├── routing_mode == "chronological" ──────────────────────► Existing flow (relative & absolute OK)
  │
  └── routing_mode == "preserve"
        │
        ▼
  [1] validate_and_normalize_preserve_input_dir(raw_input, base_dir or Path.cwd())
        ├── Absolute path?            ──► raise PreserveRoutingPathError (explain + suggest cd)
        ├── Lexical ".." escape?      ──► raise PreserveRoutingPathError
        ├── Symlink component/target? ──► raise PreserveRoutingPathError
        ├── Prefix == "thumbnails/*"? ──► raise PreserveRoutingPathError
        └── Non-trivial norm?         ──► logger.warning(..., to stderr)
        │
        ▼
  [2] validate_preserve_scan_tree(scan_root, prefix)
        ├── Any internal symlink?     ──► raise PreserveRoutingPathError
        ├── Any key in "thumbnails/"? ──► raise PreserveRoutingPathError
        └── Returns sorted file list
        │
        ▼
  [3] verify_buckets() ─► DB/KV load ─► _process_single_file()
                                          └─ build_preserve_object_key(file_path, scan_root, prefix)
                                             => (prefix / file_path.relative_to(scan_root)).as_posix()
```

### Component Breakdown

1. **Isolated Path Policy Module (`cli/src/photosphere/pipeline/preserve_paths.py`)**
   * `PreserveRoutingPathError(RuntimeError)`: Dedicated exception caught at the CLI boundary (`click.ClickException`).
   * `PreservePathResolution`: Dataclass holding `scan_root: Path` (the directory under `base_dir` to scan), `prefix: Path` (the normalized relative prefix, where `.` elides naturally on join), and `normalized_from: str | None` (populated only when normalization changes `raw_input` beyond stripping trailing `/`).
   * `validate_and_normalize_preserve_input_dir(raw_input: str | Path, *, base_dir: Path | None = None) -> PreservePathResolution`:
     * Rejects empty/whitespace strings and absolute paths (`os.path.isabs` / `Path.is_absolute()`) with an explicit message explaining that `preserve` maps GCS keys relative to `CWD` and suggesting `cd` into the root folder + relative path.
     * Normalizes lexically via `os.path.normpath(raw_str)` and rejects `..` escapes.
     * Rejects symlinks by checking every path segment from `effective_base` through the target for `is_symlink()`, and verifying `resolve()` containment inside `effective_base.resolve()`.
     * Rejects `thumbnails` / `thumbnails/...` prefixes immediately.
     * Computes `normalized_from` by comparing `raw_str.rstrip("/")` against `norm_str`, so `12-mesi-edo/` and `./` are silent while `./12-mesi-edo` and `vacanze/../12-mesi-edo` trigger a `stderr` warning.
   * `validate_preserve_scan_tree(scan_root: Path, *, prefix: Path) -> list[Path]`:
     * Traverses `scan_root` without following symlinks (`os.walk(..., followlinks=False)` or `Path` checks), raising `PreserveRoutingPathError` if any directory or file is a symlink.
     * Checks every candidate file's computed GCS key via `build_preserve_object_key` and raises `PreserveRoutingPathError` if any key falls under `thumbnails/`.
   * `build_preserve_object_key(file_path: Path, scan_root: Path, prefix: Path) -> str`:
     * Computes `(prefix / file_path.relative_to(scan_root)).as_posix()`. Because `Path(".") / Path("sub/foto.jpg") == Path("sub/foto.jpg")` and `Path("vacanze/12-mesi-edo") / Path("foto.jpg") == Path("vacanze/12-mesi-edo/foto.jpg")`, `.` and nested relative paths share one uniform code path.

2. **CLI Boundary (`cli/src/photosphere/commands/pipeline.py`)**
   * `ingest_command` uses `path_type=str` on `input_dir` so raw inputs like `./12-mesi-edo` reach `IngestPipeline.run` intact before `pathlib.Path` strips `./`.
   * `PreserveRoutingPathError` is added to the `except (...)` tuple converted to `click.ClickException`.
   * `--routing-mode` help text is updated to describe `CWD`-relative prefix preservation.

3. **Pipeline Integration (`cli/src/photosphere/pipeline/ingest.py`)**
   * `IngestPipeline.run` accepts `input_dir: str | Path` and `base_dir: Path | None = None` (defaulting to `Path.cwd()` for testability without `os.chdir()`).
   * When `routing_mode == "preserve"`, pre-flight validation and tree scanning run before `verify_buckets()`, checkpoint validation, and DB loading.
   * `_build_remote_object_key` delegates to `build_preserve_object_key` when `routing_mode == "preserve"`.

## Alternatives Considered

### Alternative A: Add `--base-dir` / `--prefix` CLI Flag to Support Absolute Paths

*   **Pros**: Allows scripts, cron jobs, and CI pipelines to pass absolute `input_dir` paths in `--routing-mode preserve` without changing working directory (`cd`).
*   **Cons**: Adds an extra CLI option to document, validate, and remember, increasing cognitive overhead for interactive single-user CLI usage.
*   **Reason for Rejection**: Rejected by author: CLI simplicity is prioritized over scriptability without `cd`; rejecting absolute paths with a clear `cd` hint keeps the mental model of `CWD` as bucket root unambiguous.

### Alternative B: Silent Lexical Normalization Without Warnings

*   **Pros**: Simpler implementation without raw-string inspection in Click (`path_type=Path` could remain unchanged) and zero `stderr` warning noise on `./dir` or `a/../b`.
*   **Cons**: Non-trivial rewrites like `vacanze/../12-mesi-edo` or `./12-mesi-edo` happen silently, giving no feedback about the resulting GCS key prefix before upload.
*   **Reason for Rejection**: Rejected by author: non-trivial normalizations (including `./12-mesi-edo` and `vacanze/../12-mesi-edo`) must emit an explicit `stderr` warning, while trailing slashes (`12-mesi-edo/`) remain silent.

### Alternative C: Lexical-Only Symlink Handling (Accepting Symlinks Inside `CWD` or `input_dir`)

*   **Pros**: Allows users to organize local symlinks pointing to external disks/NAS folders under `CWD` and upload them under their symlink names.
*   **Cons**: Breaks containment guarantees by uploading files outside `CWD`, creates ambiguity between logical vs. resolved `.relative_to()` keys, and risks silent key rewrites.
*   **Reason for Rejection**: Rejected by author: all symlinks (both `input_dir` pointing outside `CWD` and internal symlinks inside `input_dir`) must be rejected explicitly in `preserve` mode.

--------------------------------------------------------------------------------

## Detailed Implementation Plan

### Target Files to Create/Modify

#### 1. `cli/src/photosphere/pipeline/preserve_paths.py` (Create)

*   **Type / Scope**: Python Pipeline Policy Module
*   **Proposed Changes**: Isolate all `--routing-mode preserve` path rules in one pure module:
    *   Define `PreserveRoutingPathError(RuntimeError)` for all pre-flight path violations.
    *   Define `PreservePathResolution` dataclass with fields `scan_root: Path`, `prefix: Path`, and `normalized_from: str | None`.
    *   Implement `validate_and_normalize_preserve_input_dir(raw_input: str | Path, *, base_dir: Path | None = None) -> PreservePathResolution`: reject empty/whitespace paths; reject absolute paths with a clear message explaining `CWD`-relative mapping and suggesting `cd` + relative path; lexically normalize with `os.path.normpath` and reject `..` escapes; reject symlinks on `raw_input` or any parent segment under `base_dir`, and verify `resolve()` containment; reject `thumbnails` / `thumbnails/...` prefixes; set `normalized_from` when `raw_str.rstrip("/") != norm_str`.
    *   Implement `validate_preserve_scan_tree(scan_root: Path, *, prefix: Path) -> list[Path]`: walk `scan_root` without following symlinks, reject any internal symlinked file or directory, verify every computed GCS key does not start with `thumbnails/`, and return the sorted file list.
    *   Implement `build_preserve_object_key(file_path: Path, scan_root: Path, prefix: Path) -> str`: return `(prefix / file_path.relative_to(scan_root)).as_posix()`.

#### 2. `cli/src/photosphere/pipeline/ingest.py` (Modify)

*   **Type / Scope**: Core Ingestion Pipeline
*   **Proposed Changes**:
    *   Update `IngestPipeline.run` signature to accept `input_dir: str | Path` and `base_dir: Path | None = None`.
    *   When `routing_mode == "preserve"`, call `validate_and_normalize_preserve_input_dir` and `validate_preserve_scan_tree` at the top of `run()` before `verify_buckets()`, `checkpoint.validate_routing_mode()`, DB loading, and processing. Emit `logger.warning("ingest_preserve_path_normalized", ...)` to `stderr` if `normalized_from` is set.
    *   When `routing_mode == "chronological"`, convert `input_dir` to `Path(input_dir)` and keep existing behavior unchanged.
    *   Update `_build_remote_object_key` (and its callers in `_process_single_file` / `run`) to accept `preserve_prefix: Path | None` and delegate to `build_preserve_object_key` when `routing_mode == "preserve"`.

#### 3. `cli/src/photosphere/commands/pipeline.py` (Modify)

*   **Type / Scope**: Click CLI Command
*   **Proposed Changes**:
    *   Change `ingest_command` `input_dir` Click argument `path_type=Path` to `path_type=str` so raw inputs such as `./12-mesi-edo` are not stripped before `IngestPipeline.run` inspects them.
    *   Update `--routing-mode` help text to document `CWD`-relative prefix preservation for `preserve`.
    *   Add `PreserveRoutingPathError` to the `except (...)` tuple converted to `click.ClickException`.

#### 4. `README.md` (Modify)

*   **Type / Scope**: Project Documentation
*   **Proposed Changes**: Update the `--routing-mode preserve` example (replacing `~/Pictures/Trip`) and routing table description to document the `CWD`-relative requirement, `cd` workflow, and `.` vs. `<subdir>` prefix behavior.

#### 5. `cli/tests/pipeline/test_preserve_paths.py` (Create)

*   **Type / Scope**: Unit Tests
*   **Proposed Changes**: Test `preserve_paths.py` in isolation: absolute path rejection and error guidance; `..` lexical escape rejection; symlink `input_dir` rejection; internal symlink rejection; non-trivial normalization warning flags (`./12-mesi-edo`, `vacanze/../12-mesi-edo`) vs. silent trailing `/`; `.` vs. `vacanze/12-mesi-edo` key output; and `thumbnails/` prefix blocking.

#### 6. `cli/tests/pipeline/test_ingest.py` (Modify)

*   **Type / Scope**: Pipeline Tests
*   **Proposed Changes**: Verify `IngestPipeline.run(..., routing_mode="preserve")` fails fast before any GCS calls on invalid paths, emits `structlog` warning on non-trivial normalization, preserves relative prefixes in planned/uploaded keys, and keeps `routing_mode="chronological"` working with absolute paths.

#### 7. `cli/tests/test_main.py` (Modify)

*   **Type / Scope**: CLI Tests
*   **Proposed Changes**: Update `test_ingest_cli_dry_run_and_routing_mode` (which currently passes an absolute `tmp_path` to `--routing-mode preserve`) to test relative `CWD`-anchored `preserve` invocations, verify `stdout` remains valid JSON when `stderr` warnings are emitted, and assert non-zero `ClickException` exit on absolute paths.

### Verification Plan

*   **Unit & CLI Tests**: `uv run pytest tests/pipeline/test_preserve_paths.py tests/pipeline/test_ingest.py tests/test_main.py` (from `cli/`) and full `uv run pytest` suite.
*   **Static Analysis & Type Checking**: `uv run mypy src` (from `cli/`).

--------------------------------------------------------------------------------

*Drafted with EGM*
