# Graph Report - photosphere-v3  (2026-12-18)

## Corpus Check
- 279 files · ~2,557,943 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 17 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2881 nodes · 6803 edges · 149 communities (127 shown, 22 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 836 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cef637a7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- types.ts
- map-heatmap.test.ts
- request-parsers.ts
- MediaAnnotation
- Moondream2Provider
- Button.vue
- IngestPipeline
- 2. Package & Module Map
- demo-engine.ts
- OpusMTTranslator
- Target Files to Create/Modify
- map.vue
- settings.vue
- deployer.py
- settings.ts
- tqdm_logger_factory
- translate_text
- test_bootstrap.py
- constants.ts
- SearchFilterBar.vue
- ConfigFileError
- Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`
- media-cache.service.ts
- video.py
- MediaRecord
- base.py
- Target Files to Create/Modify
- albums-cache.ts
- auth.service.ts
- [albumName].vue
- CloudRunDeployer
- create_sample_jpeg
- cli
- gcs_client.py
- sync_target_language_dictionaries
- albums/index.vue
- test_moondream2.py
- ssr/app/composables/usePhotosphereApi.ts
- shared/map-aggregation.ts
- generate_icons.py
- database.py
- MediaLightbox.vue
- ssr/package.json
- RemoteMoondreamProvider
- make_gcs
- demo/package.json
- FileType
- photosphere/config.py
- CheckpointEntry
- GoogleRestClient
- Photosphere
- FakeBlob
- properties
- Target Files to Create/Modify
- dependencies
- test_main.py
- BootstrapProvisioner
- albums.schema.json
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- media-filters.ts
- ingest.py
- file-database-cache.ts
- dependencies
- components.json
- build_demo_dataset.py
- MediaTile.vue
- photosphere/ai/__init__.py
- auth
- properties
- test_init_backup_upload_and_remote_recovery_flow
- MapSettingsCard.vue
- KeyValueStore
- properties
- StorageSyncError
- photosphere-config.ts
- GalleryFilters
- kv_dictionary.schema.json
- pipeline
- gcp
- Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture
- 11. `./ssr/app/types/leaflet-heat.d.ts` (Create)
- media_database.schema.json
- properties
- i18n/index.ts
- AuthConfig
- devDependencies
- scripts
- deleted.schema.json
- properties
- scripts
- AnnotatePipeline
- Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap
- MediaDecodeError
- test_deploy.py
- photosphere_config.schema.json
- image.py
- compute_sha1
- VideoProcessor
- demo/nuxt.config.ts
- firebase-admin.service.ts
- devDependencies
- PhotosphereSettings
- CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits
- web-manifest.test.ts
- CheckpointStore
- Critical User Journeys (CUJs)
- Target Files to Create/Modify
- test_end_to_end_ingest_no_ai_then_annotate_then_verify_db
- .prettierrc.json
- MediaRecord
- items
- contracts
- Photosphere Static Demo
- 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary
- location-proxy.service.ts
- ssr/tsconfig.json
- latitude
- longitude
- infra
- Technical Plan (Architecture)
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
- h3.d.ts
- ssr/nuxt.config.ts
- _PhotosphereJsonSource
- test_annotate.py

## God Nodes (most connected - your core abstractions)
1. `PhotosphereSettings` - 74 edges
2. `StorageSyncError` - 57 edges
3. `KeyValueStore` - 54 edges
4. `IngestPipeline` - 52 edges
5. `MediaRecord` - 51 edges
6. `cli()` - 44 edges
7. `BootstrapProvisioner` - 43 edges
8. `h3` - 43 edges
9. `2. Package & Module Map` - 42 edges
10. `GCSStorageClient` - 40 edges

## Surprising Connections (you probably didn't know these)
- `Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Future Improvements` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Open Questions` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify)` --references--> `PhotosphereSettings`  [INFERRED]
  docs/designs/cli-routing-mode-and-periodic-commits.md → cli/src/photosphere/config.py
- `Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`` --references--> `PhotosphereSettings`  [INFERRED]
  docs/designs/cli-routing-mode-and-periodic-commits.md → cli/src/photosphere/config.py

## Import Cycles
- None detected.

## Communities (149 total, 22 thin omitted)

### Community 0 - "types.ts"
Cohesion: 0.12
Nodes (26): getDemoEngine(), PhotosphereApiError, usePhotosphereApi(), DemoEngine, Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), 3. API Contracts, Extended `GET /api/files` (`ssr/server/api/files/index.get.ts` & `ssr/server/utils/file-filters.ts`) (+18 more)

### Community 1 - "map-heatmap.test.ts"
Cohesion: 0.09
Nodes (28): 4. [`./ssr/server/utils/file-database-cache.ts`](../../ssr/server/utils/file-database-cache.ts) (Modify), Snapshot Index Extensions (`ssr/server/utils/file-database-cache.ts` & `ssr/server/utils/geohash.ts`), attachRequestLogger(), createRequestLogger(), invalidateAlbumsCache(), invalidateDeletedCache(), invalidateFileDatabaseCache(), validateMediaDatabasePayload() (+20 more)

### Community 2 - "request-parsers.ts"
Cohesion: 0.18
Nodes (19): h3, SearchSuggestionItem, getDeletedHashes(), getLanguageDictionaries(), getMediaDatabase(), getRuntimeDatabaseNames(), loadFilterDependencies(), parseDecodedAlbumNameParam() (+11 more)

### Community 3 - "MediaAnnotation"
Cohesion: 0.10
Nodes (11): MediaAnnotation, test_analyze_with_retry_prefers_analyze_image_when_supported(), analyze(), analyze_image(), test_ingest_caches_provider_uses_source_path_and_handles_retry_fallback(), analyze(), test_ingest_checkpoint_resume_preserves_strings_and_translates(), test_ingest_exact_commit_multiple_releases_ai_and_runs_translation() (+3 more)

### Community 4 - "Moondream2Provider"
Cohesion: 0.07
Nodes (15): Moondream2Provider, AIInferenceError, configure_hf_cache_env(), format_hf_load_hint(), load_optional_ai_provider(), create_ai_provider(), test_analyze_with_retry_and_release(), analyze() (+7 more)

### Community 5 - "Button.vue"
Cohesion: 0.09
Nodes (23): emit, { t }, emit, { t }, badgeVariants, classes, props, buttonVariants (+15 more)

### Community 6 - "IngestPipeline"
Cohesion: 0.13
Nodes (11): MediaMetadata, _build_record_from_checkpoint(), _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, 10. `cli/src/photosphere/pipeline/ingest.py` (Modify), 1. CLI-Only `--routing-mode` & Config Schema Removal (+3 more)

### Community 7 - "2. Package & Module Map"
Cohesion: 0.07
Nodes (19): 2. Package & Module Map, ai_runtime_options(), build_ai_overrides(), build_gcs_client(), CliContext, confirm_active_profile(), get_cli_context(), is_interactive_tty() (+11 more)

### Community 8 - "demo-engine.ts"
Cohesion: 0.05
Nodes (11): createDemoEngine(), DemoApiError, DemoEngineOptions, DemoMediaManifest, DemoMediaManifestEntry, DemoStorageLike, joinBaseUrl(), normalizeHashes() (+3 more)

### Community 9 - "OpusMTTranslator"
Cohesion: 0.09
Nodes (8): 4. Error-Handling Contract, 5. Key Invariants & Assumptions, 6. Best Practices & Development Rules, Photosphere v3 CLI — Architecture, AINotConfiguredError, OpusMTTranslator, CheckpointModeMismatchError, test_translator_offline_flag_error_wrapping_and_release()

### Community 10 - "Target Files to Create/Modify"
Cohesion: 0.17
Nodes (12): 10. `./ssr/` Package Config, Env & Container (Create), 11. `./ssr/server/` API, Auth, Dual-Bucket Proxy & Cache Modules (Create), 12. `./ssr/app/` & `./ssr/test/` Frontend Pages, Composables & Tests (Create), 1. `./Makefile` (Create), 2. `./.gitignore` & `./docker-compose.yml` (Create), 3. `./README.md` (Modify), 5. `./infra/firebase.json`, `./infra/storage.rules`, `./infra/cors.json` & `./infra/README.md` (Create), 6. `./scripts/migrate_v2_to_v3.py` & `./scripts/test_migrate_v2_to_v3.py` (Create — Disposable) (+4 more)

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

### Community 12 - "settings.vue"
Cohesion: 0.06
Nodes (27): emit, { t }, emit, { t, locale }, emit, { t }, emit, navItems (+19 more)

### Community 13 - "deployer.py"
Cohesion: 0.09
Nodes (11): deploy_command(), _render_deploy_result(), build_service_payload(), build_ssr_env_vars(), DeployError, DeployOptions, validate_cloud_run_region(), validate_service_name() (+3 more)

### Community 14 - "settings.ts"
Cohesion: 0.12
Nodes (28): 21. `./ssr/test/app/use-map-settings.test.ts` (Create), clamp(), computeInspectRadiusKm(), DEFAULT_WORLD_HEATMAP_SETTINGS, parseClampedNumber(), ThemeMode, VALID_BASEMAPS, VALID_DATA_MODES (+20 more)

### Community 15 - "tqdm_logger_factory"
Cohesion: 0.15
Nodes (6): _configure_logging(), tqdm_logger_factory(), _factory(), TqdmPrintLogger, test_tqdm_print_logger_writes_via_tqdm(), test_translator_progress_tracks_only_missing_entries()

### Community 16 - "translate_text"
Cohesion: 0.25
Nodes (7): _normalize_whitespace(), _should_drop_parenthetical(), _strip_meta_parenthetical_notes(), _replace(), _strip_trailing_meta_note(), translate_text(), test_translate_text_cleans_meta_notes()

### Community 17 - "test_bootstrap.py"
Cohesion: 0.09
Nodes (23): write_config_atomic(), _FakeResponse, _FakeRestRouter, _FakeSession, _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), _handler(), test_fast_path_prints_existing_config_without_network() (+15 more)

### Community 18 - "constants.ts"
Cohesion: 0.22
Nodes (13): 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), AlbumThumbnailUrlResolver, GEOHASH_PRECISIONS, GeohashPrecision, LANG_REGEX, MediaFileType, UINT_KEY_REGEX, isValidCoordinatePair() (+5 more)

### Community 19 - "SearchFilterBar.vue"
Cohesion: 0.06
Nodes (40): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+32 more)

### Community 20 - "ConfigFileError"
Cohesion: 0.11
Nodes (12): ConfigFileError, _build_options(), init_command(), _parse_emails(), prompt_console_step(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir() (+4 more)

### Community 21 - "Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`"
Cohesion: 0.15
Nodes (12): Critical User Journeys (CUJs), CUJ 1: First-Time Dev Project Bootstrap from Scratch, CUJ 2: Idempotent Config Check When Already Provisioned, CUJ 3: Fail-Fast Build and Startup Enforcement vs. Offline Automated Testing, Detailed Implementation Plan, Non-Functional Requirements, Non-Goals, Open Questions (+4 more)

### Community 22 - "media-cache.service.ts"
Cohesion: 0.18
Nodes (18): getEventLogger(), applyCommonMediaHeaders(), CacheDirState, cacheStateByDir, evictIfNeeded(), EXTENSION_MIME_MAP, getCacheState(), hydrationSingleFlight (+10 more)

### Community 23 - "video.py"
Cohesion: 0.12
Nodes (13): _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _first_frame_from_container(), _metadata_from_container(), _parse_iso6709_location(), _parse_timestamp(), _sample_video_frames() (+5 more)

### Community 24 - "MediaRecord"
Cohesion: 0.08
Nodes (16): _decode_hash_bits(), PerceptualHashIndex, MediaRecord, test_perceptual_hash_index_handles_malformed_and_unannotated(), test_perceptual_hash_index_incremental_add(), test_perceptual_hash_index_similarity_thresholds(), [MODIFY] [hashing.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/dedup/hashing.py), Phase 2: Algorithmic & Media Processing Optimizations (`src/photosphere/ai/`, `dedup/`, `media/`) (+8 more)

### Community 25 - "base.py"
Cohesion: 0.13
Nodes (7): classify_media_type(), dms_to_decimal(), encode_geohash(), _narrow_interval(), test_compute_sha1_and_classify_media_type(), test_media_metadata_properties_and_decode_error(), test_gps_dms_to_decimal_and_geohash()

### Community 26 - "Target Files to Create/Modify"
Cohesion: 0.06
Nodes (32): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 12. `./ssr/app/composables/useMapSettings.ts` (Create), 13. [`./ssr/app/composables/useGalleryFilters.ts`](../../ssr/app/composables/useGalleryFilters.ts) (Modify), 14. [`./ssr/app/composables/usePhotosphereApi.ts`](../../ssr/app/composables/usePhotosphereApi.ts) (Modify), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 16. [`./ssr/app/pages/settings.vue`](../../ssr/app/pages/settings.vue) (Modify), 17. `./ssr/app/components/organisms/MapInspectDrawer.vue` (Create), 18. `./ssr/app/pages/map.vue` (Create) (+24 more)

### Community 27 - "albums-cache.ts"
Cohesion: 0.09
Nodes (44): ServeMediaInput, AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), getAlbums(), normalizeHashes() (+36 more)

### Community 28 - "auth.service.ts"
Cohesion: 0.19
Nodes (16): firebase-admin, authenticateApiRequest(), assertAdminUser(), createMediaSessionCookieValue(), diskSecretCache, extractBearerToken(), extractCookieValue(), FALLBACK_SESSION_SECRET (+8 more)

### Community 29 - "[albumName].vue"
Cohesion: 0.06
Nodes (24): emit, nameInput, onSubmit(), props, { t }, validationError, actionError, albumName (+16 more)

### Community 30 - "CloudRunDeployer"
Cohesion: 0.11
Nodes (7): Allowed Dependency Rules, CloudRunDeployer, DeployResult, extract_existing_env_var(), extract_hostnames(), extract_service_urls(), resolve_session_secret()

### Community 31 - "create_sample_jpeg"
Cohesion: 0.15
Nodes (9): cli_settings(), create_sample_jpeg(), create_sample_mp4(), create_sample_rgba_png(), fake_translator(), test_image_processor_handles_animated_gif(), test_image_processor_raises_media_decode_error_on_corrupt_file(), test_image_processor_scales_thumbnails_transposes_exif_and_preserves_rgba() (+1 more)

### Community 32 - "cli"
Cohesion: 0.14
Nodes (9): cli(), 25. `./docker-compose.yml` (Modify), 6. `./scripts/init/__main__.py` (Create), Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs, Alternative B: Terraform / OpenTofu Module Under `infra/`, Alternative C: Generating Separate `cli/.env` and `ssr/.env` Files Instead of `photosphere.config.json`, Alternative D: Using `fake-gcs-server` as the Runtime Dev Environment Instead of a Real GCP Dev Project, Alternative E: Disabling `verify_bucket_classes()` in Dev Mode Instead of Checking Configured Storage Classes (+1 more)

### Community 33 - "gcs_client.py"
Cohesion: 0.11
Nodes (6): BucketClassError, _build_storage_client(), resolve_credentials_source(), __getattr__(), Alternative A: Raise `StorageSyncError` Directly Without a Subclass, Detailed Implementation

### Community 34 - "sync_target_language_dictionaries"
Cohesion: 0.10
Nodes (12): 1. Architectural Goals & Layering, commit_media_and_english_dbs(), load_remote_kv_store(), serialize_media_db(), sync_target_language_dictionaries(), _translate_store(), TranslateSummary, test_load_and_commit_media_and_kv_stores() (+4 more)

### Community 35 - "albums/index.vue"
Cohesion: 0.08
Nodes (23): albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName, editorError, editorMode (+15 more)

### Community 36 - "test_moondream2.py"
Cohesion: 0.12
Nodes (6): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure()

### Community 37 - "ssr/app/composables/usePhotosphereApi.ts"
Cohesion: 0.08
Nodes (24): useFirebaseAuth(), DEMO_TOKEN, DEMO_USER, firebase, authStore, { initialized, isAuthenticated }, route, useFirebaseAuth() (+16 more)

### Community 38 - "shared/map-aggregation.ts"
Cohesion: 0.25
Nodes (17): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), 7. `./ssr/server/api/map/heatmap.get.ts` (Create), HeatmapDataMode, HeatmapPointTuple, encodeGeohash(), resolveGeohashPrecision(), aggregateViewportHeatmap(), clamp() (+9 more)

### Community 39 - "generate_icons.py"
Cohesion: 0.18
Nodes (7): build_clean_navy_square(), crop_inner_artwork(), find_squircle_bbox(), main(), render_padded_opaque(), render_transparent_squircle(), sample_navy_color()

### Community 40 - "database.py"
Cohesion: 0.07
Nodes (21): 3.4 Translation, Verification & Soft-Delete Reconciliation, AlbumRecord, DeletedDatabase, KeyValueDictionary, MediaDatabase, parse_gs_uri(), load_remote_media_db(), verify_buckets() (+13 more)

### Community 41 - "MediaLightbox.vue"
Cohesion: 0.10
Nodes (23): emit, { t, locale }, emit, formattedDate, onKeyDown(), props, showInfo, { t, locale } (+15 more)

### Community 42 - "ssr/package.json"
Cohesion: 0.07
Nodes (27): pino-pretty, prettier, @vitest/coverage-v8, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next (+19 more)

### Community 43 - "RemoteMoondreamProvider"
Cohesion: 0.06
Nodes (10): RemoteMoondreamProvider, _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_analyze_image_preserves_caller_image_across_retries(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_raises_on_empty_caption_and_tags(), test_remote_provider_sends_x_api_key_and_normalizes() (+2 more)

### Community 44 - "make_gcs"
Cohesion: 0.29
Nodes (11): FakeAIProvider, make_gcs(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption(), test_ingest_dry_run_writes_no_kv_cache_or_thumbnails(), test_ingest_isolates_corrupt_media_without_aborting_batch(), test_ingest_pipeline_dedup_ai_translation_and_dual_bucket_routing() (+3 more)

### Community 45 - "demo/package.json"
Cohesion: 0.08
Nodes (24): class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, @nuxt/kit, pinia (+16 more)

### Community 46 - "FileType"
Cohesion: 0.12
Nodes (7): SkippedManager, ImageProcessor, FileType, SkippedEntry, SkippedManifest, 6. `cli/src/photosphere/media/image.py` (Modify), 8. `./cli/src/photosphere/` Core Modules (Create)

### Community 47 - "photosphere/config.py"
Cohesion: 0.06
Nodes (21): 3.1 Configuration, Profiles & Credentials, _default_fallback_config_candidates(), default_models_dir(), discover_profiles(), _extract_settings_from_json(), _inspect_profile_config(), normalize_profile_name(), profile_display_name() (+13 more)

### Community 48 - "CheckpointEntry"
Cohesion: 0.06
Nodes (31): 3.2 Ingestion Pipeline (`IngestPipeline`), 3.3 Backfill Annotation (`AnnotatePipeline`), 3. Core Logic & Execution Flows, CheckpointEntry, Additional Resources, Alternative A: Concurrent `ThreadPoolExecutor` for `caption()` and `query()` on MPS (`photosphere-v2` Pattern), Alternative B: Single Combined JSON Prompt (Caption + Tags in One `query()` Call), Alternative C: OS-Specific Runtimes (MLX, CoreML, llama.cpp/GGUF, ONNX) or `torch.compile` on MPS (+23 more)

### Community 50 - "Photosphere"
Cohesion: 0.05
Nodes (39): 1. Install the CLI, 2. Set Up Your Cloud Project, 3. Verify Your Setup, 4. Upload Your First Photos & Videos, 5. Open the Web App, Albums, Commands Reference, Common Workflows (+31 more)

### Community 51 - "FakeBlob"
Cohesion: 0.14
Nodes (3): FakeBlob, FakeBucket, FakeClient

### Community 52 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 53 - "Target Files to Create/Modify"
Cohesion: 0.08
Nodes (24): 10. `./scripts/init/cli.py` (Create), 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 15. `./cli/src/photosphere/main.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 17. `./cli/tests/test_ingest_pipeline.py` (Modify) (+16 more)

### Community 54 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+12 more)

### Community 55 - "test_main.py"
Cohesion: 0.15
Nodes (10): test_headless_services_and_doctor_corrupt_config_handling(), test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_profiles_cli_table_json_empty_and_tty_skip(), test_reconcile_deletions_cli_dry_run_and_live(), test_translate_and_verify_db_catch_storage_sync_error(), test_translate_json_and_blank_lang_validation() (+2 more)

### Community 57 - "albums.schema.json"
Cohesion: 0.12
Nodes (17): description, items, type, $id, items, additionalProperties, pattern, properties (+9 more)

### Community 58 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 59 - "media-filters.ts"
Cohesion: 0.24
Nodes (17): 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), DATE_ONLY_REGEX, SearchFieldMode, defaultMediaUrlResolver(), extractFileName(), filterMediaHashes(), haversineDistanceKm() (+9 more)

### Community 60 - "ingest.py"
Cohesion: 0.05
Nodes (25): normalize_caption(), normalize_tags(), parse_tags_response(), AIProvider, analyze_with_retry(), empty_device_cache(), release_ai_provider(), resolve_device() (+17 more)

### Community 61 - "file-database-cache.ts"
Cohesion: 0.14
Nodes (11): dbSingleFlight, dictSingleFlight, languageDictCache, loadSingleDictionaryWithFallback(), validateKeyValueDictionaryPayload(), SHA1_REGEX, VALID_FILE_TYPES, buildDerivedMediaIndexes() (+3 more)

### Community 62 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, pinia (+8 more)

### Community 63 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 64 - "build_demo_dataset.py"
Cohesion: 0.22
Nodes (8): _dms_to_decimal(), encode_geohash(), extract_author_hint(), extract_exif_date_and_gps(), main(), save_resized_webp(), save_video_thumbnail_webp(), sha1_file()

### Community 65 - "MediaTile.vue"
Cohesion: 0.29
Nodes (8): cancelLongPress(), emit, imgFailed, onMainClick(), onPointerDown(), onPointerMove(), props, { t }

### Community 66 - "photosphere/ai/__init__.py"
Cohesion: 0.12
Nodes (8): __getattr__(), moondream2_snapshot_dir(), moondream2_tokenizer_snapshot_dir(), CachedModelsStatus, inspect_cached_models(), prefetch_all_models(), PrefetchSummary, DoctorReport

### Community 67 - "auth"
Cohesion: 0.14
Nodes (14): pattern, type, items, minItems, type, additionalProperties, properties, required (+6 more)

### Community 68 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 69 - "test_init_backup_upload_and_remote_recovery_flow"
Cohesion: 0.12
Nodes (6): BootstrapOptions, test_init_backup_upload_and_remote_recovery_flow(), run(), test_root_cli_forwards_creds_to_init_rest_client(), run(), 9. `./scripts/init/provisioner.py` (Create)

### Community 70 - "MapSettingsCard.vue"
Cohesion: 0.10
Nodes (11): emit, { t }, handleReset(), { map }, settingsStore, showToast(), { t }, toastMessage (+3 more)

### Community 71 - "KeyValueStore"
Cohesion: 0.08
Nodes (21): KeyValueStore, test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_and_from_mapping(), 3. `cli/src/photosphere/ai/translator.py` (Modify), 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 5. Shared Dictionary Loading in `main.py` (`cli/src/photosphere/main.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 9. `cli/tests/ai/test_translator.py` (Modify) (+13 more)

### Community 72 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 73 - "StorageSyncError"
Cohesion: 0.07
Nodes (21): _similarity_from_decoded(), GCSStorageClient, StorageConflictError, StorageSyncError, test_gcs_delete_blob_handles_existing_missing_and_api_error(), test_gcs_upload_errors_wrap_in_storage_sync_error(), test_resolve_credentials_source_precedence(), 10. `cli/tests/media/test_video.py` (Modify) (+13 more)

### Community 74 - "photosphere-config.ts"
Cohesion: 0.23
Nodes (14): 4. `ssr/server/utils/photosphere-config.ts` (Modify), 18. `./ssr/server/utils/photosphere-config.ts` (Create), 21. `./ssr/test/server/database-contracts.test.ts` (Modify), applyConfigToProcessEnv(), assertNonEmptyString(), assertRecord(), assertStorageClass(), expandUserPath() (+6 more)

### Community 75 - "GalleryFilters"
Cohesion: 0.22
Nodes (10): 1. High-Level System Architecture & Data Flow, 2. In-Memory Spatial Indexing & Two-Tier Aggregation, 4. Frontend Map Engine, Click-to-Inspect & Component Hierarchy, 5. Settings Persistence & Theme Synchronization (`useMapSettings.ts` & `MapSettingsCard.vue`), Antimeridian & `worldCopyJump` Viewport Bounds Normalization, Click-to-Inspect Area & Non-Modal `MapInspectDrawer.vue`, SSR-Safe Leaflet & `Leaflet.heat` Initialization (`ssr/app/pages/map.vue`), Technical Plan (Architecture) (+2 more)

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
Cohesion: 0.11
Nodes (17): Additional Resources, Alternative A: Retaining Protobuf (`photosphere_database_cloud.pb`), Alternative B: Keeping TinyDB (`{"_default": {"1": ...}}`) or Permanent Migration Logic Inside `cli/`, Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling, Alternative D: Moving `thumbnails/` from Archive GCS to Standard GCS, Alternative E: Switching SSR to GCS IAM V4 Signed URLs Instead of Firebase Token Proxy, Alternative F: Keying `photosphere_database_cloud.json` on `average_hash` and Auto-Skipping Visual Collisions, Alternative G: Evolving `../photosphere-v2` In Place Instead of Greenfield `photosphere-v3` (+9 more)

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
Cohesion: 0.05
Nodes (45): iconComponent, iconMap, props, emit, { t }, emit, localError, newAlbumName (+37 more)

### Community 84 - "AuthConfig"
Cohesion: 0.20
Nodes (7): AuthConfig, FirebaseConfig, GcpConfig, PipelineConfig, StorageConfig, _sample_config(), 7. `./scripts/init/models.py` (Create)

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

### Community 90 - "AnnotatePipeline"
Cohesion: 0.21
Nodes (4): AnnotatePipeline, AnnotateSummary, _is_fully_annotated(), _needs_annotation()

### Community 91 - "Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap"
Cohesion: 0.05
Nodes (41): Additional Resources, Alternative A: Client-Side `fetch()` + `URL.createObjectURL()` for Authenticated Media, Alternative B: Switching `media_bucket` from `ARCHIVE` to `STANDARD` GCS Storage Class, Alternative C: Client-Measured Justified-Row Masonry Grid, Alternative D: Porting v2's `hashList` / `excludeHashList` Query Params and Precision-5 Geohash Filter, Alternative E: Single Monolithic Design Document, Alternatives Considered, Critical User Journeys (CUJs) (+33 more)

### Community 92 - "MediaDecodeError"
Cohesion: 0.13
Nodes (14): MediaDecodeError, Automated Tests, [DELETE] Legacy flat test files, Goal Description, Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite, Manual Verification, [MODIFY] [ingest.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/ingest.py) & [annotate.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/annotate.py), [NEW] 1:1 Mirrored test modules (keeping `conftest.py`, `test_config.py`, `test_main.py`, `test_progress.py` at `cli/tests/` root) (+6 more)

### Community 93 - "test_deploy.py"
Cohesion: 0.20
Nodes (9): FakeRestClient, _sample_config(), test_auth_domain_403_produces_warning_without_failing_deploy(), test_cli_deploy_dry_run_redacts_secret_and_skips_network(), test_cli_deploy_invokes_deployer_and_prints_url(), test_cli_deploy_json_and_storage_sync_error(), test_deploy_whitelists_all_cloud_run_urls_and_extra_domains(), test_first_deploy_creates_service_sets_iam_and_adds_auth_domain() (+1 more)

### Community 94 - "photosphere_config.schema.json"
Cohesion: 0.25
Nodes (7): additionalProperties, description, $id, required, $schema, title, type

### Community 95 - "image.py"
Cohesion: 0.19
Nodes (6): create_jpeg_thumbnail_from_pil(), _ensure_heif_registered(), _extract_exif_metadata(), _extract_gps_pair(), _parse_exif_datetime(), test_exif_datetime_and_gps_parsers()

### Community 96 - "compute_sha1"
Cohesion: 0.20
Nodes (7): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, compute_sha1(), test_skipped_manager_moves_collision_safely_and_logs_manifest()

### Community 97 - "VideoProcessor"
Cohesion: 0.21
Nodes (7): VideoProcessor, test_video_gps_bounds_and_skip_thumbnail(), test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions(), test_video_processor_raises_media_decode_error_on_corrupt_container(), test_video_processor_scales_first_frame_identically_to_images(), test_video_processor_supports_avi_and_mpg()

### Community 98 - "demo/nuxt.config.ts"
Cohesion: 0.15
Nodes (9): ALIAS_OVERRIDES, 'app:resolve'(), demoRoot, isSsrServerPath(), MODULE_OVERRIDES, 'nitro:config'(), ssrRoot, ssrServerDir (+1 more)

### Community 99 - "firebase-admin.service.ts"
Cohesion: 0.24
Nodes (7): defaultVerifyToken(), ensureFirebaseAdminInitialized(), hasFirebaseAdminCredentials(), loadServiceAccount(), resolveProjectId(), logger, isOfflineTestOrTypecheck()

### Community 100 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, @nuxt/kit, @pinia/nuxt, @types/leaflet, typescript, vitest, vue-tsc

### Community 101 - "PhotosphereSettings"
Cohesion: 0.17
Nodes (6): PhotosphereSettings, _seed_sample_dbs(), test_reconcile_aborts_on_missing_media_db_or_invalid_albums(), test_reconcile_deletes_blobs_prunes_dbs_and_handles_missing_blobs_idempotently(), test_reconcile_dry_run_previews_without_mutating_gcs(), test_reconcile_retries_once_on_412_conflict_preserving_additions()

### Community 102 - "CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits"
Cohesion: 0.12
Nodes (15): Alternative A: Separate `photosphere organize` Command for Local Dry-Run, Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`, Alternative C: Keep `routing_mode` Optional/Deprecated in `contracts/photosphere_config.schema.json`, Alternative D: Auto-Rename Colliding Keys with a SHA-1 Suffix or Abort the Batch, Alternatives Considered, CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits, Critical User Journeys (CUJs), CUJ 1: Previewing a Chronological Upload with `--dry-run` (+7 more)

### Community 103 - "web-manifest.test.ts"
Cohesion: 0.53
Nodes (4): buildSsrWebManifest(), isIosUserAgent(), demoManifestPath, ssrPublicDir

### Community 104 - "CheckpointStore"
Cohesion: 0.14
Nodes (4): CheckpointStore, test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears()

### Community 105 - "Critical User Journeys (CUJs)"
Cohesion: 0.40
Nodes (5): Critical User Journeys (CUJs), CUJ 1: Unified Root Makefile Development & Verification, CUJ 2: Local Media Ingestion, Deduplication & Dual-Bucket Sync via CLI, CUJ 3: One-Time Disposable v2-to-v3 Database Migration, CUJ 4: Authenticated SSR Browsing, Search & Album Updates

### Community 106 - "Target Files to Create/Modify"
Cohesion: 0.15
Nodes (13): 11. `cli/README.md` (Modify), 12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 5. `cli/src/photosphere/config.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify) (+5 more)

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

### Community 113 - "4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary"
Cohesion: 0.29
Nodes (7): 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 3. REST API Provisioning Sequence & Interactive Console Fallback, 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary, Technical Plan (Architecture), useRuntimeConfig()

### Community 114 - "location-proxy.service.ts"
Cohesion: 0.24
Nodes (8): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), searchNominatimLocations(), withRateLimitMutex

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

### Community 119 - "Technical Plan (Architecture)"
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

### Community 142 - "h3.d.ts"
Cohesion: 0.47
Nodes (4): pino, AuthUser, h3, H3EventContext

### Community 143 - "ssr/nuxt.config.ts"
Cohesion: 0.25
Nodes (4): appBaseURL, currentDir, isBuildWithoutConfig(), PhotosphereConfig

### Community 144 - "_PhotosphereJsonSource"
Cohesion: 0.12
Nodes (9): _PhotosphereJsonSource, Alternatives Considered, Architecture Overview, Goals, Host-Native CLI Packaging and Cross-Platform Distribution, Non-Goals, Overview, Technical Plan (+1 more)

## Knowledge Gaps
- **717 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+712 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1357 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `types.ts`, `sync_target_language_dictionaries`, `IngestPipeline`, `2. Package & Module Map`, `database.py`, `OpusMTTranslator`, `FileType`, `test_annotate.py`, `AnnotatePipeline`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `ingest.py`?**
  _High betweenness centrality (0.252) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `types.ts` to `MediaRecord`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `ssr/app/composables/usePhotosphereApi.ts`?**
  _High betweenness centrality (0.190) - this node is a cross-community bridge._
- **Why does `useMediaFeed()` connect `ssr/app/composables/usePhotosphereApi.ts` to `types.ts`, `settings.ts`, `i18n/index.ts`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `[albumName].vue`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **Are the 52 inferred relationships involving `PhotosphereSettings` (e.g. with `2. Package & Module Map` and `build_gcs_client()`) actually correct?**
  _`PhotosphereSettings` has 52 INFERRED edges - model-reasoned connections that need verification._
- **Are the 31 inferred relationships involving `StorageSyncError` (e.g. with `3.4 Translation, Verification & Soft-Delete Reconciliation` and `4. Error-Handling Contract`) actually correct?**
  _`StorageSyncError` has 31 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `KeyValueStore` (e.g. with `2. Package & Module Map` and `Allowed Dependency Rules`) actually correct?**
  _`KeyValueStore` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 35 inferred relationships involving `IngestPipeline` (e.g. with `1. Architectural Goals & Layering` and `3.2 Ingestion Pipeline (`IngestPipeline`)`) actually correct?**
  _`IngestPipeline` has 35 INFERRED edges - model-reasoned connections that need verification._