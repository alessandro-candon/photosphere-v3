# Graph Report - photosphere-v3  (2026-12-08)

## Corpus Check
- 275 files · ~2,536,273 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2842 nodes · 6652 edges · 149 communities (127 shown, 22 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 742 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e483178a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- demo/app/composables/usePhotosphereApi.ts
- map-heatmap.test.ts
- request-parsers.ts
- PhotosphereSettings
- AIProvider
- test_gcs_upload_errors_wrap_in_storage_sync_error
- IngestPipeline
- main.py
- demo-engine.ts
- OpusMTTranslator
- cli
- map.vue
- Button.vue
- deployer.py
- settings.ts
- tqdm_logger_factory
- ingest.py
- test_bootstrap.py
- types.ts
- SearchFilterBar.vue
- init/command.py
- Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`
- media-cache.service.ts
- video.py
- MediaRecord
- FileType
- Target Files to Create/Modify
- albums-cache.ts
- auth.service.ts
- [albumName].vue
- configure_hf_cache_env
- compute_sha1
- Alternatives Considered
- BootstrapProvisioner
- CheckpointEntry
- albums/index.vue
- test_moondream2.py
- ref_vue
- shared/map-aggregation.ts
- shared/geohash.ts
- GCSStorageClient
- MediaLightbox.vue
- ssr/package.json
- test_remote.py
- ssr/app/composables/usePhotosphereApi.ts
- demo/package.json
- json
- photosphere/config.py
- Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)
- GoogleRestClient
- .require_runtime_config
- FakeBlob
- properties
- Target Files to Create/Modify
- dependencies
- test_main.py
- models/config.py
- albums.schema.json
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- media-filters.ts
- image.py
- MediaAnnotation
- dependencies
- components.json
- build_demo_dataset.py
- pipeline.py
- photosphere/ai/__init__.py
- auth
- properties
- file-database-cache.ts
- settings.vue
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
- conftest.py
- devDependencies
- scripts
- deleted.schema.json
- properties
- scripts
- Photosphere
- Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap
- MediaDecodeError
- test_deploy.py
- photosphere_config.schema.json
- ImageProcessor
- CLI Refactor Follow-ups (Post-Review Hardening)
- VideoProcessor
- resolve_credentials_source
- Target Files to Create/Modify
- devDependencies
- make_gcs
- CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits
- location-proxy.service.ts
- CheckpointStore
- Target Files to Create/Modify
- run_doctor
- CheckpointModeMismatchError
- .prettierrc.json
- MediaRecord
- items
- contracts
- Photosphere Static Demo
- 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary
- Alternatives Considered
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
- test_headless_services_and_doctor_corrupt_config_handling
- _PhotosphereJsonSource
- Alternatives Considered

## God Nodes (most connected - your core abstractions)
1. `PhotosphereSettings` - 73 edges
2. `StorageSyncError` - 55 edges
3. `KeyValueStore` - 52 edges
4. `MediaRecord` - 49 edges
5. `IngestPipeline` - 49 edges
6. `cli()` - 44 edges
7. `h3` - 42 edges
8. `BootstrapProvisioner` - 41 edges
9. `make_gcs()` - 40 edges
10. `GCSStorageClient` - 39 edges

## Surprising Connections (you probably didn't know these)
- `Overview` --references--> `AIProvider`  [INFERRED]
  docs/designs/ai-tagging-and-captioning.md → cli/src/photosphere/ai/protocol.py
- `Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Future Improvements` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Open Questions` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify)` --references--> `PhotosphereSettings`  [INFERRED]
  docs/designs/cli-routing-mode-and-periodic-commits.md → cli/src/photosphere/config.py

## Import Cycles
- None detected.

## Communities (149 total, 22 thin omitted)

### Community 0 - "demo/app/composables/usePhotosphereApi.ts"
Cohesion: 0.21
Nodes (8): getDemoEngine(), PhotosphereApiError, usePhotosphereApi(), DemoEngine, Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), PhotosphereApi, MediaDetail, UserCapabilities

### Community 1 - "map-heatmap.test.ts"
Cohesion: 0.09
Nodes (28): 4. [`./ssr/server/utils/file-database-cache.ts`](../../ssr/server/utils/file-database-cache.ts) (Modify), Snapshot Index Extensions (`ssr/server/utils/file-database-cache.ts` & `ssr/server/utils/geohash.ts`), attachRequestLogger(), createRequestLogger(), invalidateAlbumsCache(), invalidateDeletedCache(), invalidateFileDatabaseCache(), validateMediaDatabasePayload() (+20 more)

### Community 2 - "request-parsers.ts"
Cohesion: 0.18
Nodes (19): h3, SearchSuggestionItem, getDeletedHashes(), getLanguageDictionaries(), getMediaDatabase(), getRuntimeDatabaseNames(), loadFilterDependencies(), parseDecodedAlbumNameParam() (+11 more)

### Community 3 - "PhotosphereSettings"
Cohesion: 0.13
Nodes (19): PhotosphereSettings, create_sample_jpeg(), FakeAIProvider, test_annotate_include_partial_does_not_self_match(), test_annotate_pipeline_backfills_only_unannotated_records(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption() (+11 more)

### Community 4 - "AIProvider"
Cohesion: 0.11
Nodes (9): AIProvider, load_optional_ai_provider(), AnnotatePipeline, AnnotateSummary, _is_fully_annotated(), _needs_annotation(), create_ai_provider(), test_create_ai_provider_passes_settings_to_loader() (+1 more)

### Community 5 - "test_gcs_upload_errors_wrap_in_storage_sync_error"
Cohesion: 0.14
Nodes (3): test_gcs_delete_blob_handles_existing_missing_and_api_error(), test_gcs_upload_errors_wrap_in_storage_sync_error(), test_resolve_credentials_source_precedence()

### Community 6 - "IngestPipeline"
Cohesion: 0.12
Nodes (11): MediaMetadata, _build_record_from_checkpoint(), _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, 10. `cli/src/photosphere/pipeline/ingest.py` (Modify), 1. CLI-Only `--routing-mode` & Config Schema Removal (+3 more)

### Community 7 - "main.py"
Cohesion: 0.10
Nodes (8): CliContext, confirm_active_profile(), is_interactive_tty(), doctor_command(), prefetch_models_command(), profiles_command(), _render_doctor_table(), version_command()

### Community 8 - "demo-engine.ts"
Cohesion: 0.05
Nodes (11): createDemoEngine(), DemoApiError, DemoEngineOptions, DemoMediaManifest, DemoMediaManifestEntry, DemoStorageLike, joinBaseUrl(), normalizeHashes() (+3 more)

### Community 9 - "OpusMTTranslator"
Cohesion: 0.11
Nodes (7): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, OpusMTTranslator, test_translator_offline_flag_error_wrapping_and_release()

### Community 10 - "cli"
Cohesion: 0.12
Nodes (13): cli(), 25. `./docker-compose.yml` (Modify), 6. `./scripts/init/__main__.py` (Create), 10. `./ssr/` Package Config, Env & Container (Create), 11. `./ssr/server/` API, Auth, Dual-Bucket Proxy & Cache Modules (Create), 12. `./ssr/app/` & `./ssr/test/` Frontend Pages, Composables & Tests (Create), 1. `./Makefile` (Create), 2. `./.gitignore` & `./docker-compose.yml` (Create) (+5 more)

### Community 11 - "map.vue"
Cohesion: 0.06
Nodes (41): 21. `./ssr/test/app/use-map-settings.test.ts` (Create), computeDynamicHeatOptions(), computeInspectRadiusKm(), {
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
}, applyBasemap(), applyHeatLayerOptions(), authStore, buildEsriBasemapLayer() (+33 more)

### Community 12 - "Button.vue"
Cohesion: 0.05
Nodes (42): emit, { t }, emit, { t }, emit, nameInput, onSubmit(), props (+34 more)

### Community 13 - "deployer.py"
Cohesion: 0.06
Nodes (16): deploy_command(), _render_deploy_result(), build_service_payload(), build_ssr_env_vars(), CloudRunDeployer, DeployError, DeployOptions, DeployResult (+8 more)

### Community 14 - "settings.ts"
Cohesion: 0.13
Nodes (26): clamp(), DEFAULT_WORLD_HEATMAP_SETTINGS, parseClampedNumber(), ThemeMode, VALID_BASEMAPS, VALID_DATA_MODES, validateAndMergeMapSettings(), normalizeSupportedLocale() (+18 more)

### Community 15 - "tqdm_logger_factory"
Cohesion: 0.15
Nodes (6): _configure_logging(), tqdm_logger_factory(), _factory(), TqdmPrintLogger, test_tqdm_print_logger_writes_via_tqdm(), test_translator_progress_tracks_only_missing_entries()

### Community 16 - "ingest.py"
Cohesion: 0.07
Nodes (13): release_ai_provider(), _normalize_whitespace(), _should_drop_parenthetical(), _strip_meta_parenthetical_notes(), _replace(), _strip_trailing_meta_note(), translate_text(), tqdm_progress() (+5 more)

### Community 17 - "test_bootstrap.py"
Cohesion: 0.07
Nodes (28): load_and_validate_config(), write_config_atomic(), _FakeResponse, _FakeRestRouter, _FakeSession, _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), _handler() (+20 more)

### Community 18 - "types.ts"
Cohesion: 0.17
Nodes (20): 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), AlbumThumbnailUrlResolver, DATE_ONLY_REGEX, GeohashPrecision, LANG_REGEX, MediaFileType, MediaSortOrder, MONTH_DAY_REGEX (+12 more)

### Community 19 - "SearchFilterBar.vue"
Cohesion: 0.07
Nodes (30): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+22 more)

### Community 20 - "init/command.py"
Cohesion: 0.11
Nodes (11): _build_options(), init_command(), _parse_emails(), prompt_console_step(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir(), __getattr__() (+3 more)

### Community 21 - "Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`"
Cohesion: 0.14
Nodes (13): Critical User Journeys (CUJs), CUJ 1: First-Time Dev Project Bootstrap from Scratch, CUJ 2: Idempotent Config Check When Already Provisioned, CUJ 3: Fail-Fast Build and Startup Enforcement vs. Offline Automated Testing, Detailed Implementation Plan, Goals, Non-Functional Requirements, Non-Goals (+5 more)

### Community 22 - "media-cache.service.ts"
Cohesion: 0.18
Nodes (18): getEventLogger(), applyCommonMediaHeaders(), CacheDirState, cacheStateByDir, evictIfNeeded(), EXTENSION_MIME_MAP, getCacheState(), hydrationSingleFlight (+10 more)

### Community 23 - "video.py"
Cohesion: 0.12
Nodes (12): _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _first_frame_from_container(), _metadata_from_container(), _parse_iso6709_location(), _parse_timestamp(), _sample_video_frames() (+4 more)

### Community 24 - "MediaRecord"
Cohesion: 0.09
Nodes (15): _decode_hash_bits(), PerceptualHashIndex, MediaRecord, test_perceptual_hash_index_handles_malformed_and_unannotated(), test_perceptual_hash_index_incremental_add(), test_perceptual_hash_index_similarity_thresholds(), [MODIFY] [hashing.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/dedup/hashing.py), 10. Unit & Pipeline Test Suite (Modify) (+7 more)

### Community 25 - "FileType"
Cohesion: 0.12
Nodes (8): classify_media_type(), dms_to_decimal(), encode_geohash(), _narrow_interval(), FileType, test_compute_sha1_and_classify_media_type(), test_media_metadata_properties_and_decode_error(), test_gps_dms_to_decimal_and_geohash()

### Community 26 - "Target Files to Create/Modify"
Cohesion: 0.06
Nodes (32): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 12. `./ssr/app/composables/useMapSettings.ts` (Create), 13. [`./ssr/app/composables/useGalleryFilters.ts`](../../ssr/app/composables/useGalleryFilters.ts) (Modify), 14. [`./ssr/app/composables/usePhotosphereApi.ts`](../../ssr/app/composables/usePhotosphereApi.ts) (Modify), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 16. [`./ssr/app/pages/settings.vue`](../../ssr/app/pages/settings.vue) (Modify), 17. `./ssr/app/components/organisms/MapInspectDrawer.vue` (Create), 18. `./ssr/app/pages/map.vue` (Create) (+24 more)

### Community 27 - "albums-cache.ts"
Cohesion: 0.09
Nodes (44): ServeMediaInput, AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), getAlbums(), normalizeHashes() (+36 more)

### Community 28 - "auth.service.ts"
Cohesion: 0.18
Nodes (18): Open Questions, Phase 0 — Platform Foundations, Middleware Fixes & Auth Session, firebase-admin, authenticateApiRequest(), assertAdminUser(), createMediaSessionCookieValue(), diskSecretCache, extractBearerToken() (+10 more)

### Community 29 - "[albumName].vue"
Cohesion: 0.05
Nodes (33): iconComponent, iconMap, props, emit, { t }, actionError, albumName, authStore (+25 more)

### Community 30 - "configure_hf_cache_env"
Cohesion: 0.18
Nodes (6): configure_hf_cache_env(), format_hf_load_hint(), test_configure_hf_cache_env_and_format_hint(), test_configure_hf_cache_env_clears_offline_flags_when_disabled(), test_load_optional_ai_provider_cpu_logs_10min_warning(), test_load_optional_ai_provider_remote_and_missing_extras()

### Community 31 - "compute_sha1"
Cohesion: 0.20
Nodes (3): compute_sha1(), test_skipped_manager_moves_collision_safely_and_logs_manifest(), test_ingest_checkpoint_resume_preserves_strings_and_translates()

### Community 32 - "Alternatives Considered"
Cohesion: 0.33
Nodes (6): Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs, Alternative B: Terraform / OpenTofu Module Under `infra/`, Alternative C: Generating Separate `cli/.env` and `ssr/.env` Files Instead of `photosphere.config.json`, Alternative D: Using `fake-gcs-server` as the Runtime Dev Environment Instead of a Real GCP Dev Project, Alternative E: Disabling `verify_bucket_classes()` in Dev Mode Instead of Checking Configured Storage Classes, Alternatives Considered

### Community 34 - "CheckpointEntry"
Cohesion: 0.29
Nodes (5): CheckpointEntry, test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears(), 8. `cli/src/photosphere/storage/checkpoint.py` (Modify)

### Community 35 - "albums/index.vue"
Cohesion: 0.07
Nodes (26): emit, { t }, albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName (+18 more)

### Community 36 - "test_moondream2.py"
Cohesion: 0.12
Nodes (7): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure(), create_sample_rgba_png()

### Community 37 - "ref_vue"
Cohesion: 0.07
Nodes (28): useFirebaseAuth(), DEMO_TOKEN, DEMO_USER, firebase, authStore, { initialized, isAuthenticated }, route, useFirebaseAuth() (+20 more)

### Community 38 - "shared/map-aggregation.ts"
Cohesion: 0.21
Nodes (19): 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), 7. `./ssr/server/api/map/heatmap.get.ts` (Create), BasemapStyle, HeatmapDataMode, HeatmapPointTuple, aggregateViewportHeatmap(), clamp(), computeLogWeight() (+11 more)

### Community 39 - "shared/geohash.ts"
Cohesion: 0.52
Nodes (5): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), GEOHASH_PRECISIONS, encodeGeohash(), isValidCoordinatePair(), resolveGeohashPrecision()

### Community 40 - "GCSStorageClient"
Cohesion: 0.05
Nodes (30): AlbumRecord, DeletedDatabase, KeyValueDictionary, MediaDatabase, parse_gs_uri(), commit_media_and_english_dbs(), load_remote_kv_store(), load_remote_media_db() (+22 more)

### Community 41 - "MediaLightbox.vue"
Cohesion: 0.07
Nodes (33): cancelLongPress(), emit, imgFailed, onMainClick(), onPointerDown(), onPointerMove(), props, { t } (+25 more)

### Community 42 - "ssr/package.json"
Cohesion: 0.07
Nodes (27): pino-pretty, prettier, @vitest/coverage-v8, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next (+19 more)

### Community 43 - "test_remote.py"
Cohesion: 0.09
Nodes (8): _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_analyze_image_preserves_caller_image_across_retries(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_raises_on_empty_caption_and_tags(), test_remote_provider_sends_x_api_key_and_normalizes(), fake_urlopen()

### Community 44 - "ssr/app/composables/usePhotosphereApi.ts"
Cohesion: 0.11
Nodes (21): useAlbumPicker(), useGalleryFilters(), isAbortError(), useMediaFeed(), useMediaLightbox(), appendGalleryFilterParams(), extractErrorMessage(), PhotosphereApiError (+13 more)

### Community 45 - "demo/package.json"
Cohesion: 0.08
Nodes (24): class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, @nuxt/kit, pinia (+16 more)

### Community 46 - "json"
Cohesion: 0.15
Nodes (3): SkippedManager, SkippedEntry, SkippedManifest

### Community 47 - "photosphere/config.py"
Cohesion: 0.10
Nodes (11): _default_fallback_config_candidates(), default_models_dir(), discover_profiles(), _extract_settings_from_json(), _inspect_profile_config(), profile_display_name(), profile_root_dir(), ProfileInfo (+3 more)

### Community 48 - "Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)"
Cohesion: 0.07
Nodes (26): Additional Resources, Alternative A: Concurrent `ThreadPoolExecutor` for `caption()` and `query()` on MPS (`photosphere-v2` Pattern), Alternative B: Single Combined JSON Prompt (Caption + Tags in One `query()` Call), Alternative C: OS-Specific Runtimes (MLX, CoreML, llama.cpp/GGUF, ONNX) or `torch.compile` on MPS, Alternative D: Reusing `280px` JPEG Thumbnails as AI Input (`photosphere-v2` Pattern), Alternative E: `PIL.Image.draft()` Fast JPEG Decode, Alternative F: BK-Tree or LSH Index for Perceptual Deduplication, Alternative G: Separate `ai_max_image_size` Defaults for Local (`378px`) vs. Remote (`1024px`) (+18 more)

### Community 49 - "GoogleRestClient"
Cohesion: 0.13
Nodes (3): GoogleRestClient, _parse_error_details(), RestApiError

### Community 50 - ".require_runtime_config"
Cohesion: 0.17
Nodes (8): normalize_profile_name(), resolve_init_target_config_path(), resolve_photosphere_config_path(), test_default_cache_dir_uses_home_photosphere_cache(), test_discover_profiles_handles_empty_fallbacks_and_corrupt_configs(), test_legacy_home_config_ignored_and_init_targets_profile_dir(), test_profile_isolation_shared_models_and_emulator_safety(), test_require_runtime_config_missing_and_invalid()

### Community 51 - "FakeBlob"
Cohesion: 0.14
Nodes (3): FakeBlob, FakeBucket, FakeClient

### Community 52 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 53 - "Target Files to Create/Modify"
Cohesion: 0.09
Nodes (21): 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 15. `./cli/src/photosphere/main.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 17. `./cli/tests/test_ingest_pipeline.py` (Modify), 1. `./contracts/photosphere_config.schema.json` (Create) (+13 more)

### Community 54 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+12 more)

### Community 55 - "test_main.py"
Cohesion: 0.20
Nodes (9): test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_profiles_cli_table_json_empty_and_tty_skip(), test_reconcile_deletions_cli_dry_run_and_live(), test_translate_and_verify_db_catch_storage_sync_error(), test_translate_json_and_blank_lang_validation(), test_verify_db_uses_load_remote_kv_store_and_handles_conflict() (+1 more)

### Community 56 - "models/config.py"
Cohesion: 0.13
Nodes (10): AuthConfig, build_config_metadata(), ConfigMetadata, FirebaseConfig, GcpConfig, PhotosphereConfig, PipelineConfig, StorageConfig (+2 more)

### Community 57 - "albums.schema.json"
Cohesion: 0.12
Nodes (17): description, items, type, $id, items, additionalProperties, pattern, properties (+9 more)

### Community 58 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 59 - "media-filters.ts"
Cohesion: 0.26
Nodes (16): 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), SearchFieldMode, defaultMediaUrlResolver(), extractFileName(), filterMediaHashes(), haversineDistanceKm(), MediaDetailDto (+8 more)

### Community 60 - "image.py"
Cohesion: 0.09
Nodes (15): normalize_caption(), normalize_tags(), parse_tags_response(), empty_device_cache(), _ensure_heif_registered(), load_capped_rgb_image(), test_normalize_caption_collapses_whitespace_and_keeps_first_sentence(), test_normalize_tags_accepts_fewer_than_three_without_padding() (+7 more)

### Community 61 - "MediaAnnotation"
Cohesion: 0.08
Nodes (15): Moondream2Provider, AIInferenceError, AINotConfiguredError, analyze_with_retry(), MediaAnnotation, RemoteMoondreamProvider, test_analyze_with_retry_and_release(), analyze() (+7 more)

### Community 62 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, pinia (+8 more)

### Community 63 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 64 - "build_demo_dataset.py"
Cohesion: 0.18
Nodes (9): _dms_to_decimal(), encode_geohash(), extract_author_hint(), extract_exif_date_and_gps(), main(), save_resized_webp(), save_video_thumbnail_webp(), sha1_file() (+1 more)

### Community 65 - "pipeline.py"
Cohesion: 0.15
Nodes (10): ai_runtime_options(), build_ai_overrides(), build_gcs_client(), get_cli_context(), require_settings(), annotate_command(), ingest_command(), reconcile_deletions_command() (+2 more)

### Community 66 - "photosphere/ai/__init__.py"
Cohesion: 0.11
Nodes (10): __getattr__(), moondream2_snapshot_dir(), moondream2_tokenizer_snapshot_dir(), CachedModelsStatus, inspect_cached_models(), prefetch_all_models(), PrefetchSummary, resolve_device() (+2 more)

### Community 67 - "auth"
Cohesion: 0.14
Nodes (14): pattern, type, items, minItems, type, additionalProperties, properties, required (+6 more)

### Community 68 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 69 - "file-database-cache.ts"
Cohesion: 0.14
Nodes (11): dbSingleFlight, dictSingleFlight, languageDictCache, loadSingleDictionaryWithFallback(), validateKeyValueDictionaryPayload(), SHA1_REGEX, VALID_FILE_TYPES, buildDerivedMediaIndexes() (+3 more)

### Community 70 - "settings.vue"
Cohesion: 0.06
Nodes (25): emit, { t }, emit, { t, locale }, handleReset(), { map }, settingsStore, showToast() (+17 more)

### Community 71 - "KeyValueStore"
Cohesion: 0.15
Nodes (7): KeyValueStore, test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_and_from_mapping(), 3. `cli/src/photosphere/ai/translator.py` (Modify), 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 9. `cli/tests/ai/test_translator.py` (Modify), [MODIFY] [translator.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/ai/translator.py)

### Community 72 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 73 - "StorageSyncError"
Cohesion: 0.15
Nodes (13): StorageConflictError, StorageSyncError, _raise_creds(), 11. `cli/tests/test_main.py` (Modify), 1. `cli/src/photosphere/storage/gcs_client.py` (Modify), 1. GCS Precondition Conflict Handling (`cli/src/photosphere/storage/gcs_client.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 7. `cli/tests/storage/test_gcs_client.py` (Modify) (+5 more)

### Community 74 - "photosphere-config.ts"
Cohesion: 0.06
Nodes (34): ALIAS_OVERRIDES, 'app:resolve'(), demoRoot, isSsrServerPath(), MODULE_OVERRIDES, 'nitro:config'(), ssrRoot, ssrServerDir (+26 more)

### Community 75 - "GalleryFilters"
Cohesion: 0.13
Nodes (14): 4. `./contracts/media_database.schema.json`, `./contracts/kv_dictionary.schema.json`, `./contracts/albums.schema.json` & `./contracts/fixtures/*.json` (Create), 1. High-Level System Architecture & Data Flow, 2. In-Memory Spatial Indexing & Two-Tier Aggregation, 3. API Contracts, 4. Frontend Map Engine, Click-to-Inspect & Component Hierarchy, 5. Settings Persistence & Theme Synchronization (`useMapSettings.ts` & `MapSettingsCard.vue`), Antimeridian & `worldCopyJump` Viewport Bounds Normalization, Click-to-Inspect Area & Non-Modal `MapInspectDrawer.vue` (+6 more)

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
Cohesion: 0.12
Nodes (16): Additional Resources, Critical User Journeys (CUJs), CUJ 1: Unified Root Makefile Development & Verification, CUJ 2: Local Media Ingestion, Deduplication & Dual-Bucket Sync via CLI, CUJ 3: One-Time Disposable v2-to-v3 Database Migration, CUJ 4: Authenticated SSR Browsing, Search & Album Updates, Detailed Implementation Plan, Future Improvements (+8 more)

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
Cohesion: 0.12
Nodes (12): emit, { t }, emit, navItems, props, { t }, createPhotosphereI18n(), getSharedI18n() (+4 more)

### Community 84 - "conftest.py"
Cohesion: 0.11
Nodes (5): cli_settings(), create_sample_mp4(), fake_translator(), test_end_to_end_ingest_no_ai_then_annotate_then_verify_db(), test_gcs_storage_client_enforces_bucket_classes_and_aborts_on_missing_db()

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
Cohesion: 0.05
Nodes (39): 1. Install the CLI, 2. Set Up Your Cloud Project, 3. Verify Your Setup, 4. Upload Your First Photos & Videos, 5. Open the Web App, Albums, Commands Reference, Common Workflows (+31 more)

### Community 91 - "Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap"
Cohesion: 0.05
Nodes (39): Additional Resources, Alternative A: Client-Side `fetch()` + `URL.createObjectURL()` for Authenticated Media, Alternative B: Switching `media_bucket` from `ARCHIVE` to `STANDARD` GCS Storage Class, Alternative C: Client-Measured Justified-Row Masonry Grid, Alternative D: Porting v2's `hashList` / `excludeHashList` Query Params and Precision-5 Geohash Filter, Alternative E: Single Monolithic Design Document, Alternatives Considered, Critical User Journeys (CUJs) (+31 more)

### Community 92 - "MediaDecodeError"
Cohesion: 0.12
Nodes (16): MediaDecodeError, Automated Tests, [DELETE] Legacy flat test files, Goal Description, Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite, Manual Verification, [MODIFY] [base.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/media/base.py), [image.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/media/image.py), & [video.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/media/video.py), [MODIFY] [ingest.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/ingest.py) & [annotate.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/annotate.py) (+8 more)

### Community 93 - "test_deploy.py"
Cohesion: 0.19
Nodes (9): FakeRestClient, _sample_config(), test_auth_domain_403_produces_warning_without_failing_deploy(), test_cli_deploy_dry_run_redacts_secret_and_skips_network(), test_cli_deploy_invokes_deployer_and_prints_url(), test_cli_deploy_json_and_storage_sync_error(), test_deploy_whitelists_all_cloud_run_urls_and_extra_domains(), test_first_deploy_creates_service_sets_iam_and_adds_auth_domain() (+1 more)

### Community 94 - "photosphere_config.schema.json"
Cohesion: 0.25
Nodes (7): additionalProperties, description, $id, required, $schema, title, type

### Community 95 - "ImageProcessor"
Cohesion: 0.16
Nodes (10): create_jpeg_thumbnail_from_pil(), _extract_exif_metadata(), _extract_gps_pair(), ImageProcessor, _parse_exif_datetime(), test_exif_datetime_and_gps_parsers(), test_image_processor_handles_animated_gif(), test_image_processor_raises_media_decode_error_on_corrupt_file() (+2 more)

### Community 96 - "CLI Refactor Follow-ups (Post-Review Hardening)"
Cohesion: 0.17
Nodes (10): BucketClassError, Alternative A: Raise `StorageSyncError` Directly Without a Subclass, Alternative B: Wrap `KeyValueStore.store` in `MappingProxyType` or Make It Private (`_store`), Alternatives Considered, CLI Refactor Follow-ups (Post-Review Hardening), Goals, Non-Goals, Open Questions (+2 more)

### Community 97 - "VideoProcessor"
Cohesion: 0.21
Nodes (7): VideoProcessor, test_video_gps_bounds_and_skip_thumbnail(), test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions(), test_video_processor_raises_media_decode_error_on_corrupt_container(), test_video_processor_scales_first_frame_identically_to_images(), test_video_processor_supports_avi_and_mpg()

### Community 98 - "resolve_credentials_source"
Cohesion: 0.23
Nodes (5): _build_storage_client(), resolve_credentials_source(), 5. `cli/src/photosphere/main.py` (Modify), 5. Shared Dictionary Loading in `main.py` (`cli/src/photosphere/main.py`), Detailed Implementation

### Community 99 - "Target Files to Create/Modify"
Cohesion: 0.20
Nodes (10): 11. `cli/README.md` (Modify), 12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify), Detailed Implementation Plan (+2 more)

### Community 100 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, @nuxt/kit, @pinia/nuxt, @types/leaflet, typescript, vitest, vue-tsc

### Community 101 - "make_gcs"
Cohesion: 0.30
Nodes (6): make_gcs(), _seed_sample_dbs(), test_reconcile_aborts_on_missing_media_db_or_invalid_albums(), test_reconcile_deletes_blobs_prunes_dbs_and_handles_missing_blobs_idempotently(), test_reconcile_dry_run_previews_without_mutating_gcs(), test_reconcile_retries_once_on_412_conflict_preserving_additions()

### Community 102 - "CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits"
Cohesion: 0.18
Nodes (10): CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits, Critical User Journeys (CUJs), CUJ 1: Previewing a Chronological Upload with `--dry-run`, CUJ 2: Resuming an Interrupted Large Batch, CUJ 3: Handling Target-Key Collisions Safely, Goals, Non-Functional Requirements, Non-Goals (+2 more)

### Community 103 - "location-proxy.service.ts"
Cohesion: 0.24
Nodes (8): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), searchNominatimLocations(), withRateLimitMutex

### Community 104 - "CheckpointStore"
Cohesion: 0.18
Nodes (4): CheckpointStore, [MODIFY] [checkpoint.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/storage/checkpoint.py), [MODIFY] [main.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/main.py), Phase 3: Storage, Checkpoint Resilience & CLI Cleanup (`src/photosphere/storage/`, `main.py`)

### Community 105 - "Target Files to Create/Modify"
Cohesion: 0.22
Nodes (9): _similarity_from_decoded(), 10. `cli/tests/media/test_video.py` (Modify), 2. `cli/src/photosphere/dedup/hashing.py` (Modify), 2. Shared Perceptual Hash Similarity Helper (`cli/src/photosphere/dedup/hashing.py`), 6. `cli/tests/<pkg>/__init__.py` (Create — 7 files), 8. `cli/tests/dedup/test_hashing.py` (Modify), Detailed Implementation Plan, Target Files to Create/Modify (+1 more)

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
Cohesion: 0.33
Nodes (6): 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary, Technical Plan (Architecture), useRuntimeConfig()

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

### Community 144 - "_PhotosphereJsonSource"
Cohesion: 0.12
Nodes (10): _PhotosphereJsonSource, Alternatives Considered, Architecture Overview, Component Changes, Goals, Host-Native CLI Packaging and Cross-Platform Distribution, Non-Goals, Overview (+2 more)

### Community 145 - "Alternatives Considered"
Cohesion: 0.40
Nodes (5): Alternative A: Separate `photosphere organize` Command for Local Dry-Run, Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`, Alternative C: Keep `routing_mode` Optional/Deprecated in `contracts/photosphere_config.schema.json`, Alternative D: Auto-Rename Colliding Keys with a SHA-1 Suffix or Abort the Batch, Alternatives Considered

## Knowledge Gaps
- **712 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+707 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1341 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `demo/app/composables/usePhotosphereApi.ts`, `PhotosphereSettings`, `AIProvider`, `IngestPipeline`, `GCSStorageClient`, `GalleryFilters`, `json`, `ingest.py`, `models/config.py`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `MediaDecodeError`?**
  _High betweenness centrality (0.229) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `demo/app/composables/usePhotosphereApi.ts` to `albums/index.vue`, `MediaLightbox.vue`, `ssr/app/composables/usePhotosphereApi.ts`, `MediaRecord`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`?**
  _High betweenness centrality (0.172) - this node is a cross-community bridge._
- **Why does `MediaGridItem` connect `MediaLightbox.vue` to `demo/app/composables/usePhotosphereApi.ts`, `shared/map-aggregation.ts`, `demo-engine.ts`, `GalleryFilters`, `ssr/app/composables/usePhotosphereApi.ts`, `map.vue`, `types.ts`, `i18n/index.ts`, `Target Files to Create/Modify`, `media-filters.ts`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `PhotosphereSettings` (e.g. with `build_gcs_client()` and `require_settings()`) actually correct?**
  _`PhotosphereSettings` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `StorageSyncError` (e.g. with `build_gcs_client()` and `annotate_command()`) actually correct?**
  _`StorageSyncError` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 27 inferred relationships involving `KeyValueStore` (e.g. with `Package Boundary & Ownership` and `OpusMTTranslator`) actually correct?**
  _`KeyValueStore` has 27 INFERRED edges - model-reasoned connections that need verification._
- **Are the 22 inferred relationships involving `MediaRecord` (e.g. with `PerceptualHashIndex` and `AnnotatePipeline`) actually correct?**
  _`MediaRecord` has 22 INFERRED edges - model-reasoned connections that need verification._