# Graph Report - photosphere-v3  (2026-12-05)

## Corpus Check
- 262 files · ~2,528,424 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 15 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2642 nodes · 6184 edges · 141 communities (124 shown, 17 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 752 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `14b44f04`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- settings.vue
- map-heatmap.test.ts
- file-database-cache.ts
- make_gcs
- EasyNMTTranslator
- GCSStorageClient
- MediaRecord
- .require_runtime_config
- demo-engine.ts
- image.py
- main.py
- map.vue
- useAppI18n
- i18n/index.ts
- settings.ts
- KeyValueStore
- reconcile.py
- test_bootstrap.py
- AlbumEditorDialog.vue
- SearchFilterBar.vue
- command.py
- Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`
- media-cache.service.ts
- video.py
- PerceptualHashIndex
- FileType
- Target Files to Create/Modify
- albums-cache.ts
- auth.service.ts
- [albumName].vue
- protocol.py
- MediaAnnotation
- typing
- BootstrapProvisioner
- CheckpointEntry
- albums/index.vue
- test_moondream2.py
- models.py
- constants.ts
- Target Files to Create/Modify
- PhotosphereSettings
- composables-and-shared.test.ts
- ssr/package.json
- remote.py
- ssr/app/composables/usePhotosphereApi.ts
- demo/package.json
- SkippedManager
- pathlib
- Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)
- GoogleRestClient
- AINotConfiguredError
- FakeBlob
- properties
- Target Files to Create/Modify
- dependencies
- cli
- photosphere/ai/__init__.py
- albums.schema.json
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- media-filters.ts
- Detailed Implementation
- pages/index.vue
- dependencies
- components.json
- build_demo_dataset.py
- Goal Description
- progress.py
- auth
- properties
- types.ts
- MapSettingsCard.vue
- _FakeResponse
- properties
- demo/nuxt.config.ts
- photosphere-config.ts
- Technical Plan (Architecture)
- kv_dictionary.schema.json
- pipeline
- gcp
- Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture
- 11. `./ssr/app/types/leaflet-heat.d.ts` (Create)
- media_database.schema.json
- properties
- memories.vue
- MediaTile.vue
- devDependencies
- scripts
- deleted.schema.json
- properties
- scripts
- Photosphere
- Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap
- Commands Reference
- ssr/nuxt.config.ts
- photosphere_config.schema.json
- config.py
- test_gcs_client.py
- storage-download.ts
- moondream2.py
- Moondream2Provider
- devDependencies
- ImageProcessor
- CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits
- location-proxy.service.ts
- CheckpointStore
- test_reconcile.py
- Alternatives Considered
- CheckpointModeMismatchError
- .prettierrc.json
- MediaRecord
- items
- contracts
- Photosphere Static Demo
- h3.d.ts
- Alternatives Considered
- ssr/tsconfig.json
- latitude
- longitude
- infra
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

## God Nodes (most connected - your core abstractions)
1. `PhotosphereSettings` - 61 edges
2. `KeyValueStore` - 49 edges
3. `MediaRecord` - 47 edges
4. `IngestPipeline` - 46 edges
5. `h3` - 42 edges
6. `BootstrapProvisioner` - 41 edges
7. `useAppI18n()` - 39 edges
8. `cli()` - 37 edges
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
- `12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify)` --references--> `PhotosphereSettings`  [INFERRED]
  docs/designs/cli-routing-mode-and-periodic-commits.md → cli/src/photosphere/config.py

## Import Cycles
- None detected.

## Communities (141 total, 17 thin omitted)

### Community 0 - "settings.vue"
Cohesion: 0.07
Nodes (32): useFirebaseAuth(), DEMO_TOKEN, DEMO_USER, firebase, authStore, { initialized, isAuthenticated }, route, useFirebaseAuth() (+24 more)

### Community 1 - "map-heatmap.test.ts"
Cohesion: 0.08
Nodes (28): 4. [`./ssr/server/utils/file-database-cache.ts`](../../ssr/server/utils/file-database-cache.ts) (Modify), Snapshot Index Extensions (`ssr/server/utils/file-database-cache.ts` & `ssr/server/utils/geohash.ts`), attachRequestLogger(), resetMediaLruCacheForTests(), invalidateAlbumsCache(), invalidateDeletedCache(), invalidateFileDatabaseCache(), sortMediaHashesDescending() (+20 more)

### Community 2 - "file-database-cache.ts"
Cohesion: 0.13
Nodes (25): h3, SearchSuggestionItem, dbSingleFlight, dictSingleFlight, getLanguageDictionaries(), getMediaDatabase(), languageDictCache, loadSingleDictionaryWithFallback() (+17 more)

### Community 3 - "make_gcs"
Cohesion: 0.12
Nodes (16): create_sample_jpeg(), FakeAIProvider, make_gcs(), test_end_to_end_ingest_no_ai_then_annotate_then_verify_db(), test_annotate_pipeline_backfills_only_unannotated_records(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption() (+8 more)

### Community 4 - "EasyNMTTranslator"
Cohesion: 0.09
Nodes (14): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, AIProvider, release_ai_provider(), EasyNMTTranslator (+6 more)

### Community 5 - "GCSStorageClient"
Cohesion: 0.10
Nodes (14): BucketClassError, GCSStorageClient, StorageConflictError, StorageSyncError, 1. `cli/src/photosphere/storage/gcs_client.py` (Modify), 1. GCS Precondition Conflict Handling (`cli/src/photosphere/storage/gcs_client.py`), 6. `cli/tests/<pkg>/__init__.py` (Create — 7 files), 7. `cli/tests/storage/test_gcs_client.py` (Modify) (+6 more)

### Community 6 - "MediaRecord"
Cohesion: 0.10
Nodes (12): MediaMetadata, MediaRecord, _build_record_from_checkpoint(), _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, 10. `cli/src/photosphere/pipeline/ingest.py` (Modify) (+4 more)

### Community 7 - ".require_runtime_config"
Cohesion: 0.08
Nodes (18): ConfigFileError, _extract_settings_from_json(), _PhotosphereJsonSource, resolve_photosphere_config_path(), test_default_cache_dir_uses_home_photosphere_cache(), test_profile_isolation_shared_models_and_emulator_safety(), test_require_runtime_config_missing_and_invalid(), test_require_runtime_config_reads_explicit_and_home_fallback() (+10 more)

### Community 8 - "demo-engine.ts"
Cohesion: 0.05
Nodes (11): createDemoEngine(), DemoApiError, DemoEngineOptions, DemoMediaManifest, DemoMediaManifestEntry, DemoStorageLike, joinBaseUrl(), normalizeHashes() (+3 more)

### Community 9 - "image.py"
Cohesion: 0.11
Nodes (10): dms_to_decimal(), encode_geohash(), _narrow_interval(), create_jpeg_thumbnail_from_pil(), _extract_exif_metadata(), _extract_gps_pair(), _parse_exif_datetime(), test_gps_dms_to_decimal_and_geohash() (+2 more)

### Community 10 - "main.py"
Cohesion: 0.12
Nodes (22): _ai_runtime_options(), annotate(), _build_ai_overrides(), _build_gcs_client(), doctor(), ingest(), _inspect_cached_models(), prefetch_models() (+14 more)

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

### Community 12 - "useAppI18n"
Cohesion: 0.05
Nodes (46): emit, { t }, emit, { t }, emit, { t }, emit, { t, locale } (+38 more)

### Community 13 - "i18n/index.ts"
Cohesion: 0.21
Nodes (9): hasMobileVisibleContent, props, slots, { t }, createPhotosphereI18n(), getSharedI18n(), en, MessageSchema (+1 more)

### Community 14 - "settings.ts"
Cohesion: 0.13
Nodes (26): clamp(), DEFAULT_WORLD_HEATMAP_SETTINGS, parseClampedNumber(), ThemeMode, VALID_BASEMAPS, VALID_DATA_MODES, validateAndMergeMapSettings(), normalizeSupportedLocale() (+18 more)

### Community 15 - "KeyValueStore"
Cohesion: 0.07
Nodes (20): KeyValueStore, test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_from_mapping_and_load_file(), test_translator_offline_flag_and_error_wrapping(), 3. `cli/src/photosphere/ai/translator.py` (Modify), 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 9. `cli/tests/ai/test_translator.py` (Modify) (+12 more)

### Community 16 - "reconcile.py"
Cohesion: 0.09
Nodes (12): AlbumRecord, DeletedDatabase, KeyValueDictionary, MediaDatabase, _deduplicate_preserving_order(), _parse_gs_uri(), PlannedDeletion, ReconcileDeletionsPipeline (+4 more)

### Community 17 - "test_bootstrap.py"
Cohesion: 0.11
Nodes (18): BootstrapOptions, _FakeSession, _sample_config(), _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), test_fast_path_prints_existing_config_without_network(), test_google_rest_client_overrides_adc_quota_project_and_retries_propagation(), test_init_backup_upload_and_remote_recovery_flow() (+10 more)

### Community 18 - "AlbumEditorDialog.vue"
Cohesion: 0.22
Nodes (9): emit, nameInput, onSubmit(), props, { t }, validationError, emit, onInput() (+1 more)

### Community 19 - "SearchFilterBar.vue"
Cohesion: 0.06
Nodes (30): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+22 more)

### Community 20 - "command.py"
Cohesion: 0.10
Nodes (12): _build_options(), init_command(), _parse_emails(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir(), BootstrapConfigError, load_and_validate_config() (+4 more)

### Community 21 - "Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`"
Cohesion: 0.08
Nodes (24): 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 3. REST API Provisioning Sequence & Interactive Console Fallback, 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary, Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs, Alternative B: Terraform / OpenTofu Module Under `infra/`, Alternative C: Generating Separate `cli/.env` and `ssr/.env` Files Instead of `photosphere.config.json`, Alternative D: Using `fake-gcs-server` as the Runtime Dev Environment Instead of a Real GCP Dev Project (+16 more)

### Community 22 - "media-cache.service.ts"
Cohesion: 0.20
Nodes (17): getEventLogger(), applyCommonMediaHeaders(), CacheDirState, cacheStateByDir, evictIfNeeded(), EXTENSION_MIME_MAP, getCacheState(), hydrationSingleFlight (+9 more)

### Community 23 - "video.py"
Cohesion: 0.12
Nodes (15): MediaDecodeError, _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _extract_first_frame_jpeg(), _extract_video_metadata(), _first_frame_from_container(), _metadata_from_container() (+7 more)

### Community 24 - "PerceptualHashIndex"
Cohesion: 0.12
Nodes (13): _decode_hash_bits(), find_similar_annotated_record(), hamming_distance_percentage(), PerceptualHashIndex, _similarity_from_decoded(), test_find_similar_annotated_record_predecoded_and_malformed_candidates(), test_hamming_and_find_similar_share_similarity_behavior(), test_hamming_distance_percentage_hex_binary_and_edge_cases() (+5 more)

### Community 25 - "FileType"
Cohesion: 0.11
Nodes (12): classify_media_type(), compute_sha1(), VideoProcessor, FileType, test_compute_sha1_and_classify_media_type(), test_media_metadata_properties_and_decode_error(), test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions() (+4 more)

### Community 26 - "Target Files to Create/Modify"
Cohesion: 0.06
Nodes (30): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 12. `./ssr/app/composables/useMapSettings.ts` (Create), 13. [`./ssr/app/composables/useGalleryFilters.ts`](../../ssr/app/composables/useGalleryFilters.ts) (Modify), 14. [`./ssr/app/composables/usePhotosphereApi.ts`](../../ssr/app/composables/usePhotosphereApi.ts) (Modify), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 16. [`./ssr/app/pages/settings.vue`](../../ssr/app/pages/settings.vue) (Modify), 19. [`./ssr/app/components/organisms/AppShell.vue`](../../ssr/app/components/organisms/AppShell.vue) (Modify), 1. [`./ssr/package.json`](../../ssr/package.json) (Modify) (+22 more)

### Community 27 - "albums-cache.ts"
Cohesion: 0.11
Nodes (33): ServeMediaInput, AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), getAlbums(), normalizeHashes() (+25 more)

### Community 28 - "auth.service.ts"
Cohesion: 0.11
Nodes (24): firebase-admin, authenticateApiRequest(), assertAdminUser(), createMediaSessionCookieValue(), defaultVerifyToken(), diskSecretCache, extractBearerToken(), extractCookieValue() (+16 more)

### Community 29 - "[albumName].vue"
Cohesion: 0.07
Nodes (19): actionError, albumName, authStore, bannerError, { canEditAlbums }, deleteOpen, deleteSubmitting, {
  items,
  hasMore,
  loading,
  loadingMore,
  errorMessage,
  errorRequestId,
  activeItem,
  activeDetail,
  detailLoading,
  hasPrev,
  hasNext,
  loadInitial,
  loadMore,
  openLightbox,
  closeLightbox,
  prevItem,
  nextItem,
  setDeletedStatus,
} (+11 more)

### Community 30 - "protocol.py"
Cohesion: 0.13
Nodes (9): configure_hf_cache_env(), format_hf_load_hint(), load_optional_ai_provider(), resolve_device(), resolve_dtype(), test_configure_hf_cache_env_and_format_hint(), test_load_optional_ai_provider_cpu_logs_10min_warning(), test_load_optional_ai_provider_remote_and_missing_extras() (+1 more)

### Community 31 - "MediaAnnotation"
Cohesion: 0.15
Nodes (9): AIInferenceError, analyze_with_retry(), MediaAnnotation, test_analyze_with_retry_and_release(), analyze(), test_analyze_with_retry_prefers_analyze_image_when_supported(), analyze(), analyze_image() (+1 more)

### Community 32 - "typing"
Cohesion: 0.09
Nodes (12): _normalize_whitespace(), _should_drop_parenthetical(), _strip_meta_parenthetical_notes(), _replace(), _strip_trailing_meta_note(), translate_text(), validate_against_contract(), test_translate_text_cleans_meta_notes() (+4 more)

### Community 33 - "BootstrapProvisioner"
Cohesion: 0.09
Nodes (3): PhotosphereConfig, BootstrapProvisioner, 9. `./scripts/init/provisioner.py` (Create)

### Community 34 - "CheckpointEntry"
Cohesion: 0.17
Nodes (6): CheckpointEntry, test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears(), 8. `cli/src/photosphere/storage/checkpoint.py` (Modify), Non-Goals

### Community 35 - "albums/index.vue"
Cohesion: 0.08
Nodes (23): albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName, editorError, editorMode (+15 more)

### Community 36 - "test_moondream2.py"
Cohesion: 0.12
Nodes (6): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure()

### Community 37 - "models.py"
Cohesion: 0.13
Nodes (8): AuthConfig, build_config_metadata(), ConfigMetadata, FirebaseConfig, GcpConfig, PipelineConfig, StorageConfig, 7. `./scripts/init/models.py` (Create)

### Community 38 - "constants.ts"
Cohesion: 0.12
Nodes (32): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), AlbumThumbnailUrlResolver, DATE_ONLY_REGEX, GEOHASH_PRECISIONS, GeohashPrecision, LANG_REGEX, MediaFileType (+24 more)

### Community 39 - "Target Files to Create/Modify"
Cohesion: 0.17
Nodes (12): 11. `cli/README.md` (Modify), 12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 5. `cli/src/photosphere/config.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify) (+4 more)

### Community 40 - "PhotosphereSettings"
Cohesion: 0.12
Nodes (8): PhotosphereSettings, commit_media_and_english_dbs(), create_ai_provider(), load_remote_kv_store(), load_remote_media_db(), sync_target_language_dictionaries(), test_create_ai_provider_passes_settings_to_loader(), test_load_and_commit_media_and_kv_stores()

### Community 41 - "composables-and-shared.test.ts"
Cohesion: 0.10
Nodes (21): emit, formattedDate, onKeyDown(), props, showInfo, { t, locale }, isAbortError(), useMediaFeed() (+13 more)

### Community 42 - "ssr/package.json"
Cohesion: 0.07
Nodes (27): pino-pretty, prettier, @vitest/coverage-v8, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next (+19 more)

### Community 43 - "remote.py"
Cohesion: 0.11
Nodes (6): _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_sends_x_api_key_and_normalizes(), fake_urlopen()

### Community 44 - "ssr/app/composables/usePhotosphereApi.ts"
Cohesion: 0.15
Nodes (12): useSearchAutocomplete(), API_ENDPOINTS, firstString(), optionalNonNegativeInt(), optionalNumber(), parseFiltersFromQuery(), parseSearchField(), queryHasFilterParams() (+4 more)

### Community 45 - "demo/package.json"
Cohesion: 0.08
Nodes (24): class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, @nuxt/kit, pinia (+16 more)

### Community 46 - "SkippedManager"
Cohesion: 0.18
Nodes (3): SkippedManager, SkippedEntry, SkippedManifest

### Community 47 - "pathlib"
Cohesion: 0.11
Nodes (4): cli_settings(), create_sample_mp4(), fake_translator(), test_skipped_manager_moves_collision_safely_and_logs_manifest()

### Community 48 - "Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)"
Cohesion: 0.13
Nodes (14): Additional Resources, Critical User Journeys (CUJs), CUJ 1: Fast Local Offline Ingest on macOS Metal (Apple M2 Pro), CUJ 2: Cross-Platform Local & Remote Parity, CUJ 3: Re-Running or Inspecting Latency Breakdown, Detailed Implementation Plan, Future Improvements, Goals (+6 more)

### Community 49 - "GoogleRestClient"
Cohesion: 0.14
Nodes (3): GoogleRestClient, _parse_error_details(), RestApiError

### Community 50 - "AINotConfiguredError"
Cohesion: 0.12
Nodes (11): AINotConfiguredError, RemoteMoondreamProvider, 1. `cli/src/photosphere/config.py` (Modify), 2. `cli/src/photosphere/ai/protocol.py` (Modify), 3. `cli/src/photosphere/ai/moondream2.py` (Modify), 4. `cli/src/photosphere/ai/remote.py` (Modify), 5. `cli/src/photosphere/pipeline/common.py` (Modify), 6. `cli/src/photosphere/media/image.py` (Modify) (+3 more)

### Community 51 - "FakeBlob"
Cohesion: 0.14
Nodes (3): FakeBlob, FakeBucket, FakeClient

### Community 52 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 53 - "Target Files to Create/Modify"
Cohesion: 0.10
Nodes (21): 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 1. `./contracts/photosphere_config.schema.json` (Create), 22. `./cli/Dockerfile` (Modify), 23. `./ssr/Dockerfile` (Modify) (+13 more)

### Community 54 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+12 more)

### Community 55 - "cli"
Cohesion: 0.12
Nodes (19): cli(), _configure_logging(), _is_interactive_tty(), test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_reconcile_deletions_cli_dry_run_and_live(), test_translate_and_verify_db_catch_storage_sync_error() (+11 more)

### Community 56 - "photosphere/ai/__init__.py"
Cohesion: 0.14
Nodes (12): normalize_caption(), normalize_tags(), parse_tags_response(), load_capped_rgb_image(), test_normalize_caption_collapses_whitespace_and_keeps_first_sentence(), test_normalize_tags_accepts_fewer_than_three_without_padding(), test_normalize_tags_cleans_deduplicates_and_caps_at_five(), test_parse_tags_response_handles_json_and_delimited_fallback() (+4 more)

### Community 57 - "albums.schema.json"
Cohesion: 0.12
Nodes (17): description, items, type, $id, items, additionalProperties, pattern, properties (+9 more)

### Community 58 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 59 - "media-filters.ts"
Cohesion: 0.24
Nodes (16): 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), Extended `GET /api/files` (`ssr/server/api/files/index.get.ts` & `ssr/server/utils/file-filters.ts`), Non-Functional Requirements, defaultMediaUrlResolver(), extractFileName(), filterMediaHashes(), haversineDistanceKm() (+8 more)

### Community 60 - "Detailed Implementation"
Cohesion: 0.29
Nodes (3): _build_storage_client(), resolve_credentials_source(), Detailed Implementation

### Community 61 - "pages/index.vue"
Cohesion: 0.09
Nodes (17): 18. `./ssr/app/pages/map.vue` (Create), iconComponent, iconMap, props, useGalleryFilters(), authStore, { canEditAlbums }, deleteSubmitting (+9 more)

### Community 62 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, class-variance-authority, clsx, leaflet, leaflet.heat, lucide-vue-next, nuxt, pinia (+8 more)

### Community 63 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 64 - "build_demo_dataset.py"
Cohesion: 0.17
Nodes (11): _dms_to_decimal(), encode_geohash(), extract_author_hint(), extract_exif_date_and_gps(), main(), save_resized_webp(), save_video_thumbnail_webp(), sha1_file() (+3 more)

### Community 65 - "Goal Description"
Cohesion: 0.15
Nodes (12): Automated Tests, [DELETE] Legacy flat test files, Goal Description, Implementation Plan: CLI Clean-Code Refactoring, Optimization, Resilience & Mirrored Test Suite, Manual Verification, [NEW] 1:1 Mirrored test modules (keeping `conftest.py`, `test_config.py`, `test_main.py`, `test_progress.py` at `cli/tests/` root), [NEW] [common.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/common.py), Phase 1: DRY Pipeline & Database Sync Layer (`src/photosphere/pipeline/`) (+4 more)

### Community 66 - "progress.py"
Cohesion: 0.11
Nodes (7): tqdm_logger_factory(), _factory(), tqdm_progress(), TqdmPrintLogger, test_tqdm_print_logger_writes_via_tqdm(), test_tqdm_progress_respects_enabled_flag(), test_translator_progress_tracks_only_missing_entries()

### Community 67 - "auth"
Cohesion: 0.14
Nodes (14): pattern, type, items, minItems, type, additionalProperties, properties, required (+6 more)

### Community 68 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 69 - "types.ts"
Cohesion: 0.15
Nodes (23): getDemoEngine(), PhotosphereApiError, usePhotosphereApi(), DemoEngine, Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), 17. `./ssr/app/components/organisms/MapInspectDrawer.vue` (Create), PhotosphereApi (+15 more)

### Community 70 - "MapSettingsCard.vue"
Cohesion: 0.10
Nodes (11): emit, { t }, handleReset(), { map }, settingsStore, showToast(), { t }, toastMessage (+3 more)

### Community 71 - "_FakeResponse"
Cohesion: 0.18
Nodes (6): _FakeResponse, _FakeRestRouter, _handler(), __init__(), _propagation_handler(), _handler()

### Community 72 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 73 - "demo/nuxt.config.ts"
Cohesion: 0.18
Nodes (9): ALIAS_OVERRIDES, 'app:resolve'(), demoRoot, isSsrServerPath(), MODULE_OVERRIDES, 'nitro:config'(), ssrRoot, ssrServerDir (+1 more)

### Community 74 - "photosphere-config.ts"
Cohesion: 0.19
Nodes (15): 4. `ssr/server/utils/photosphere-config.ts` (Modify), 18. `./ssr/server/utils/photosphere-config.ts` (Create), 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 20. `./ssr/nuxt.config.ts` (Modify), 21. `./ssr/test/server/database-contracts.test.ts` (Modify), applyConfigToProcessEnv(), assertNonEmptyString(), assertRecord() (+7 more)

### Community 75 - "Technical Plan (Architecture)"
Cohesion: 0.18
Nodes (11): 1. High-Level System Architecture & Data Flow, 2. In-Memory Spatial Indexing & Two-Tier Aggregation, 3. API Contracts, 4. Frontend Map Engine, Click-to-Inspect & Component Hierarchy, 5. Settings Persistence & Theme Synchronization (`useMapSettings.ts` & `MapSettingsCard.vue`), Antimeridian & `worldCopyJump` Viewport Bounds Normalization, Click-to-Inspect Area & Non-Modal `MapInspectDrawer.vue`, `GET /api/map/heatmap` (`ssr/server/api/map/heatmap.get.ts`) (+3 more)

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
Cohesion: 0.06
Nodes (31): 1. Monorepo Boundaries & Root `Makefile`, 2. End-to-End Architecture & Data Flow, 3. Shared Data Contracts (`contracts/`) & Dual-Bucket Layout, 4. CLI Package Design (`cli/`), 5. Nuxt SSR Application Design (`ssr/`), 6. Disposable Migration Script (`scripts/migrate_v2_to_v3.py`) & Cloud Infra (`infra/`), Additional Resources, Alternative A: Retaining Protobuf (`photosphere_database_cloud.pb`) (+23 more)

### Community 80 - "11. `./ssr/app/types/leaflet-heat.d.ts` (Create)"
Cohesion: 0.29
Nodes (5): 11. `./ssr/app/types/leaflet-heat.d.ts` (Create), HeatLatLngTuple, HeatLayer, HeatMapOptions, leaflet

### Community 81 - "media_database.schema.json"
Cohesion: 0.20
Nodes (9): additionalProperties, $ref, description, $id, propertyNames, pattern, $schema, title (+1 more)

### Community 82 - "properties"
Cohesion: 0.20
Nodes (10): minLength, type, minLength, type, properties, cli_version, hostname, updated_at (+2 more)

### Community 83 - "memories.vue"
Cohesion: 0.11
Nodes (17): emit, groupedByDate, props, sentinelRef, setupObserver(), { t, locale }, activeMonthDay, authStore (+9 more)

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
Nodes (42): 4. `./contracts/media_database.schema.json`, `./contracts/kv_dictionary.schema.json`, `./contracts/albums.schema.json` & `./contracts/fixtures/*.json` (Create), Additional Resources, Alternative A: Client-Side `fetch()` + `URL.createObjectURL()` for Authenticated Media, Alternative B: Switching `media_bucket` from `ARCHIVE` to `STANDARD` GCS Storage Class, Alternative C: Client-Measured Justified-Row Masonry Grid, Alternative D: Porting v2's `hashList` / `excludeHashList` Query Params and Precision-5 Geohash Filter, Alternative E: Single Monolithic Design Document, Alternatives Considered (+34 more)

### Community 92 - "Commands Reference"
Cohesion: 0.22
Nodes (9): Commands Reference, `photosphere annotate`, `photosphere doctor` & `photosphere version`, `photosphere ingest <INPUT_DIR>`, `photosphere init`, `photosphere translate`, `photosphere verify-db`, Supported Media Formats (+1 more)

### Community 93 - "ssr/nuxt.config.ts"
Cohesion: 0.22
Nodes (3): currentDir, isBuildWithoutConfig(), PhotosphereConfig

### Community 94 - "photosphere_config.schema.json"
Cohesion: 0.25
Nodes (7): additionalProperties, description, $id, required, $schema, title, type

### Community 95 - "config.py"
Cohesion: 0.14
Nodes (4): default_models_dir(), normalize_profile_name(), profile_display_name(), profile_root_dir()

### Community 96 - "test_gcs_client.py"
Cohesion: 0.13
Nodes (4): test_gcs_delete_blob_handles_existing_missing_and_api_error(), test_gcs_storage_client_enforces_bucket_classes_and_aborts_on_missing_db(), test_gcs_upload_errors_wrap_in_storage_sync_error(), test_resolve_credentials_source_precedence()

### Community 97 - "storage-download.ts"
Cohesion: 0.25
Nodes (13): buildFirebaseMediaReadUrl(), downloadDataFile(), downloadDataFileWithMetadata(), DownloadedJsonResult, DownloadedMediaResult, downloadMediaObject(), ensureMountedVolumeDir(), getDefaultCacheDir() (+5 more)

### Community 98 - "moondream2.py"
Cohesion: 0.17
Nodes (3): moondream2_snapshot_dir(), moondream2_tokenizer_snapshot_dir(), empty_device_cache()

### Community 99 - "Moondream2Provider"
Cohesion: 0.22
Nodes (6): Moondream2Provider, Stage 0: Baseline Profiling & A/B Validation Gate (Pre-Implementation), Stage 1: Inference Fast-Path (`protocol.py`, `config.py`, `moondream2.py`, `remote.py`), Stage 2: Single-Pass Decode Cascade & Pipeline I/O Cleanup (`media/base.py`, `media/image.py`, `ai/protocol.py`, `ai/moondream2.py`, `pipeline/ingest.py`, `dedup/hashing.py`), Stage 3 (Conditional): Bounded 1-Worker CPU Prefetch Queue, Technical Plan (Architecture)

### Community 100 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, @nuxt/kit, @pinia/nuxt, @types/leaflet, typescript, vitest, vue-tsc

### Community 101 - "ImageProcessor"
Cohesion: 0.31
Nodes (6): ImageProcessor, create_sample_rgba_png(), test_image_processor_handles_animated_gif(), test_image_processor_raises_media_decode_error_on_corrupt_file(), test_image_processor_scales_thumbnails_transposes_exif_and_preserves_rgba(), test_process_for_ingest_single_pass_cascade_and_skip_thumbnail()

### Community 102 - "CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits"
Cohesion: 0.18
Nodes (10): CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits, Critical User Journeys (CUJs), CUJ 1: Previewing a Chronological Upload with `--dry-run`, CUJ 2: Resuming an Interrupted Large Batch, CUJ 3: Handling Target-Key Collisions Safely, Goals, Non-Functional Requirements, Non-Goals (+2 more)

### Community 103 - "location-proxy.service.ts"
Cohesion: 0.24
Nodes (8): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), searchNominatimLocations(), withRateLimitMutex

### Community 105 - "test_reconcile.py"
Cohesion: 0.36
Nodes (4): _seed_sample_dbs(), test_reconcile_deletes_blobs_prunes_dbs_and_handles_missing_blobs_idempotently(), test_reconcile_dry_run_previews_without_mutating_gcs(), test_reconcile_retries_once_on_412_conflict_preserving_additions()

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

### Community 113 - "h3.d.ts"
Cohesion: 0.47
Nodes (4): pino, AuthUser, h3, H3EventContext

### Community 114 - "Alternatives Considered"
Cohesion: 0.40
Nodes (5): Alternative A: Separate `photosphere organize` Command for Local Dry-Run, Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`, Alternative C: Keep `routing_mode` Optional/Deprecated in `contracts/photosphere_config.schema.json`, Alternative D: Auto-Rename Colliding Keys with a SHA-1 Suffix or Abort the Batch, Alternatives Considered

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

## Knowledge Gaps
- **702 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+697 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1233 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `typing`, `make_gcs`, `EasyNMTTranslator`, `GCSStorageClient`, `types.ts`, `PhotosphereSettings`, `SkippedManager`, `KeyValueStore`, `reconcile.py`, `AINotConfiguredError`, `PerceptualHashIndex`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`?**
  _High betweenness centrality (0.236) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `types.ts` to `composables-and-shared.test.ts`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `MediaRecord`?**
  _High betweenness centrality (0.179) - this node is a cross-community bridge._
- **Why does `useMediaFeed()` connect `composables-and-shared.test.ts` to `settings.vue`, `types.ts`, `useAppI18n`, `settings.ts`, `pages/index.vue`, `memories.vue`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `[albumName].vue`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `PhotosphereSettings` (e.g. with `_build_gcs_client()` and `doctor()`) actually correct?**
  _`PhotosphereSettings` has 44 INFERRED edges - model-reasoned connections that need verification._
- **Are the 24 inferred relationships involving `KeyValueStore` (e.g. with `Package Boundary & Ownership` and `KeyValueDictionary`) actually correct?**
  _`KeyValueStore` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Are the 20 inferred relationships involving `MediaRecord` (e.g. with `find_similar_annotated_record()` and `PerceptualHashIndex`) actually correct?**
  _`MediaRecord` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `IngestPipeline` (e.g. with `ingest()` and `AIProvider`) actually correct?**
  _`IngestPipeline` has 29 INFERRED edges - model-reasoned connections that need verification._