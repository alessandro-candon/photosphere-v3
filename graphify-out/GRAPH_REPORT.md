# Graph Report - photosphere-v3  (2026-11-29)

## Corpus Check
- 222 files · ~2,326,783 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2434 nodes · 5481 edges · 162 communities (129 shown, 33 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 752 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5cb8b10e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- create_sample_jpeg
- file-database-cache.ts
- base.py
- map.vue
- settings.vue
- VideoProcessor
- map-heatmap.test.ts
- package.json
- test_remote_provider_auth_and_transient_errors
- annotate.py
- database.py
- Target Files to Create/Modify
- BootstrapProvisioner
- test_bootstrap.py
- filters.ts
- test_gcs_upload_errors_wrap_in_storage_sync_error
- MediaAnnotation
- test_moondream2.py
- SearchFilterBar.vue
- usePhotosphereApi.ts
- .from_mapping
- PerceptualHashIndex
- ingest.py
- Target Files to Create/Modify
- albums/index.vue
- command.py
- models.py
- CheckpointStore
- auth.service.ts
- Moondream2Provider
- request-parsers.ts
- main.py
- [albumName].vue
- dependencies
- rest_client.py
- StorageSyncError
- MediaLightbox.vue
- useMapSettings.ts
- FakeBlob
- albums.schema.json
- Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap
- Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`
- video.py
- properties
- components.json
- progress.py
- media-cache.service.ts
- Photosphere
- memories.vue
- config.py
- composables-and-shared.test.ts
- properties
- Detailed Implementation
- properties
- test_skipped_manager_moves_collision_safely_and_logs_manifest
- cli
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- kv_dictionary.schema.json
- pipeline
- test_translator.py
- PhotosphereSettings
- translator.py
- Path
- media_database.schema.json
- 11. `./ssr/app/types/leaflet-heat.d.ts` (Create)
- scripts
- Marble Bust of Victor Hugo (S.00464)
- properties
- test_ingest_caches_provider_uses_source_path_and_handles_retry_fallback
- Azov (151)
- CLI Refactor Follow-ups (Post-Review Hardening)
- CheckpointEntry
- photosphere_config.schema.json
- auth
- Hawker Hurricane R4118
- gcp
- CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits
- Avaceratops
- Charioteer of Delphi (Aurige de Delphes)
- Target Files to Create/Modify
- Technical Plan (Architecture)
- devDependencies
- .prettierrc.json
- Agate de l'Esterel
- Fallen Autumn Maple Leaves
- Baska Voda Mountain Image
- MediaRecord
- items
- Sand Lizard (Lacerta agilis)
- Red-knobbed Starfish (Protoreaster linckii)
- tsconfig.json
- Afrovenator abakensis
- latitude
- longitude
- Technical Plan (Architecture)
- Russet Potato Cultivar
- M. Nonius Balbus Equestrian Statue
- Nipponosaurus
- World Map Heatmap & Spatial Inspector
- _FakeResponse
- average_hash
- caption_index
- created_at
- created_at_timestamp
- file_type
- thumbnail_bucket_uri
- albums-cache.ts
- MediaRecord
- Photosphere V3 App Icon / Logo (gif.gif)
- SkippedManager
- properties
- Common Workflows
- Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture
- Photosphere V3
- photosphere_v3_icon.svg
- leaflet-heat.d.ts
- location-proxy.service.ts
- Commands Reference
- Non-Functional Requirements
- Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)
- photosphere
- pnpm-workspace.yaml allowBuilds
- Alternatives Considered
- Alternatives Considered
- .created_at_timestamp
- CheckpointModeMismatchError
- Target Files to Create/Modify
- .geohash
- Quick Start
- Using the Web App
- MediaTile.vue
- contracts
- Critical User Journeys (CUJs)
- image.py
- infra
- Configuration, Cache & Environment Variables
- Photosphere v3 SSR Webapp
- 2026-11-15_DRIFT_REPORT.md
- Docker Compose Services (fake-gcs-server, init, cli, ssr)
- test_annotate.py
- MapSettingsCard.vue
- test_end_to_end_ingest_no_ai_then_annotate_then_verify_db
- Verification Plan
- Proposed Changes (4 Incremental Phases)
- Alternatives Considered

## God Nodes (most connected - your core abstractions)
1. `PhotosphereSettings` - 54 edges
2. `KeyValueStore` - 49 edges
3. `IngestPipeline` - 46 edges
4. `MediaRecord` - 43 edges
5. `BootstrapProvisioner` - 41 edges
6. `h3` - 38 edges
7. `cli()` - 36 edges
8. `ingest()` - 35 edges
9. `StorageSyncError` - 33 edges
10. `vue` - 32 edges

## Surprising Connections (you probably didn't know these)
- `Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Future Improvements` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `Open Questions` --references--> `AIProvider`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/protocol.py
- `6. Test Packaging & Unit Tests (`cli/tests/`)` --references--> `KeyValueStore`  [INFERRED]
  docs/designs/cli-refactor-followups.md → cli/src/photosphere/ai/translator.py
- `The Problem` --references--> `KeyValueStore`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/translator.py

## Import Cycles
- None detected.

## Communities (162 total, 33 thin omitted)

### Community 0 - "create_sample_jpeg"
Cohesion: 0.27
Nodes (12): create_sample_jpeg(), FakeAIProvider, make_gcs(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption(), test_ingest_isolates_corrupt_media_without_aborting_batch(), test_ingest_pipeline_dedup_ai_translation_and_dual_bucket_routing() (+4 more)

### Community 1 - "file-database-cache.ts"
Cohesion: 0.05
Nodes (52): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), 4. [`./ssr/server/utils/file-database-cache.ts`](../../ssr/server/utils/file-database-cache.ts) (Modify), 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), Non-Functional Requirements, Snapshot Index Extensions (`ssr/server/utils/file-database-cache.ts` & `ssr/server/utils/geohash.ts`), GeohashClusterBucket (+44 more)

### Community 2 - "base.py"
Cohesion: 0.09
Nodes (14): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, classify_media_type(), compute_sha1(), dms_to_decimal() (+6 more)

### Community 3 - "map.vue"
Cohesion: 0.06
Nodes (36): leaflet.heat, {
  activeItem,
  activeDetail,
  detailLoading,
  hasPrev,
  hasNext,
  openLightbox,
  closeLightbox,
  prevItem,
  nextItem,
}, applyBasemap(), authStore, buildEsriBasemapLayer(), { canEditAlbums, isAuthenticated }, clearInspectOverlays(), closeInspector() (+28 more)

### Community 4 - "settings.vue"
Cohesion: 0.11
Nodes (14): emit, props, PhotosphereApiError, SUPPORTED_LANGUAGES, authStore, errorMsg, errorRequestId, lastResult (+6 more)

### Community 5 - "VideoProcessor"
Cohesion: 0.19
Nodes (7): VideoProcessor, test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions(), test_video_processor_raises_media_decode_error_on_corrupt_container(), test_video_processor_scales_first_frame_identically_to_images(), test_video_processor_supports_avi_and_mpg(), 4. CLI Package Design (`cli/`)

### Community 6 - "map-heatmap.test.ts"
Cohesion: 0.09
Nodes (26): vitest, attachRequestLogger(), searchNominatimLocations(), invalidateAlbumsCache(), invalidateFileDatabaseCache(), sortMediaHashesDescending(), currentConfig, mockNuxtApp (+18 more)

### Community 7 - "package.json"
Cohesion: 0.06
Nodes (39): class-variance-authority, clsx, nuxt, @nuxt/kit, @pinia/nuxt, pino-pretty, prettier, reka-ui (+31 more)

### Community 8 - "test_remote_provider_auth_and_transient_errors"
Cohesion: 0.17
Nodes (6): _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_sends_x_api_key_and_normalizes(), fake_urlopen()

### Community 9 - "annotate.py"
Cohesion: 0.09
Nodes (10): AIProvider, release_ai_provider(), EasyNMTTranslator, create_ai_provider(), test_create_ai_provider_passes_settings_to_loader(), AI Image Tagging, Captioning & Backfill (Moondream2), Alternatives Weighed, Overview (+2 more)

### Community 10 - "database.py"
Cohesion: 0.10
Nodes (11): AlbumRecord, KeyValueDictionary, MediaDatabase, SkippedEntry, SkippedManifest, validate_against_contract(), _load(), test_fixtures_pass_json_schemas_and_pydantic_models() (+3 more)

### Community 11 - "Target Files to Create/Modify"
Cohesion: 0.17
Nodes (12): 11. `cli/README.md` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 5. `cli/src/photosphere/config.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify), 8. `cli/src/photosphere/storage/checkpoint.py` (Modify) (+4 more)

### Community 13 - "test_bootstrap.py"
Cohesion: 0.11
Nodes (17): _FakeSession, _sample_config(), _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), test_fast_path_prints_existing_config_without_network(), test_google_rest_client_overrides_adc_quota_project_and_retries_propagation(), test_init_backup_upload_and_remote_recovery_flow(), run() (+9 more)

### Community 14 - "filters.ts"
Cohesion: 0.40
Nodes (9): firstString(), hasActiveFilterKeys(), optionalNonNegativeInt(), optionalNumber(), parseFiltersFromQuery(), parseSearchField(), queryHasFilterParams(), serializeFiltersToQuery() (+1 more)

### Community 16 - "MediaAnnotation"
Cohesion: 0.10
Nodes (13): analyze_with_retry(), empty_device_cache(), format_hf_load_hint(), MediaAnnotation, test_analyze_with_retry_and_release(), analyze(), test_analyze_with_retry_prefers_analyze_image_when_supported(), analyze() (+5 more)

### Community 17 - "test_moondream2.py"
Cohesion: 0.12
Nodes (6): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure()

### Community 18 - "SearchFilterBar.vue"
Cohesion: 0.07
Nodes (29): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+21 more)

### Community 19 - "usePhotosphereApi.ts"
Cohesion: 0.11
Nodes (25): Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), UseMediaLightboxOptions, API_ENDPOINTS, BasemapStyle, DATE_ONLY_REGEX, HeatmapDataMode, HeatmapPointTuple (+17 more)

### Community 20 - ".from_mapping"
Cohesion: 0.13
Nodes (8): 10. `cli/tests/media/test_video.py` (Modify), 11. `cli/tests/test_main.py` (Modify), 3. `cli/src/photosphere/ai/translator.py` (Modify), 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 6. `cli/tests/<pkg>/__init__.py` (Create — 7 files), 9. `cli/tests/ai/test_translator.py` (Modify), Target Files to Create/Modify, [MODIFY] [translator.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/ai/translator.py)

### Community 21 - "PerceptualHashIndex"
Cohesion: 0.12
Nodes (14): _decode_hash_bits(), find_similar_annotated_record(), hamming_distance_percentage(), PerceptualHashIndex, _similarity_from_decoded(), test_find_similar_annotated_record_predecoded_and_malformed_candidates(), test_hamming_and_find_similar_share_similarity_behavior(), test_hamming_distance_percentage_hex_binary_and_edge_cases() (+6 more)

### Community 22 - "ingest.py"
Cohesion: 0.09
Nodes (15): KeyValueStore, MediaMetadata, _build_record_from_checkpoint(), _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, truncate_label() (+7 more)

### Community 23 - "Target Files to Create/Modify"
Cohesion: 0.06
Nodes (45): 4. `ssr/server/utils/photosphere-config.ts` (Modify), 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 18. `./ssr/server/utils/photosphere-config.ts` (Create), 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 1. `./contracts/photosphere_config.schema.json` (Create) (+37 more)

### Community 24 - "albums/index.vue"
Cohesion: 0.08
Nodes (22): albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName, editorError, editorMode (+14 more)

### Community 25 - "command.py"
Cohesion: 0.11
Nodes (14): _build_options(), init_command(), _parse_emails(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir(), BootstrapConfigError, load_and_validate_config() (+6 more)

### Community 26 - "models.py"
Cohesion: 0.12
Nodes (8): AuthConfig, build_config_metadata(), ConfigMetadata, FirebaseConfig, GcpConfig, PipelineConfig, StorageConfig, 7. `./scripts/init/models.py` (Create)

### Community 28 - "auth.service.ts"
Cohesion: 0.13
Nodes (21): firebase-admin, pino, authenticateApiRequest(), createMediaSessionCookieValue(), diskSecretCache, extractBearerToken(), extractCookieValue(), FALLBACK_SESSION_SECRET (+13 more)

### Community 29 - "Moondream2Provider"
Cohesion: 0.10
Nodes (12): Moondream2Provider, AIInferenceError, AINotConfiguredError, load_optional_ai_provider(), resolve_dtype(), RemoteMoondreamProvider, load_capped_rgb_image(), analyze() (+4 more)

### Community 30 - "request-parsers.ts"
Cohesion: 0.21
Nodes (18): h3, SearchSuggestionItem, assertAdminUser(), getLanguageDictionaries(), getMediaDatabase(), normalizeLanguageCode(), getRuntimeDatabaseNames(), loadFilterDependencies() (+10 more)

### Community 31 - "main.py"
Cohesion: 0.09
Nodes (25): _ai_runtime_options(), annotate(), _build_ai_overrides(), _build_gcs_client(), doctor(), ingest(), _inspect_cached_models(), prefetch_models() (+17 more)

### Community 32 - "[albumName].vue"
Cohesion: 0.05
Nodes (37): lucide-vue-next, emit, iconComponent, iconMap, props, emit, emit, emit (+29 more)

### Community 33 - "dependencies"
Cohesion: 0.11
Nodes (18): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+10 more)

### Community 34 - "rest_client.py"
Cohesion: 0.11
Nodes (3): GoogleRestClient, _parse_error_details(), RestApiError

### Community 35 - "StorageSyncError"
Cohesion: 0.09
Nodes (16): BucketClassError, GCSStorageClient, StorageConflictError, StorageSyncError, 1. `cli/src/photosphere/storage/gcs_client.py` (Modify), 1. GCS Precondition Conflict Handling (`cli/src/photosphere/storage/gcs_client.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 7. `cli/tests/storage/test_gcs_client.py` (Modify) (+8 more)

### Community 36 - "MediaLightbox.vue"
Cohesion: 0.12
Nodes (17): emit, emit, formattedDate, onKeyDown(), props, showInfo, emit, groupedByDate (+9 more)

### Community 37 - "useMapSettings.ts"
Cohesion: 0.18
Nodes (18): 21. `./ssr/test/app/use-map-settings.test.ts` (Create), clamp(), computeDynamicHeatOptions(), computeInspectRadiusKm(), DEFAULT_WORLD_HEATMAP_SETTINGS, HEATMAP_SETTINGS_UPDATED_EVENT, parseClampedNumber(), readMapSettingsFromStorage() (+10 more)

### Community 38 - "FakeBlob"
Cohesion: 0.15
Nodes (3): FakeBlob, FakeBucket, FakeClient

### Community 39 - "albums.schema.json"
Cohesion: 0.12
Nodes (17): description, items, type, $id, items, additionalProperties, pattern, properties (+9 more)

### Community 40 - "Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap"
Cohesion: 0.05
Nodes (38): Additional Resources, Alternative A: Client-Side `fetch()` + `URL.createObjectURL()` for Authenticated Media, Alternative B: Switching `media_bucket` from `ARCHIVE` to `STANDARD` GCS Storage Class, Alternative C: Client-Measured Justified-Row Masonry Grid, Alternative D: Porting v2's `hashList` / `excludeHashList` Query Params and Precision-5 Geohash Filter, Alternative E: Single Monolithic Design Document, Alternatives Considered, Critical User Journeys (CUJs) (+30 more)

### Community 41 - "Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`"
Cohesion: 0.07
Nodes (27): 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 15. `./cli/src/photosphere/main.py` (Modify), 17. `./cli/tests/test_ingest_pipeline.py` (Modify), 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 3. REST API Provisioning Sequence & Interactive Console Fallback, 4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary, Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs (+19 more)

### Community 42 - "video.py"
Cohesion: 0.11
Nodes (15): MediaDecodeError, _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _extract_first_frame_jpeg(), _extract_video_metadata(), _first_frame_from_container(), _metadata_from_container() (+7 more)

### Community 43 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 44 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 45 - "progress.py"
Cohesion: 0.11
Nodes (7): tqdm_logger_factory(), _factory(), tqdm_progress(), TqdmPrintLogger, test_tqdm_print_logger_writes_via_tqdm(), test_tqdm_progress_respects_enabled_flag(), test_translator_progress_tracks_only_missing_entries()

### Community 46 - "media-cache.service.ts"
Cohesion: 0.11
Nodes (32): applyCommonMediaHeaders(), CacheDirState, cacheStateByDir, evictIfNeeded(), EXTENSION_MIME_MAP, getCacheState(), hydrationSingleFlight, inferMediaContentType() (+24 more)

### Community 47 - "Photosphere"
Cohesion: 0.22
Nodes (7): Photosphere, Prerequisites, Run the CLI via Docker, Run the Web App via Docker, Table of Contents, Troubleshooting, Using Docker (Last-Resort Alternative)

### Community 48 - "memories.vue"
Cohesion: 0.11
Nodes (17): emit, emit, localError, newAlbumName, props, submitNewAlbum(), useAlbumPicker(), activeMonthDay (+9 more)

### Community 49 - "config.py"
Cohesion: 0.08
Nodes (13): ConfigFileError, default_models_dir(), _extract_settings_from_json(), normalize_profile_name(), _PhotosphereJsonSource, profile_display_name(), profile_root_dir(), resolve_photosphere_config_path() (+5 more)

### Community 50 - "composables-and-shared.test.ts"
Cohesion: 0.07
Nodes (36): Phase 4 — Writable Albums (`/albums`, `/albums/[albumName]`), Shared Contracts & State Boundaries, firebase, pinia, vue, authStore, { initialized, isAuthenticated }, route (+28 more)

### Community 51 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 52 - "Detailed Implementation"
Cohesion: 0.16
Nodes (11): _build_storage_client(), resolve_credentials_source(), Alternatives Considered, Architecture Overview, Detailed Implementation, Goals, Host-Native CLI Packaging and Cross-Platform Distribution, Non-Goals (+3 more)

### Community 53 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 55 - "cli"
Cohesion: 0.19
Nodes (9): cli(), _configure_logging(), _is_interactive_tty(), test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_translate_and_verify_db_catch_storage_sync_error(), test_verify_db_uses_load_remote_kv_store_and_handles_conflict() (+1 more)

### Community 56 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 57 - "kv_dictionary.schema.json"
Cohesion: 0.18
Nodes (10): additionalProperties, minLength, type, description, $id, propertyNames, pattern, $schema (+2 more)

### Community 58 - "pipeline"
Cohesion: 0.18
Nodes (11): minLength, type, additionalProperties, properties, required, type, default_lang, pipeline (+3 more)

### Community 59 - "test_translator.py"
Cohesion: 0.22
Nodes (4): test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_from_mapping_and_load_file(), test_translate_text_cleans_meta_notes(), test_translator_offline_flag_and_error_wrapping()

### Community 61 - "translator.py"
Cohesion: 0.08
Nodes (17): moondream2_snapshot_dir(), moondream2_tokenizer_snapshot_dir(), normalize_caption(), normalize_tags(), parse_tags_response(), configure_hf_cache_env(), resolve_device(), _normalize_whitespace() (+9 more)

### Community 62 - "Path"
Cohesion: 0.25
Nodes (3): cli_settings(), create_sample_mp4(), fake_translator()

### Community 63 - "media_database.schema.json"
Cohesion: 0.20
Nodes (9): additionalProperties, $ref, description, $id, propertyNames, pattern, $schema, title (+1 more)

### Community 64 - "11. `./ssr/app/types/leaflet-heat.d.ts` (Create)"
Cohesion: 0.29
Nodes (6): 11. `./ssr/app/types/leaflet-heat.d.ts` (Create), leaflet, HeatLatLngTuple, HeatLayer, HeatMapOptions, leaflet

### Community 65 - "scripts"
Cohesion: 0.20
Nodes (10): scripts, build, dev, format, format:fix, generate, postinstall, preview (+2 more)

### Community 66 - "Marble Bust of Victor Hugo (S.00464)"
Cohesion: 0.25
Nodes (8): Auguste Rodin, Expressive Open-Mouthed Face, Musée Rodin, Paris, The Tempest (Rodin S.01092), Victor Hugo, Marble Bust of Victor Hugo (S.00464), White Marble, White Marble Sculpture

### Community 67 - "properties"
Cohesion: 0.22
Nodes (9): type, pattern, type, properties, geohash, hash, source_bucket_uri, pattern (+1 more)

### Community 68 - "test_ingest_caches_provider_uses_source_path_and_handles_retry_fallback"
Cohesion: 0.25
Nodes (3): test_ingest_caches_provider_uses_source_path_and_handles_retry_fallback(), test_ingest_skips_thumbnails_on_duplicates_and_batches_kv_flushes(), analyze_image()

### Community 69 - "Azov (151)"
Cohesion: 0.25
Nodes (7): Azov (151), Coastal Cityscape, Forward Gun Turret, Hull Number 151, Mast Radome, Project 775M, Russian Navy Ensign

### Community 70 - "CLI Refactor Follow-ups (Post-Review Hardening)"
Cohesion: 0.20
Nodes (9): CLI Refactor Follow-ups (Post-Review Hardening), Detailed Implementation Plan, Goals, Non-Functional Requirements, Non-Goals, Open Questions, Overview, The Problem (+1 more)

### Community 71 - "CheckpointEntry"
Cohesion: 0.23
Nodes (5): CheckpointEntry, test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears(), Non-Goals

### Community 72 - "photosphere_config.schema.json"
Cohesion: 0.25
Nodes (7): additionalProperties, description, $id, required, $schema, title, type

### Community 73 - "auth"
Cohesion: 0.14
Nodes (14): pattern, type, items, minItems, type, additionalProperties, properties, required (+6 more)

### Community 74 - "Hawker Hurricane R4118"
Cohesion: 0.25
Nodes (7): Fuselage Code UP-W, Hawker Hurricane R4118, RAF Fin Flash, RAF Roundel, Fixed Tailwheel, Three-Blade Propeller, Ventral Radiator

### Community 75 - "gcp"
Cohesion: 0.18
Nodes (11): additionalProperties, properties, required, type, minLength, type, minLength, type (+3 more)

### Community 76 - "CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits"
Cohesion: 0.12
Nodes (15): Alternative A: Separate `photosphere organize` Command for Local Dry-Run, Alternative B: Keep `routing_mode` in `photosphere.config.json` and `PHOTOSPHERE_ROUTING_MODE`, Alternative C: Keep `routing_mode` Optional/Deprecated in `contracts/photosphere_config.schema.json`, Alternative D: Auto-Rename Colliding Keys with a SHA-1 Suffix or Abort the Batch, Alternatives Considered, CLI-Only `--routing-mode`, Non-Destructive `--dry-run`, and Periodic GCS Commits, Critical User Journeys (CUJs), CUJ 1: Previewing a Chronological Upload with `--dry-run` (+7 more)

### Community 77 - "Avaceratops"
Cohesion: 0.33
Nodes (5): Avaceratops, Beak and Brow Horns, Ceratopsian Dinosaur, Solid Neck Frill, Spotted Green and Ochre Skin

### Community 78 - "Charioteer of Delphi (Aurige de Delphes)"
Cohesion: 0.33
Nodes (5): Bronze Reins, Ancient Greek Bronze Sculpture, Charioteer of Delphi (Aurige de Delphes), Delphi Archaeological Museum, Greece, Long Pleated Tunic (Xystis)

### Community 79 - "Target Files to Create/Modify"
Cohesion: 0.17
Nodes (12): 12. `./ssr/app/composables/useMapSettings.ts` (Create), 13. [`./ssr/app/composables/useGalleryFilters.ts`](../../ssr/app/composables/useGalleryFilters.ts) (Modify), 14. [`./ssr/app/composables/usePhotosphereApi.ts`](../../ssr/app/composables/usePhotosphereApi.ts) (Modify), 16. [`./ssr/app/pages/settings.vue`](../../ssr/app/pages/settings.vue) (Modify), 17. `./ssr/app/components/organisms/MapInspectDrawer.vue` (Create), 18. `./ssr/app/pages/map.vue` (Create), 19. [`./ssr/app/components/organisms/AppShell.vue`](../../ssr/app/components/organisms/AppShell.vue) (Modify), 1. [`./ssr/package.json`](../../ssr/package.json) (Modify) (+4 more)

### Community 80 - "Technical Plan (Architecture)"
Cohesion: 0.33
Nodes (6): 1. Monorepo Boundaries & Root `Makefile`, 2. End-to-End Architecture & Data Flow, 3. Shared Data Contracts (`contracts/`) & Dual-Bucket Layout, 5. Nuxt SSR Application Design (`ssr/`), 6. Disposable Migration Script (`scripts/migrate_v2_to_v3.py`) & Cloud Infra (`infra/`), Technical Plan (Architecture)

### Community 81 - "devDependencies"
Cohesion: 0.20
Nodes (10): devDependencies, @nuxt/kit, @pinia/nuxt, pino-pretty, prettier, @types/leaflet, typescript, vitest (+2 more)

### Community 82 - ".prettierrc.json"
Cohesion: 0.33
Nodes (5): printWidth, semi, singleQuote, tabWidth, trailingComma

### Community 83 - "Agate de l'Esterel"
Cohesion: 0.40
Nodes (5): Black Background, Translucent Chalcedony Banding, Agate de l'Esterel, Reddish-Orange Banding, Agate de l'Esterel Specimen

### Community 84 - "Fallen Autumn Maple Leaves"
Cohesion: 0.70
Nodes (4): Fallen Autumn Maple Leaves, Autumn Forest Floor, Moss-covered Tree Branch, Japanese Squirrel (Sciurus lis)

### Community 85 - "Baska Voda Mountain Image"
Cohesion: 0.40
Nodes (5): Baška Voda, Croatia, Clear Blue Sky, Pine Forest Foreground, Baska Voda Mountain Image, Rocky Limestone Mountain Peak

### Community 86 - "MediaRecord"
Cohesion: 0.40
Nodes (5): $defs, MediaRecord, additionalProperties, required, type

### Community 87 - "items"
Cohesion: 0.40
Nodes (5): minimum, type, items, type, label_indexes

### Community 88 - "Sand Lizard (Lacerta agilis)"
Cohesion: 0.40
Nodes (4): Dorsal Spotted Scales, Dry Leaves and Twigs, Moss-covered Log, Sand Lizard (Lacerta agilis)

### Community 89 - "Red-knobbed Starfish (Protoreaster linckii)"
Cohesion: 0.40
Nodes (4): Live Rock and Coral Substrate, Marine Aquarium Habitat, Red-knobbed Starfish (Protoreaster linckii), Sandy Substrate

### Community 90 - "tsconfig.json"
Cohesion: 0.40
Nodes (4): ./.nuxt/tsconfig.json, compilerOptions, strict, extends

### Community 91 - "Afrovenator abakensis"
Cohesion: 0.50
Nodes (3): Afrovenator abakensis, Paleoart Illustration, Theropod Dinosaur

### Community 92 - "latitude"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, latitude

### Community 93 - "longitude"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, longitude

### Community 94 - "Technical Plan (Architecture)"
Cohesion: 0.22
Nodes (9): 1. High-Level System Architecture & Data Flow, 2. In-Memory Spatial Indexing & Two-Tier Aggregation, 4. Frontend Map Engine, Click-to-Inspect & Component Hierarchy, 5. Settings Persistence & Theme Synchronization (`useMapSettings.ts` & `MapSettingsCard.vue`), Antimeridian & `worldCopyJump` Viewport Bounds Normalization, Click-to-Inspect Area & Non-Modal `MapInspectDrawer.vue`, SSR-Safe Leaflet & `Leaflet.heat` Initialization (`ssr/app/pages/map.vue`), Technical Plan (Architecture) (+1 more)

### Community 95 - "Russet Potato Cultivar"
Cohesion: 0.83
Nodes (4): Cut Potato Cross Section, Potato Sprouts, Russet Potato Cultivar, Russet Potato Cultivar With Sprouts Image

### Community 96 - "M. Nonius Balbus Equestrian Statue"
Cohesion: 0.67
Nodes (4): Marble Horse, M. Nonius Balbus Equestrian Statue, MANN (Museo Archeologico Nazionale di Napoli), Marcus Nonius Balbus

### Community 97 - "Nipponosaurus"
Cohesion: 0.50
Nodes (3): Hadrosaurid Dinosaur, Nipponosaurus, Yellow-Brown Striped Coloration

### Community 98 - "World Map Heatmap & Spatial Inspector"
Cohesion: 0.17
Nodes (11): Critical User Journeys (CUJs), CUJ 1: Global-to-Street Heatmap Exploration with Active Filters, CUJ 2: Click-to-Inspect Area, Pin on Map, and Full-Screen Lightbox Preview, CUJ 3: Configuring Map Preferences and Synchronizing Basemap Theme, Detailed Implementation Plan, Goals, Non-Goals, Open Questions (+3 more)

### Community 99 - "_FakeResponse"
Cohesion: 0.18
Nodes (6): _FakeResponse, _FakeRestRouter, _handler(), __init__(), _propagation_handler(), _handler()

### Community 100 - "average_hash"
Cohesion: 0.67
Nodes (3): minLength, type, average_hash

### Community 101 - "caption_index"
Cohesion: 0.67
Nodes (3): minimum, type, caption_index

### Community 102 - "created_at"
Cohesion: 0.67
Nodes (3): minLength, type, created_at

### Community 103 - "created_at_timestamp"
Cohesion: 0.67
Nodes (3): minimum, type, created_at_timestamp

### Community 104 - "file_type"
Cohesion: 0.67
Nodes (3): enum, type, file_type

### Community 105 - "thumbnail_bucket_uri"
Cohesion: 0.67
Nodes (3): thumbnail_bucket_uri, pattern, type

### Community 106 - "albums-cache.ts"
Cohesion: 0.17
Nodes (20): ServeMediaInput, AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), findAlbumIndexByName(), getAlbums() (+12 more)

### Community 107 - "MediaRecord"
Cohesion: 0.08
Nodes (17): MediaRecord, AnnotatePipeline, AnnotateSummary, _needs_annotation(), _parse_gs_uri(), commit_media_and_english_dbs(), load_remote_media_db(), sync_target_language_dictionaries() (+9 more)

### Community 108 - "Photosphere V3 App Icon / Logo (gif.gif)"
Cohesion: 0.67
Nodes (3): Camera Lens / Sphere Motif, Photosphere V3 App Icon / Logo (gif.gif), V3 Version Badge

### Community 113 - "properties"
Cohesion: 0.20
Nodes (10): minLength, type, minLength, type, properties, cli_version, hostname, updated_at (+2 more)

### Community 114 - "Common Workflows"
Cohesion: 0.50
Nodes (4): Common Workflows, Fast Upload Now, AI Tag Later, Fully Offline AI & Translation, Using a Remote AI Server

### Community 115 - "Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture"
Cohesion: 0.22
Nodes (9): Additional Resources, Future Improvements, Goals, Non-Functional Requirements, Non-Goals, Open Questions, Overview, Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture (+1 more)

### Community 126 - "location-proxy.service.ts"
Cohesion: 0.18
Nodes (11): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), withRateLimitMutex, AsyncMutex (+3 more)

### Community 127 - "Commands Reference"
Cohesion: 0.33
Nodes (6): Commands Reference, `photosphere doctor` & `photosphere version`, `photosphere ingest <INPUT_DIR>`, `photosphere init`, `photosphere translate`, `photosphere verify-db`

### Community 128 - "Non-Functional Requirements"
Cohesion: 0.67
Nodes (3): Additional Resources, Future Improvements, Non-Functional Requirements

### Community 129 - "Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)"
Cohesion: 0.13
Nodes (14): Critical User Journeys (CUJs), CUJ 1: Fast Local Offline Ingest on macOS Metal (Apple M2 Pro), CUJ 2: Cross-Platform Local & Remote Parity, CUJ 3: Re-Running or Inspecting Latency Breakdown, Detailed Implementation Plan, Goals, Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch), Open Questions (+6 more)

### Community 132 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Concurrent `ThreadPoolExecutor` for `caption()` and `query()` on MPS (`photosphere-v2` Pattern), Alternative B: Single Combined JSON Prompt (Caption + Tags in One `query()` Call), Alternative C: OS-Specific Runtimes (MLX, CoreML, llama.cpp/GGUF, ONNX) or `torch.compile` on MPS, Alternative D: Reusing `280px` JPEG Thumbnails as AI Input (`photosphere-v2` Pattern), Alternative E: `PIL.Image.draft()` Fast JPEG Decode, Alternative F: BK-Tree or LSH Index for Perceptual Deduplication, Alternative G: Separate `ai_max_image_size` Defaults for Local (`378px`) vs. Remote (`1024px`), Alternatives Considered

### Community 133 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Retaining Protobuf (`photosphere_database_cloud.pb`), Alternative B: Keeping TinyDB (`{"_default": {"1": ...}}`) or Permanent Migration Logic Inside `cli/`, Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling, Alternative D: Moving `thumbnails/` from Archive GCS to Standard GCS, Alternative E: Switching SSR to GCS IAM V4 Signed URLs Instead of Firebase Token Proxy, Alternative F: Keying `photosphere_database_cloud.json` on `average_hash` and Auto-Skipping Visual Collisions, Alternative G: Evolving `../photosphere-v2` In Place Instead of Greenfield `photosphere-v3`, Alternatives Considered

### Community 134 - ".created_at_timestamp"
Cohesion: 0.33
Nodes (4): 4. `./contracts/media_database.schema.json`, `./contracts/kv_dictionary.schema.json`, `./contracts/albums.schema.json` & `./contracts/fixtures/*.json` (Create), 3. API Contracts, Extended `GET /api/files` (`ssr/server/api/files/index.get.ts` & `ssr/server/utils/file-filters.ts`), `GET /api/map/heatmap` (`ssr/server/api/map/heatmap.get.ts`)

### Community 136 - "Target Files to Create/Modify"
Cohesion: 0.18
Nodes (11): 10. `./ssr/` Package Config, Env & Container (Create), 11. `./ssr/server/` API, Auth, Dual-Bucket Proxy & Cache Modules (Create), 12. `./ssr/app/` & `./ssr/test/` Frontend Pages, Composables & Tests (Create), 1. `./Makefile` (Create), 2. `./.gitignore` & `./docker-compose.yml` (Create), 3. `./README.md` (Modify), 5. `./infra/firebase.json`, `./infra/storage.rules`, `./infra/cors.json` & `./infra/README.md` (Create), 6. `./scripts/migrate_v2_to_v3.py` & `./scripts/test_migrate_v2_to_v3.py` (Create — Disposable) (+3 more)

### Community 137 - ".geohash"
Cohesion: 0.33
Nodes (4): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 6. `./ssr/server/utils/map-aggregation.ts` (Create), The Problem

### Community 138 - "Quick Start"
Cohesion: 0.33
Nodes (6): 1. Install the CLI, 2. Set Up Your Cloud Project, 3. Verify Your Setup, 4. Upload Your First Photos & Videos, 5. Open the Web App, Quick Start

### Community 139 - "Using the Web App"
Cohesion: 0.33
Nodes (6): Albums, Media Viewer (Lightbox), Memories, Photos & Search, Settings & Admin Refresh, Using the Web App

### Community 140 - "MediaTile.vue"
Cohesion: 0.33
Nodes (7): cancelLongPress(), emit, imgFailed, onMainClick(), onPointerDown(), onPointerMove(), props

### Community 141 - "contracts"
Cohesion: 0.40
Nodes (4): contracts, Invariants, Package Boundary & Ownership, Verification

### Community 142 - "Critical User Journeys (CUJs)"
Cohesion: 0.40
Nodes (5): Critical User Journeys (CUJs), CUJ 1: Unified Root Makefile Development & Verification, CUJ 2: Local Media Ingestion, Deduplication & Dual-Bucket Sync via CLI, CUJ 3: One-Time Disposable v2-to-v3 Database Migration, CUJ 4: Authenticated SSR Browsing, Search & Album Updates

### Community 144 - "image.py"
Cohesion: 0.12
Nodes (12): create_jpeg_thumbnail_from_pil(), _extract_exif_metadata(), _extract_gps_pair(), ImageProcessor, _parse_exif_datetime(), FileType, create_sample_rgba_png(), test_exif_datetime_and_gps_parsers() (+4 more)

### Community 145 - "infra"
Cohesion: 0.50
Nodes (3): infra, Package Boundary & Ownership, Provisioning Workflow

### Community 146 - "Configuration, Cache & Environment Variables"
Cohesion: 0.40
Nodes (5): Configuration, Cache & Environment Variables, Shared vs. Profile-Scoped Directories (`~/.photosphere/`), Useful Environment Variables, Where Photosphere Looks for Google Cloud Credentials, Where Photosphere Looks for `photosphere.config.json`

### Community 147 - "Photosphere v3 SSR Webapp"
Cohesion: 0.50
Nodes (3): Architecture, Commands, Photosphere v3 SSR Webapp

### Community 157 - "MapSettingsCard.vue"
Cohesion: 0.18
Nodes (6): draft, handleReset(), handleSave(), { settings, saveMapSettings, resetMapSettings }, showToast(), toastMessage

### Community 159 - "Verification Plan"
Cohesion: 0.67
Nodes (3): Automated Tests, Manual Verification, Verification Plan

### Community 161 - "Proposed Changes (4 Incremental Phases)"
Cohesion: 0.29
Nodes (7): [DELETE] Legacy flat test files, [NEW] 1:1 Mirrored test modules (keeping `conftest.py`, `test_config.py`, `test_main.py`, `test_progress.py` at `cli/tests/` root), [NEW] [common.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/pipeline/common.py), Phase 1: DRY Pipeline & Database Sync Layer (`src/photosphere/pipeline/`), Phase 2: Algorithmic & Media Processing Optimizations (`src/photosphere/ai/`, `dedup/`, `media/`), Phase 4: 1:1 Mirrored Test Suite (`cli/tests/`), Proposed Changes (4 Incremental Phases)

### Community 163 - "Alternatives Considered"
Cohesion: 0.40
Nodes (5): Alternative A: Standalone Vanilla JavaScript Modules (`map-heatmap.js` & `map-settings.js`), Alternative B: Embedded In-Memory SQLite Database (`better-sqlite3` / `sql.js`), Alternative C: Unbounded `raw` Coordinate Mode at All Zoom Levels, Alternative D: Single Geohash Prefix Filtering for Click-to-Inspect (`geohash.startsWith(clickedPrefix)`), Alternatives Considered

## Knowledge Gaps
- **625 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+620 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1105 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `base.py`, `.created_at_timestamp`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `annotate.py`, `database.py`, `usePhotosphereApi.ts`, `PerceptualHashIndex`, `ingest.py`, `test_annotate.py`?**
  _High betweenness centrality (0.198) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `usePhotosphereApi.ts` to `memories.vue`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `composables-and-shared.test.ts`, `MediaRecord`?**
  _High betweenness centrality (0.151) - this node is a cross-community bridge._
- **Why does `4. Consumer Integration, Fail-Fast Enforcement & Test-Only Emulator Boundary` connect `Portable GCP/Firebase Bootstrap (`scripts/init/`) & Unified `photosphere.config.json`` to `media-cache.service.ts`, `cli`, `Target Files to Create/Modify`, `PhotosphereSettings`, `main.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 39 inferred relationships involving `PhotosphereSettings` (e.g. with `_build_gcs_client()` and `doctor()`) actually correct?**
  _`PhotosphereSettings` has 39 INFERRED edges - model-reasoned connections that need verification._
- **Are the 24 inferred relationships involving `KeyValueStore` (e.g. with `Package Boundary & Ownership` and `KeyValueDictionary`) actually correct?**
  _`KeyValueStore` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `IngestPipeline` (e.g. with `ingest()` and `AIProvider`) actually correct?**
  _`IngestPipeline` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 19 inferred relationships involving `MediaRecord` (e.g. with `find_similar_annotated_record()` and `PerceptualHashIndex`) actually correct?**
  _`MediaRecord` has 19 INFERRED edges - model-reasoned connections that need verification._