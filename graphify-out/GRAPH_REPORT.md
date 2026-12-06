# Graph Report - photosphere-v3  (2026-12-06)

## Corpus Check
- 267 files · ~2,531,662 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2710 nodes · 6375 edges · 145 communities (126 shown, 19 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 780 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `63349e6d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- demo/app/composables/usePhotosphereApi.ts
- nuxt-imports-stub.ts
- file-database-cache.ts
- make_gcs
- AnnotatePipeline
- StorageSyncError
- IngestPipeline
- PhotosphereSettings
- demo-engine.ts
- pathlib
- ingest
- map.vue
- Button.vue
- deploy/command.py
- settings.ts
- KeyValueStore
- ReconcileDeletionsPipeline
- test_bootstrap.py
- EasyNMTTranslator
- SearchFilterBar.vue
- init/command.py
- Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`
- media-cache.service.ts
- video.py
- find_similar_annotated_record
- VideoProcessor
- MediaDatabaseSnapshot
- deleted-cache.ts
- auth.service.ts
- [albumName].vue
- protocol.py
- MediaAnnotation
- verify_db
- BootstrapProvisioner
- CheckpointEntry
- albums/index.vue
- test_moondream2.py
- models.py
- map-heatmap.test.ts
- Target Files to Create/Modify
- main.py
- MediaLightbox.vue
- ssr/package.json
- test_remote_provider_auth_and_transient_errors
- ssr/app/composables/usePhotosphereApi.ts
- demo/package.json
- SkippedManager
- conftest.py
- Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)
- GoogleRestClient
- RemoteMoondreamProvider
- FakeBlob
- properties
- Target Files to Create/Modify
- dependencies
- cli
- remote.py
- albums.schema.json
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- media-filters.ts
- Detailed Implementation
- settings.vue
- dependencies
- components.json
- build_demo_dataset.py
- Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite
- translator.py
- auth
- properties
- types.ts
- MapSettingsCard.vue
- albums-cache.ts
- properties
- demo/nuxt.config.ts
- database-contracts.test.ts
- Target Files to Create/Modify
- kv_dictionary.schema.json
- pipeline
- gcp
- Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture
- 11. `./ssr/app/types/leaflet-heat.d.ts` (Create)
- media_database.schema.json
- properties
- i18n/index.ts
- MediaTile.vue
- devDependencies
- scripts
- deleted.schema.json
- properties
- scripts
- Photosphere
- Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap
- Commands Reference
- test_deploy.py
- photosphere_config.schema.json
- PerceptualHashIndex
- GCSStorageClient
- CLI Refactor Follow-ups (Post-Review Hardening)
- moondream2_snapshot_dir
- Moondream2Provider
- devDependencies
- MediaMetadata
- CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits
- location-proxy.service.ts
- CheckpointStore
- MediaRecord
- Alternatives Considered
- CheckpointModeMismatchError
- .prettierrc.json
- MediaRecord
- items
- contracts
- Photosphere Static Demo
- Target Files to Create/Modify
- Alternatives Considered
- ssr/tsconfig.json
- latitude
- longitude
- infra
- 4. CLI Package Design (`cli/`)
- Photosphere v3 SSR Webapp
- average_hash
- caption_index
- created_at
- created_at_timestamp
- file_type
- thumbnail_bucket_uri
- demo/tsconfig.json
- 2026-11-15_DRIFT_REPORT.md
- leaflet-heat.d.ts
- photosphere
- Alternatives Considered
- Critical User Journeys (CUJs)
- _is_interactive_tty

## God Nodes (most connected - your core abstractions)
1. `PhotosphereSettings` - 61 edges
2. `KeyValueStore` - 49 edges
3. `MediaRecord` - 47 edges
4. `IngestPipeline` - 46 edges
5. `h3` - 42 edges
6. `BootstrapProvisioner` - 41 edges
7. `cli()` - 39 edges
8. `useAppI18n()` - 39 edges
9. `StorageSyncError` - 36 edges
10. `GCSStorageClient` - 36 edges

## Surprising Connections (you probably didn't know these)
- `Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Future Improvements` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Open Questions` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `The Problem` --references--> `KeyValueStore`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/translator.py
- `The Problem` --references--> `_PhotosphereJsonSource`  [INFERRED]
  docs/designs/host-native-cli-packaging.md → cli/src/photosphere/config.py

## Import Cycles
- None detected.

## Communities (145 total, 19 thin omitted)

### Community 0 - "demo/app/composables/usePhotosphereApi.ts"
Cohesion: 0.09
Nodes (24): useFirebaseAuth(), getDemoEngine(), PhotosphereApiError, usePhotosphereApi(), DEMO_TOKEN, DEMO_USER, Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), authStore (+16 more)

### Community 1 - "nuxt-imports-stub.ts"
Cohesion: 0.08
Nodes (25): PUBLIC_DIR, attachRequestLogger(), createRequestLogger(), resetMediaLruCacheForTests(), invalidateAlbumsCache(), invalidateDeletedCache(), invalidateFileDatabaseCache(), loadJsonDatabase() (+17 more)

### Community 2 - "file-database-cache.ts"
Cohesion: 0.13
Nodes (25): h3, SearchSuggestionItem, getEventLogger(), dbSingleFlight, dictSingleFlight, getLanguageDictionaries(), getMediaDatabase(), languageDictCache (+17 more)

### Community 3 - "make_gcs"
Cohesion: 0.14
Nodes (15): create_sample_jpeg(), FakeAIProvider, make_gcs(), test_end_to_end_ingest_no_ai_then_annotate_then_verify_db(), test_annotate_pipeline_backfills_only_unannotated_records(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption() (+7 more)

### Community 4 - "AnnotatePipeline"
Cohesion: 0.22
Nodes (4): AnnotatePipeline, AnnotateSummary, _needs_annotation(), _parse_gs_uri()

### Community 5 - "StorageSyncError"
Cohesion: 0.18
Nodes (13): StorageConflictError, StorageSyncError, 1. `cli/src/photosphere/storage/gcs_client.py` (Modify), 1. GCS Precondition Conflict Handling (`cli/src/photosphere/storage/gcs_client.py`), 3. `cli/src/photosphere/ai/translator.py` (Modify), 6. `cli/tests/<pkg>/__init__.py` (Create — 7 files), 7. `cli/tests/storage/test_gcs_client.py` (Modify), Alternative A: Raise `StorageSyncError` Directly Without a Subclass (+5 more)

### Community 6 - "IngestPipeline"
Cohesion: 0.14
Nodes (8): _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, 10. `cli/src/photosphere/pipeline/ingest.py` (Modify), 1. CLI-Only `--routing-mode` & Config Schema Removal, 3. Read-Only `--dry-run` Output Contract, Technical Plan (Architecture)

### Community 7 - "PhotosphereSettings"
Cohesion: 0.07
Nodes (14): ConfigFileError, default_models_dir(), _extract_settings_from_json(), normalize_profile_name(), _PhotosphereJsonSource, PhotosphereSettings, profile_display_name(), profile_root_dir() (+6 more)

### Community 8 - "demo-engine.ts"
Cohesion: 0.05
Nodes (11): createDemoEngine(), DemoApiError, DemoEngine, DemoEngineOptions, DemoMediaManifest, DemoMediaManifestEntry, DemoStorageLike, joinBaseUrl() (+3 more)

### Community 9 - "pathlib"
Cohesion: 0.07
Nodes (23): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, classify_media_type(), compute_sha1(), dms_to_decimal() (+15 more)

### Community 10 - "ingest"
Cohesion: 0.13
Nodes (20): annotate(), _build_ai_overrides(), _build_gcs_client(), doctor(), ingest(), _inspect_cached_models(), prefetch_models(), reconcile_deletions() (+12 more)

### Community 11 - "map.vue"
Cohesion: 0.06
Nodes (39): computeDynamicHeatOptions(), {
  activeItem,
  activeDetail,
  detailLoading,
  hasPrev,
  hasNext,
  openLightbox,
  closeLightbox,
  prevItem,
  nextItem,
  setMarkedForDeletion,
}, applyBasemap(), applyHeatLayerOptions(), authStore, buildEsriBasemapLayer(), { canEditAlbums, isAuthenticated }, clearInspectOverlays() (+31 more)

### Community 12 - "Button.vue"
Cohesion: 0.06
Nodes (36): emit, nameInput, onSubmit(), props, { t }, validationError, emit, { t } (+28 more)

### Community 13 - "deploy/command.py"
Cohesion: 0.07
Nodes (11): deploy_command(), build_service_payload(), build_ssr_env_vars(), CloudRunDeployer, DeployError, DeployResult, extract_existing_env_var(), resolve_session_secret() (+3 more)

### Community 14 - "settings.ts"
Cohesion: 0.12
Nodes (28): 21. `./ssr/test/app/use-map-settings.test.ts` (Create), clamp(), computeInspectRadiusKm(), DEFAULT_WORLD_HEATMAP_SETTINGS, parseClampedNumber(), ThemeMode, VALID_BASEMAPS, VALID_DATA_MODES (+20 more)

### Community 15 - "KeyValueStore"
Cohesion: 0.16
Nodes (7): KeyValueStore, 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 9. `cli/tests/ai/test_translator.py` (Modify), Technical Plan (Architecture), Goal Description, [MODIFY] [translator.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/ai/translator.py)

### Community 16 - "ReconcileDeletionsPipeline"
Cohesion: 0.12
Nodes (9): _deduplicate_preserving_order(), _parse_gs_uri(), PlannedDeletion, ReconcileDeletionsPipeline, ReconcileSummary, _seed_sample_dbs(), test_reconcile_deletes_blobs_prunes_dbs_and_handles_missing_blobs_idempotently(), test_reconcile_dry_run_previews_without_mutating_gcs() (+1 more)

### Community 17 - "test_bootstrap.py"
Cohesion: 0.07
Nodes (23): BootstrapOptions, _FakeResponse, _FakeRestRouter, _FakeSession, _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), _handler(), test_fast_path_prints_existing_config_without_network() (+15 more)

### Community 18 - "EasyNMTTranslator"
Cohesion: 0.12
Nodes (5): AINotConfiguredError, AIProvider, EasyNMTTranslator, test_translator_offline_flag_and_error_wrapping(), Overview

### Community 19 - "SearchFilterBar.vue"
Cohesion: 0.07
Nodes (30): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+22 more)

### Community 20 - "init/command.py"
Cohesion: 0.13
Nodes (13): _build_options(), init_command(), _parse_emails(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir(), BootstrapConfigError, load_and_validate_config() (+5 more)

### Community 21 - "Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`"
Cohesion: 0.12
Nodes (16): 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 3. REST API Provisioning Sequence & Interactive Console Fallback, Critical User Journeys (CUJs), CUJ 1: First-Time Dev Project Bootstrap from Scratch, CUJ 2: Idempotent Config Check When Already Provisioned, CUJ 3: Fail-Fast Build and Startup Enforcement vs. Offline Automated Testing, Detailed Implementation Plan (+8 more)

### Community 22 - "media-cache.service.ts"
Cohesion: 0.20
Nodes (16): applyCommonMediaHeaders(), CacheDirState, cacheStateByDir, evictIfNeeded(), EXTENSION_MIME_MAP, getCacheState(), hydrationSingleFlight, inferMediaContentType() (+8 more)

### Community 23 - "video.py"
Cohesion: 0.08
Nodes (21): MediaDecodeError, create_jpeg_thumbnail_from_pil(), _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _extract_first_frame_jpeg(), _extract_video_metadata(), _first_frame_from_container() (+13 more)

### Community 24 - "find_similar_annotated_record"
Cohesion: 0.23
Nodes (8): _decode_hash_bits(), find_similar_annotated_record(), hamming_distance_percentage(), _similarity_from_decoded(), 2. `cli/src/photosphere/dedup/hashing.py` (Modify), 2. Shared Perceptual Hash Similarity Helper (`cli/src/photosphere/dedup/hashing.py`), 8. `cli/tests/dedup/test_hashing.py` (Modify), [MODIFY] [hashing.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/dedup/hashing.py)

### Community 25 - "VideoProcessor"
Cohesion: 0.16
Nodes (7): VideoProcessor, test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions(), test_video_processor_raises_media_decode_error_on_corrupt_container(), test_video_processor_scales_first_frame_identically_to_images(), test_video_processor_supports_avi_and_mpg(), 10. `cli/tests/media/test_video.py` (Modify)

### Community 26 - "MediaDatabaseSnapshot"
Cohesion: 0.09
Nodes (24): 1. High-Level System Architecture & Data Flow, 4. Frontend Map Engine, Click-to-Inspect & Component Hierarchy, 5. Settings Persistence & Theme Synchronization (`useMapSettings.ts` & `MapSettingsCard.vue`), Alternative A: Standalone Vanilla JavaScript Modules (`map-heatmap.js` & `map-settings.js`), Alternative B: Embedded In-Memory SQLite Database (`better-sqlite3` / `sql.js`), Alternative C: Unbounded `raw` Coordinate Mode at All Zoom Levels, Alternative D: Single Geohash Prefix Filtering for Click-to-Inspect (`geohash.startsWith(clickedPrefix)`), Alternatives Considered (+16 more)

### Community 27 - "deleted-cache.ts"
Cohesion: 0.13
Nodes (27): ServeMediaInput, DeletedMutationResult, deletedSingleFlight, getDeletedHashes(), persistDeletedWriteThrough(), updateDeletedHashes(), validateDeletedPayload(), withDeletedWriteLock (+19 more)

### Community 28 - "auth.service.ts"
Cohesion: 0.12
Nodes (24): Open Questions, Phase 0 — Platform Foundations, Middleware Fixes & Auth Session, firebase-admin, pino, authenticateApiRequest(), assertAdminUser(), createMediaSessionCookieValue(), defaultVerifyToken() (+16 more)

### Community 29 - "[albumName].vue"
Cohesion: 0.05
Nodes (32): emit, { t }, emit, { t }, actionError, albumName, authStore, bannerError (+24 more)

### Community 30 - "protocol.py"
Cohesion: 0.14
Nodes (9): configure_hf_cache_env(), format_hf_load_hint(), load_optional_ai_provider(), resolve_device(), resolve_dtype(), test_configure_hf_cache_env_and_format_hint(), test_load_optional_ai_provider_cpu_logs_10min_warning(), test_load_optional_ai_provider_remote_and_missing_extras() (+1 more)

### Community 31 - "MediaAnnotation"
Cohesion: 0.18
Nodes (10): AIInferenceError, analyze_with_retry(), MediaAnnotation, test_analyze_with_retry_and_release(), analyze(), test_analyze_with_retry_prefers_analyze_image_when_supported(), analyze(), analyze_image() (+2 more)

### Community 32 - "verify_db"
Cohesion: 0.13
Nodes (8): _ai_runtime_options(), verify_db(), load_remote_kv_store(), test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_from_mapping_and_load_file(), 5. `cli/src/photosphere/main.py` (Modify), 5. Shared Dictionary Loading in `main.py` (`cli/src/photosphere/main.py`), [MODIFY] [main.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/main.py)

### Community 34 - "CheckpointEntry"
Cohesion: 0.22
Nodes (3): CheckpointEntry, 8. `cli/src/photosphere/storage/checkpoint.py` (Modify), Non-Goals

### Community 35 - "albums/index.vue"
Cohesion: 0.08
Nodes (23): albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName, editorError, editorMode (+15 more)

### Community 36 - "test_moondream2.py"
Cohesion: 0.12
Nodes (7): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure(), create_sample_rgba_png()

### Community 37 - "models.py"
Cohesion: 0.11
Nodes (10): AuthConfig, build_config_metadata(), ConfigMetadata, FirebaseConfig, GcpConfig, PhotosphereConfig, PipelineConfig, StorageConfig (+2 more)

### Community 38 - "map-heatmap.test.ts"
Cohesion: 0.13
Nodes (29): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), 7. `./ssr/server/api/map/heatmap.get.ts` (Create), GEOHASH_PRECISIONS, GeohashPrecision, HeatmapDataMode, HeatmapPointTuple, LANG_REGEX (+21 more)

### Community 39 - "Target Files to Create/Modify"
Cohesion: 0.18
Nodes (11): 11. `cli/README.md` (Modify), 12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify), 9. `cli/src/photosphere/storage/gcs_client.py` (Modify) (+3 more)

### Community 40 - "main.py"
Cohesion: 0.07
Nodes (16): AlbumRecord, DeletedDatabase, KeyValueDictionary, MediaDatabase, validate_against_contract(), commit_media_and_english_dbs(), create_ai_provider(), load_remote_media_db() (+8 more)

### Community 41 - "MediaLightbox.vue"
Cohesion: 0.10
Nodes (22): emit, { t, locale }, emit, formattedDate, onKeyDown(), props, showInfo, { t, locale } (+14 more)

### Community 42 - "ssr/package.json"
Cohesion: 0.07
Nodes (27): pino-pretty, prettier, @vitest/coverage-v8, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next (+19 more)

### Community 43 - "test_remote_provider_auth_and_transient_errors"
Cohesion: 0.17
Nodes (6): _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_sends_x_api_key_and_normalizes(), fake_urlopen()

### Community 44 - "ssr/app/composables/usePhotosphereApi.ts"
Cohesion: 0.09
Nodes (26): firebase, useGalleryFilters(), isAbortError(), useMediaFeed(), useMediaLightbox(), UseMediaLightboxOptions, appendGalleryFilterParams(), extractErrorMessage() (+18 more)

### Community 45 - "demo/package.json"
Cohesion: 0.08
Nodes (24): class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, @nuxt/kit, pinia (+16 more)

### Community 46 - "SkippedManager"
Cohesion: 0.19
Nodes (3): SkippedManager, SkippedEntry, SkippedManifest

### Community 47 - "conftest.py"
Cohesion: 0.07
Nodes (6): BucketClassError, cli_settings(), create_sample_mp4(), fake_translator(), test_skipped_manager_moves_collision_safely_and_logs_manifest(), test_gcs_storage_client_enforces_bucket_classes_and_aborts_on_missing_db()

### Community 48 - "Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)"
Cohesion: 0.17
Nodes (11): Critical User Journeys (CUJs), CUJ 1: Fast Local Offline Ingest on macOS Metal (Apple M2 Pro), CUJ 2: Cross-Platform Local & Remote Parity, CUJ 3: Re-Running or Inspecting Latency Breakdown, Detailed Implementation Plan, Goals, Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch), Open Questions (+3 more)

### Community 49 - "GoogleRestClient"
Cohesion: 0.11
Nodes (3): GoogleRestClient, _parse_error_details(), RestApiError

### Community 50 - "RemoteMoondreamProvider"
Cohesion: 0.14
Nodes (9): RemoteMoondreamProvider, 1. `cli/src/photosphere/config.py` (Modify), 2. `cli/src/photosphere/ai/protocol.py` (Modify), 3. `cli/src/photosphere/ai/moondream2.py` (Modify), 4. `cli/src/photosphere/ai/remote.py` (Modify), 5. `cli/src/photosphere/pipeline/common.py` (Modify), 6. `cli/src/photosphere/media/image.py` (Modify), 9. `cli/README.md` (Modify) (+1 more)

### Community 51 - "FakeBlob"
Cohesion: 0.14
Nodes (3): FakeBlob, FakeBucket, FakeClient

### Community 52 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 53 - "Target Files to Create/Modify"
Cohesion: 0.09
Nodes (21): 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 1. `./contracts/photosphere_config.schema.json` (Create), 20. `./ssr/nuxt.config.ts` (Modify), 22. `./cli/Dockerfile` (Modify), 23. `./ssr/Dockerfile` (Modify) (+13 more)

### Community 54 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+12 more)

### Community 55 - "cli"
Cohesion: 0.25
Nodes (7): cli(), test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_reconcile_deletions_cli_dry_run_and_live(), test_translate_and_verify_db_catch_storage_sync_error(), test_verify_db_uses_load_remote_kv_store_and_handles_conflict()

### Community 56 - "remote.py"
Cohesion: 0.10
Nodes (13): normalize_caption(), normalize_tags(), parse_tags_response(), release_ai_provider(), load_capped_rgb_image(), test_normalize_caption_collapses_whitespace_and_keeps_first_sentence(), test_normalize_tags_accepts_fewer_than_three_without_padding(), test_normalize_tags_cleans_deduplicates_and_caps_at_five() (+5 more)

### Community 57 - "albums.schema.json"
Cohesion: 0.12
Nodes (17): description, items, type, $id, items, additionalProperties, pattern, properties (+9 more)

### Community 58 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 59 - "media-filters.ts"
Cohesion: 0.25
Nodes (16): 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), DATE_ONLY_REGEX, defaultMediaUrlResolver(), extractFileName(), filterMediaHashes(), haversineDistanceKm(), MediaDetailDto (+8 more)

### Community 60 - "Detailed Implementation"
Cohesion: 0.13
Nodes (11): _build_storage_client(), resolve_credentials_source(), Alternatives Considered, Architecture Overview, Detailed Implementation, Goals, Host-Native CLI Packaging and Cross-Platform Distribution, Non-Goals (+3 more)

### Community 61 - "settings.vue"
Cohesion: 0.10
Nodes (16): emit, { t }, emit, { t, locale }, authStore, errorMsg, errorRequestId, { isAdmin, canEditAlbums, userEmail } (+8 more)

### Community 62 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, pinia (+8 more)

### Community 63 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 64 - "build_demo_dataset.py"
Cohesion: 0.18
Nodes (9): _dms_to_decimal(), encode_geohash(), extract_author_hint(), extract_exif_date_and_gps(), main(), save_resized_webp(), save_video_thumbnail_webp(), sha1_file() (+1 more)

### Community 65 - "Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite"
Cohesion: 0.18
Nodes (10): Automated Tests, [DELETE] Legacy flat test files, Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite, Manual Verification, [NEW] 1:1 Mirrored test modules (keeping `conftest.py`, `test_config.py`, `test_main.py`, `test_progress.py` at `cli/tests/` root), Phase 2: Algorithmic & Media Processing Optimizations (`src/photosphere/ai/`, `dedup/`, `media/`), Phase 3: Storage, Checkpoint Resilience & CLI Cleanup (`src/photosphere/storage/`, `main.py`), Phase 4: 1:1 Mirrored Test Suite (`cli/tests/`) (+2 more)

### Community 66 - "translator.py"
Cohesion: 0.07
Nodes (17): _normalize_whitespace(), _should_drop_parenthetical(), _strip_meta_parenthetical_notes(), _replace(), _strip_trailing_meta_note(), translate_text(), _configure_logging(), tqdm_logger_factory() (+9 more)

### Community 67 - "auth"
Cohesion: 0.14
Nodes (14): pattern, type, items, minItems, type, additionalProperties, properties, required (+6 more)

### Community 68 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 69 - "types.ts"
Cohesion: 0.15
Nodes (21): 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), 17. `./ssr/app/components/organisms/MapInspectDrawer.vue` (Create), 3. API Contracts, Extended `GET /api/files` (`ssr/server/api/files/index.get.ts` & `ssr/server/utils/file-filters.ts`), `GET /api/map/heatmap` (`ssr/server/api/map/heatmap.get.ts`), AlbumThumbnailUrlResolver, BasemapStyle, MediaFileType (+13 more)

### Community 70 - "MapSettingsCard.vue"
Cohesion: 0.15
Nodes (6): handleReset(), { map }, settingsStore, showToast(), { t }, toastMessage

### Community 71 - "albums-cache.ts"
Cohesion: 0.23
Nodes (14): AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), getAlbums(), normalizeHashes(), persistAlbumsWriteThrough() (+6 more)

### Community 72 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 73 - "demo/nuxt.config.ts"
Cohesion: 0.15
Nodes (9): ALIAS_OVERRIDES, 'app:resolve'(), demoRoot, isSsrServerPath(), MODULE_OVERRIDES, 'nitro:config'(), ssrRoot, ssrServerDir (+1 more)

### Community 74 - "database-contracts.test.ts"
Cohesion: 0.09
Nodes (26): 4. `ssr/server/utils/photosphere-config.ts` (Modify), 18. `./ssr/server/utils/photosphere-config.ts` (Create), 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 21. `./ssr/test/server/database-contracts.test.ts` (Modify), currentDir, ensureFirebaseAdminInitialized(), loadServiceAccount(), resolveProjectId() (+18 more)

### Community 75 - "Target Files to Create/Modify"
Cohesion: 0.11
Nodes (19): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 12. `./ssr/app/composables/useMapSettings.ts` (Create), 13. [`./ssr/app/composables/useGalleryFilters.ts`](../../ssr/app/composables/useGalleryFilters.ts) (Modify), 14. [`./ssr/app/composables/usePhotosphereApi.ts`](../../ssr/app/composables/usePhotosphereApi.ts) (Modify), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 16. [`./ssr/app/pages/settings.vue`](../../ssr/app/pages/settings.vue) (Modify), 18. `./ssr/app/pages/map.vue` (Create), 19. [`./ssr/app/components/organisms/AppShell.vue`](../../ssr/app/components/organisms/AppShell.vue) (Modify) (+11 more)

### Community 76 - "kv_dictionary.schema.json"
Cohesion: 0.18
Nodes (10): additionalProperties, minLength, type, description, $id, propertyNames, pattern, $schema (+2 more)

### Community 77 - "pipeline"
Cohesion: 0.18
Nodes (11): minLength, type, additionalProperties, properties, required, type, default_lang, pipeline (+3 more)

### Community 78 - "gcp"
Cohesion: 0.18
Nodes (11): additionalProperties, properties, required, type, minLength, type, minLength, type (+3 more)

### Community 79 - "Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture"
Cohesion: 0.18
Nodes (11): Additional Resources, Detailed Implementation Plan, Future Improvements, Goals, Non-Functional Requirements, Non-Goals, Open Questions, Overview (+3 more)

### Community 80 - "11. `./ssr/app/types/leaflet-heat.d.ts` (Create)"
Cohesion: 0.29
Nodes (5): 11. `./ssr/app/types/leaflet-heat.d.ts` (Create), HeatLatLngTuple, HeatLayer, HeatMapOptions, leaflet

### Community 81 - "media_database.schema.json"
Cohesion: 0.20
Nodes (9): additionalProperties, $ref, description, $id, propertyNames, pattern, $schema, title (+1 more)

### Community 82 - "properties"
Cohesion: 0.20
Nodes (10): minLength, type, minLength, type, properties, cli_version, hostname, updated_at (+2 more)

### Community 83 - "i18n/index.ts"
Cohesion: 0.06
Nodes (38): iconComponent, iconMap, props, emit, { t }, emit, { t }, emit (+30 more)

### Community 84 - "MediaTile.vue"
Cohesion: 0.29
Nodes (8): cancelLongPress(), emit, imgFailed, onMainClick(), onPointerDown(), onPointerMove(), props, { t }

### Community 85 - "devDependencies"
Cohesion: 0.20
Nodes (10): devDependencies, @nuxt/kit, @pinia/nuxt, pino-pretty, prettier, @types/leaflet, typescript, vitest (+2 more)

### Community 86 - "scripts"
Cohesion: 0.20
Nodes (10): scripts, build, dev, format, format:fix, generate, postinstall, preview (+2 more)

### Community 87 - "deleted.schema.json"
Cohesion: 0.22
Nodes (8): description, $id, items, pattern, type, $schema, title, type

### Community 88 - "properties"
Cohesion: 0.22
Nodes (9): type, pattern, type, properties, geohash, hash, source_bucket_uri, pattern (+1 more)

### Community 89 - "scripts"
Cohesion: 0.22
Nodes (9): scripts, build, dev, generate, postinstall, prepare:data, preview, test (+1 more)

### Community 90 - "Photosphere"
Cohesion: 0.07
Nodes (28): 1. Install the CLI, 2. Set Up Your Cloud Project, 3. Verify Your Setup, 4. Upload Your First Photos & Videos, 5. Open the Web App, Albums, Common Workflows, Configuration, Cache & Environment Variables (+20 more)

### Community 91 - "Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap"
Cohesion: 0.05
Nodes (39): Additional Resources, Alternative A: Client-Side `fetch()` + `URL.createObjectURL()` for Authenticated Media, Alternative B: Switching `media_bucket` from `ARCHIVE` to `STANDARD` GCS Storage Class, Alternative C: Client-Measured Justified-Row Masonry Grid, Alternative D: Porting v2's `hashList` / `excludeHashList` Query Params and Precision-5 Geohash Filter, Alternative E: Single Monolithic Design Document, Alternatives Considered, Critical User Journeys (CUJs) (+31 more)

### Community 92 - "Commands Reference"
Cohesion: 0.22
Nodes (9): Commands Reference, `photosphere annotate`, `photosphere doctor` & `photosphere version`, `photosphere ingest <INPUT_DIR>`, `photosphere init`, `photosphere translate`, `photosphere verify-db`, Supported Media Formats (+1 more)

### Community 93 - "test_deploy.py"
Cohesion: 0.20
Nodes (8): DeployOptions, FakeRestClient, _sample_config(), test_auth_domain_403_produces_warning_without_failing_deploy(), test_cli_deploy_dry_run_redacts_secret_and_skips_network(), test_cli_deploy_invokes_deployer_and_prints_url(), test_first_deploy_creates_service_sets_iam_and_adds_auth_domain(), test_redeploy_reuses_session_secret_and_is_idempotent()

### Community 94 - "photosphere_config.schema.json"
Cohesion: 0.25
Nodes (7): additionalProperties, description, $id, required, $schema, title, type

### Community 95 - "PerceptualHashIndex"
Cohesion: 0.15
Nodes (7): PerceptualHashIndex, test_find_similar_annotated_record_predecoded_and_malformed_candidates(), test_hamming_and_find_similar_share_similarity_behavior(), test_hamming_distance_percentage_hex_binary_and_edge_cases(), test_perceptual_hash_index_incremental_add(), 10. Unit & Pipeline Test Suite (Modify), 7. `cli/src/photosphere/dedup/hashing.py` & `cli/src/photosphere/dedup/__init__.py` (Modify)

### Community 96 - "GCSStorageClient"
Cohesion: 0.09
Nodes (7): GCSStorageClient, test_gcs_delete_blob_handles_existing_missing_and_api_error(), test_gcs_upload_errors_wrap_in_storage_sync_error(), test_resolve_credentials_source_precedence(), 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 17. `./cli/tests/test_ingest_pipeline.py` (Modify), Goals

### Community 97 - "CLI Refactor Follow-ups (Post-Review Hardening)"
Cohesion: 0.18
Nodes (10): CLI Refactor Follow-ups (Post-Review Hardening), Critical User Journeys (CUJs), CUJ 2: Corrupt Video Stream Handling, Detailed Implementation Plan, Goals, Non-Goals, Open Questions, Overview (+2 more)

### Community 98 - "moondream2_snapshot_dir"
Cohesion: 0.40
Nodes (3): moondream2_snapshot_dir(), moondream2_tokenizer_snapshot_dir(), test_version_and_doctor_cli()

### Community 99 - "Moondream2Provider"
Cohesion: 0.14
Nodes (7): Moondream2Provider, empty_device_cache(), Stage 0: Baseline Profiling & A/B Validation Gate (Pre-Implementation), Stage 1: Inference Fast-Path (`protocol.py`, `config.py`, `moondream2.py`, `remote.py`), Stage 2: Single-Pass Decode Cascade & Pipeline I/O Cleanup (`media/base.py`, `media/image.py`, `ai/protocol.py`, `ai/moondream2.py`, `pipeline/ingest.py`, `dedup/hashing.py`), Stage 3 (Conditional): Bounded 1-Worker CPU Prefetch Queue, Technical Plan (Architecture)

### Community 100 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, @nuxt/kit, @pinia/nuxt, @types/leaflet, typescript, vitest, vue-tsc

### Community 102 - "CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits"
Cohesion: 0.12
Nodes (15): Alternative A: Separate `photosphere organize` Command for Local Dry-Run, Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`, Alternative C: Keep `routing_mode` Optional/Deprecated in `contracts/photosphere_config.schema.json`, Alternative D: Auto-Rename Colliding Keys with a SHA-1 Suffix or Abort the Batch, Alternatives Considered, CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits, Critical User Journeys (CUJs), CUJ 1: Previewing a Chronological Upload with `--dry-run` (+7 more)

### Community 103 - "location-proxy.service.ts"
Cohesion: 0.17
Nodes (12): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), searchNominatimLocations(), withRateLimitMutex (+4 more)

### Community 104 - "CheckpointStore"
Cohesion: 0.17
Nodes (5): CheckpointStore, test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears(), [MODIFY] [checkpoint.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/storage/checkpoint.py)

### Community 105 - "MediaRecord"
Cohesion: 0.27
Nodes (3): MediaRecord, _build_record_from_checkpoint(), 8. `cli/src/photosphere/pipeline/ingest.py` (Modify)

### Community 106 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Concurrent `ThreadPoolExecutor` for `caption()` and `query()` on MPS (`photosphere-v2` Pattern), Alternative B: Single Combined JSON Prompt (Caption + Tags in One `query()` Call), Alternative C: OS-Specific Runtimes (MLX, CoreML, llama.cpp/GGUF, ONNX) or `torch.compile` on MPS, Alternative D: Reusing `280px` JPEG Thumbnails as AI Input (`photosphere-v2` Pattern), Alternative E: `PIL.Image.draft()` Fast JPEG Decode, Alternative F: BK-Tree or LSH Index for Perceptual Deduplication, Alternative G: Separate `ai_max_image_size` Defaults for Local (`378px`) vs. Remote (`1024px`), Alternatives Considered

### Community 108 - ".prettierrc.json"
Cohesion: 0.33
Nodes (5): printWidth, semi, singleQuote, tabWidth, trailingComma

### Community 109 - "MediaRecord"
Cohesion: 0.40
Nodes (5): $defs, MediaRecord, additionalProperties, required, type

### Community 110 - "items"
Cohesion: 0.40
Nodes (5): minimum, type, items, type, label_indexes

### Community 111 - "contracts"
Cohesion: 0.40
Nodes (4): contracts, Invariants, Package Boundary & Ownership, Verification

### Community 112 - "Photosphere Static Demo"
Cohesion: 0.40
Nodes (4): Commands, Key Characteristics, Photosphere Static Demo, Subpath Deployment (e.g. GitHub Pages)

### Community 113 - "Target Files to Create/Modify"
Cohesion: 0.20
Nodes (10): 10. `./ssr/` Package Config, Env & Container (Create), 11. `./ssr/server/` API, Auth, Dual-Bucket Proxy & Cache Modules (Create), 12. `./ssr/app/` & `./ssr/test/` Frontend Pages, Composables & Tests (Create), 1. `./Makefile` (Create), 2. `./.gitignore` & `./docker-compose.yml` (Create), 3. `./README.md` (Modify), 5. `./infra/firebase.json`, `./infra/storage.rules`, `./infra/cors.json` & `./infra/README.md` (Create), 6. `./scripts/migrate_v2_to_v3.py` & `./scripts/test_migrate_v2_to_v3.py` (Create — Disposable) (+2 more)

### Community 114 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Retaining Protobuf (`photosphere_database_cloud.pb`), Alternative B: Keeping TinyDB (`{"_default": {"1": ...}}`) or Permanent Migration Logic Inside `cli/`, Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling, Alternative D: Moving `thumbnails/` from Archive GCS to Standard GCS, Alternative E: Switching SSR to GCS IAM V4 Signed URLs Instead of Firebase Token Proxy, Alternative F: Keying `photosphere_database_cloud.json` on `average_hash` and Auto-Skipping Visual Collisions, Alternative G: Evolving `../photosphere-v2` In Place Instead of Greenfield `photosphere-v3`, Alternatives Considered

### Community 115 - "ssr/tsconfig.json"
Cohesion: 0.40
Nodes (4): compilerOptions, strict, extends, ./.nuxt/tsconfig.json

### Community 116 - "latitude"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, latitude

### Community 117 - "longitude"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, longitude

### Community 118 - "infra"
Cohesion: 0.50
Nodes (3): infra, Package Boundary & Ownership, Provisioning Workflow

### Community 119 - "4. CLI Package Design (`cli/`)"
Cohesion: 0.29
Nodes (7): 1. Monorepo Boundaries & Root `Makefile`, 2. End-to-End Architecture & Data Flow, 3. Shared Data Contracts (`contracts/`) & Dual-Bucket Layout, 4. CLI Package Design (`cli/`), 5. Nuxt SSR Application Design (`ssr/`), 6. Disposable Migration Script (`scripts/migrate_v2_to_v3.py`) & Cloud Infra (`infra/`), Technical Plan (Architecture)

### Community 120 - "Photosphere v3 SSR Webapp"
Cohesion: 0.50
Nodes (3): Architecture, Commands, Photosphere v3 SSR Webapp

### Community 121 - "average_hash"
Cohesion: 0.67
Nodes (3): minLength, type, average_hash

### Community 122 - "caption_index"
Cohesion: 0.67
Nodes (3): minimum, type, caption_index

### Community 123 - "created_at"
Cohesion: 0.67
Nodes (3): minLength, type, created_at

### Community 124 - "created_at_timestamp"
Cohesion: 0.67
Nodes (3): minimum, type, created_at_timestamp

### Community 125 - "file_type"
Cohesion: 0.67
Nodes (3): enum, type, file_type

### Community 126 - "thumbnail_bucket_uri"
Cohesion: 0.67
Nodes (3): thumbnail_bucket_uri, pattern, type

### Community 142 - "Alternatives Considered"
Cohesion: 0.33
Nodes (6): Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs, Alternative B: Terraform / OpenTofu Module Under `infra/`, Alternative C: Generating Separate `cli/.env` and `ssr/.env` Files Instead of `photosphere.config.json`, Alternative D: Using `fake-gcs-server` as the Runtime Dev Environment Instead of a Real GCP Dev Project, Alternative E: Disabling `verify_bucket_classes()` in Dev Mode Instead of Checking Configured Storage Classes, Alternatives Considered

### Community 143 - "Critical User Journeys (CUJs)"
Cohesion: 0.40
Nodes (5): Critical User Journeys (CUJs), CUJ 1: Unified Root Makefile Development & Verification, CUJ 2: Local Media Ingestion, Deduplication & Dual-Bucket Sync via CLI, CUJ 3: One-Time Disposable v2-to-v3 Database Migration, CUJ 4: Authenticated SSR Browsing, Search & Album Updates

## Knowledge Gaps
- **702 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+697 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1261 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `demo/app/composables/usePhotosphereApi.ts`, `make_gcs`, `AnnotatePipeline`, `MediaMetadata`, `IngestPipeline`, `main.py`, `ingest`, `SkippedManager`, `KeyValueStore`, `ReconcileDeletionsPipeline`, `find_similar_annotated_record`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `PerceptualHashIndex`?**
  _High betweenness centrality (0.232) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `demo/app/composables/usePhotosphereApi.ts` to `MediaRecord`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `ssr/app/composables/usePhotosphereApi.ts`, `types.ts`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Why does `useMediaFeed()` connect `ssr/app/composables/usePhotosphereApi.ts` to `demo/app/composables/usePhotosphereApi.ts`, `settings.ts`, `i18n/index.ts`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `[albumName].vue`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `PhotosphereSettings` (e.g. with `_build_gcs_client()` and `doctor()`) actually correct?**
  _`PhotosphereSettings` has 44 INFERRED edges - model-reasoned connections that need verification._
- **Are the 24 inferred relationships involving `KeyValueStore` (e.g. with `Package Boundary & Ownership` and `KeyValueDictionary`) actually correct?**
  _`KeyValueStore` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Are the 20 inferred relationships involving `MediaRecord` (e.g. with `find_similar_annotated_record()` and `PerceptualHashIndex`) actually correct?**
  _`MediaRecord` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `IngestPipeline` (e.g. with `ingest()` and `AIProvider`) actually correct?**
  _`IngestPipeline` has 29 INFERRED edges - model-reasoned connections that need verification._