# Graph Report - photosphere-v3  (2026-11-28)

## Corpus Check
- 222 files · ~2,326,441 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 16 file(s) not represented in the graph (top: (none) 7, .example 2, .toml 2)

## Summary
- 2430 nodes · 5474 edges · 157 communities (129 shown, 28 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 750 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c9d1d7a6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- create_sample_jpeg
- file-database-cache.ts
- image.py
- map.vue
- MediaAnnotation
- test_video.py
- nuxt-imports-stub.ts
- settings.vue
- remote.py
- ingest.py
- database.py
- package.json
- BootstrapProvisioner
- test_bootstrap.py
- composables-and-shared.test.ts
- gcs_client.py
- protocol.py
- test_moondream2.py
- SearchFilterBar.vue
- usePhotosphereApi.ts
- KeyValueStore
- MediaRecord
- IngestPipeline
- Target Files to Create/Modify
- albums/index.vue
- command.py
- models.py
- CheckpointStore
- auth.service.ts
- AINotConfiguredError
- request-parsers.ts
- ingest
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
- typing
- media-cache.service.ts
- Photosphere
- Moondream2Provider
- PhotosphereSettings
- usePhotosphereApi
- properties
- Component Changes
- properties
- pathlib
- test_main.py
- Photosphere v3 SSR — Frontend Design System & Organism Component Architecture
- kv_dictionary.schema.json
- pipeline
- translator.py
- test_database.py
- photosphere/ai/__init__.py
- test_gcs_upload_errors_wrap_in_storage_sync_error
- media_database.schema.json
- 11. `./ssr/app/types/leaflet-heat.d.ts` (Create)
- scripts
- Marble Bust of Victor Hugo (S.00464)
- properties
- .created_at_timestamp
- Azov (151)
- CLI Refactor Follow-ups (Post-Review Hardening)
- test_checkpoint.py
- photosphere_config.schema.json
- auth
- Hawker Hurricane R4118
- gcp
- Target Files to Create/Modify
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
- main.py
- average_hash
- caption_index
- created_at
- created_at_timestamp
- file_type
- thumbnail_bucket_uri
- albums-cache.ts
- h3.d.ts
- Photosphere V3 App Icon / Logo (gif.gif)
- SkippedManager
- properties
- Common Workflows
- Photosphere v3 Monorepo Scaffolding & Dual-Bucket JSON Architecture
- Photosphere V3
- photosphere_v3_icon.svg
- leaflet-heat.d.ts
- Commands Reference
- CheckpointEntry
- Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)
- photosphere
- pnpm-workspace.yaml allowBuilds
- Alternatives Considered
- Alternatives Considered
- CheckpointModeMismatchError
- Target Files to Create/Modify
- VideoProcessor
- Quick Start
- Using the Web App
- MediaTile.vue
- contracts
- Critical User Journeys (CUJs)
- conftest.py
- .geohash
- infra
- Configuration, Cache & Environment Variables
- Photosphere v3 SSR Webapp
- 2026-11-15_DRIFT_REPORT.md
- Docker Compose Services (fake-gcs-server, init, cli, ssr)
- PhotosphereConfig
- EasyNMTTranslator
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
- `The Problem` --references--> `KeyValueStore`  [INFERRED]
  docs/designs/photosphere-v3-scaffolding.md → cli/src/photosphere/ai/translator.py
- `The Problem` --references--> `_PhotosphereJsonSource`  [INFERRED]
  docs/designs/host-native-cli-packaging.md → cli/src/photosphere/config.py

## Import Cycles
- None detected.

## Communities (157 total, 28 thin omitted)

### Community 0 - "create_sample_jpeg"
Cohesion: 0.13
Nodes (16): create_sample_jpeg(), FakeAIProvider, make_gcs(), test_end_to_end_ingest_no_ai_then_annotate_then_verify_db(), test_annotate_pipeline_backfills_only_unannotated_records(), test_chronological_routing_prefixes_dated_media_with_result(), test_dry_run_is_read_only_and_previews_keys_and_collisions(), test_dry_run_preview_ai_populates_planned_upload_labels_and_caption() (+8 more)

### Community 1 - "file-database-cache.ts"
Cohesion: 0.05
Nodes (51): 20. `./ssr/test/server/map-heatmap.test.ts` (Create), 2. [`./ssr/server/types/cache/index.ts`](../../ssr/server/types/cache/index.ts) (Modify), 4. [`./ssr/server/utils/file-database-cache.ts`](../../ssr/server/utils/file-database-cache.ts) (Modify), 5. [`./ssr/server/utils/file-filters.ts`](../../ssr/server/utils/file-filters.ts) (Modify), GeohashClusterBucket, LanguageDictionaries, MediaDatabaseSnapshot, buildDerivedMediaIndexes() (+43 more)

### Community 2 - "image.py"
Cohesion: 0.17
Nodes (8): dms_to_decimal(), encode_geohash(), _narrow_interval(), _extract_exif_metadata(), _extract_gps_pair(), _parse_exif_datetime(), test_gps_dms_to_decimal_and_geohash(), test_exif_datetime_and_gps_parsers()

### Community 3 - "map.vue"
Cohesion: 0.06
Nodes (38): leaflet, leaflet.heat, {
  activeItem,
  activeDetail,
  detailLoading,
  hasPrev,
  hasNext,
  openLightbox,
  closeLightbox,
  prevItem,
  nextItem,
}, applyBasemap(), applyHeatLayerOptions(), authStore, buildEsriBasemapLayer(), { canEditAlbums, isAuthenticated } (+30 more)

### Community 4 - "MediaAnnotation"
Cohesion: 0.16
Nodes (9): AIInferenceError, analyze_with_retry(), MediaAnnotation, test_analyze_with_retry_and_release(), analyze(), test_analyze_with_retry_prefers_analyze_image_when_supported(), analyze(), analyze_image() (+1 more)

### Community 5 - "test_video.py"
Cohesion: 0.19
Nodes (5): test_video_processor_handles_narrowed_metadata_and_frame_errors(), test_video_processor_propagates_unexpected_exceptions(), test_video_processor_raises_media_decode_error_on_corrupt_container(), test_video_processor_scales_first_frame_identically_to_images(), test_video_processor_supports_avi_and_mpg()

### Community 6 - "nuxt-imports-stub.ts"
Cohesion: 0.08
Nodes (25): Snapshot Index Extensions (`ssr/server/utils/file-database-cache.ts` & `ssr/server/utils/geohash.ts`), vitest, attachRequestLogger(), searchNominatimLocations(), resetMediaLruCacheForTests(), invalidateAlbumsCache(), invalidateFileDatabaseCache(), validateMediaDatabasePayload() (+17 more)

### Community 7 - "settings.vue"
Cohesion: 0.04
Nodes (59): class-variance-authority, clsx, lucide-vue-next, reka-ui, tailwind-merge, emit, emit, emit (+51 more)

### Community 8 - "remote.py"
Cohesion: 0.10
Nodes (6): _FakeResponse, test_remote_provider_adds_moondream_auth_for_official_host(), fake_urlopen(), test_remote_provider_auth_and_transient_errors(), test_remote_provider_sends_x_api_key_and_normalizes(), fake_urlopen()

### Community 9 - "ingest.py"
Cohesion: 0.08
Nodes (16): release_ai_provider(), AnnotatePipeline, AnnotateSummary, _needs_annotation(), _parse_gs_uri(), commit_media_and_english_dbs(), create_ai_provider(), load_remote_kv_store() (+8 more)

### Community 10 - "database.py"
Cohesion: 0.12
Nodes (9): AlbumRecord, FileType, KeyValueDictionary, MediaDatabase, SkippedEntry, SkippedManifest, validate_against_contract(), test_models_reject_mismatched_key_or_invalid_dictionary_index() (+1 more)

### Community 11 - "package.json"
Cohesion: 0.13
Nodes (14): nuxt, @nuxt/kit, @pinia/nuxt, pino-pretty, prettier, tailwindcss, @types/leaflet, typescript (+6 more)

### Community 13 - "test_bootstrap.py"
Cohesion: 0.09
Nodes (20): _FakeResponse, _FakeRestRouter, _FakeSession, _setup_infra(), test_download_config_backup_returns_none_on_plaintext_allowed_error(), _handler(), test_fast_path_prints_existing_config_without_network(), test_google_rest_client_overrides_adc_quota_project_and_retries_propagation() (+12 more)

### Community 14 - "composables-and-shared.test.ts"
Cohesion: 0.19
Nodes (10): useGalleryFilters(), firstString(), hasActiveFilterKeys(), optionalNonNegativeInt(), optionalNumber(), parseFiltersFromQuery(), parseSearchField(), queryHasFilterParams() (+2 more)

### Community 15 - "gcs_client.py"
Cohesion: 0.13
Nodes (3): _build_storage_client(), resolve_credentials_source(), Detailed Implementation

### Community 16 - "protocol.py"
Cohesion: 0.10
Nodes (11): moondream2_snapshot_dir(), configure_hf_cache_env(), empty_device_cache(), format_hf_load_hint(), load_optional_ai_provider(), resolve_device(), resolve_dtype(), test_configure_hf_cache_env_and_format_hint() (+3 more)

### Community 17 - "test_moondream2.py"
Cohesion: 0.12
Nodes (6): _install_fake_torch_and_transformers(), test_moondream2_analyze_image_skips_disk_decode_and_logs_stage_timings(), test_moondream2_offline_uses_local_tokenizer_snapshot(), test_moondream2_provider_cpu_matches_bfloat16_vision_crops(), test_moondream2_provider_pins_revisions_and_normalizes(), test_moondream2_provider_raises_inference_error_on_runtime_failure()

### Community 18 - "SearchFilterBar.vue"
Cohesion: 0.08
Nodes (26): activeFilterCount, activeScopeLabel, applyDraftFilters(), clearAllFilters(), clearDebounceTimer(), clearQuery(), draftDateFrom, draftDateTo (+18 more)

### Community 19 - "usePhotosphereApi.ts"
Cohesion: 0.11
Nodes (27): Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`), 10. [`./ssr/app/types/media.ts`](../../ssr/app/types/media.ts) (Modify), UseMediaLightboxOptions, useSearchAutocomplete(), API_ENDPOINTS, BasemapStyle, HeatmapDataMode, HeatmapPointTuple (+19 more)

### Community 20 - "KeyValueStore"
Cohesion: 0.12
Nodes (10): KeyValueStore, test_key_value_store_index_consistency_across_all_mutations(), test_key_value_store_o1_index_from_mapping_and_load_file(), 3. `cli/src/photosphere/ai/translator.py` (Modify), 3. `KeyValueStore` Mutation Encapsulation (`cli/src/photosphere/ai/translator.py`), 5. Shared Dictionary Loading in `main.py` (`cli/src/photosphere/main.py`), 6. Test Packaging & Unit Tests (`cli/tests/`), 9. `cli/tests/ai/test_translator.py` (Modify) (+2 more)

### Community 21 - "MediaRecord"
Cohesion: 0.10
Nodes (15): _decode_hash_bits(), find_similar_annotated_record(), hamming_distance_percentage(), PerceptualHashIndex, _similarity_from_decoded(), MediaRecord, test_find_similar_annotated_record_predecoded_and_malformed_candidates(), test_hamming_and_find_similar_share_similarity_behavior() (+7 more)

### Community 22 - "IngestPipeline"
Cohesion: 0.12
Nodes (11): MediaMetadata, _build_record_from_checkpoint(), _build_remote_object_key(), IngestPipeline, IngestSummary, PlannedUpload, 10. `cli/src/photosphere/pipeline/ingest.py` (Modify), 1. CLI-Only `--routing-mode` & Config Schema Removal (+3 more)

### Community 23 - "Target Files to Create/Modify"
Cohesion: 0.06
Nodes (42): 4. `ssr/server/utils/photosphere-config.ts` (Modify), 11. `./scripts/init/test_bootstrap.py` (Create), 12. `./cli/src/photosphere/config.py` (Modify), 14. `./cli/src/photosphere/pipeline/ingest.py` (Modify), 16. `./cli/tests/test_models_contracts.py` (Modify), 18. `./ssr/server/utils/photosphere-config.ts` (Create), 19. `./ssr/server/plugins/00.photosphere-config.ts` (Create), 1. `./contracts/photosphere_config.schema.json` (Create) (+34 more)

### Community 24 - "albums/index.vue"
Cohesion: 0.08
Nodes (22): albums, authStore, confirmDelete(), deleteOpen, deleteSubmitting, deleteTargetName, editorError, editorMode (+14 more)

### Community 25 - "command.py"
Cohesion: 0.13
Nodes (11): _build_options(), init_command(), _parse_emails(), _prompt_if_missing(), _resolve_storage_classes(), _resolve_templates_dir(), BootstrapConfigError, BootstrapOptions (+3 more)

### Community 26 - "models.py"
Cohesion: 0.12
Nodes (9): AuthConfig, build_config_metadata(), ConfigMetadata, FirebaseConfig, GcpConfig, PipelineConfig, StorageConfig, _sample_config() (+1 more)

### Community 27 - "CheckpointStore"
Cohesion: 0.20
Nodes (3): CheckpointStore, [MODIFY] [checkpoint.py](file:///home/ubuntu/dev/photosphere-v3/cli/src/photosphere/storage/checkpoint.py), Phase 3: Storage, Checkpoint Resilience & CLI Cleanup (`src/photosphere/storage/`, `main.py`)

### Community 28 - "auth.service.ts"
Cohesion: 0.16
Nodes (18): firebase-admin, authenticateApiRequest(), assertAdminUser(), createMediaSessionCookieValue(), diskSecretCache, extractBearerToken(), extractCookieValue(), FALLBACK_SESSION_SECRET (+10 more)

### Community 29 - "AINotConfiguredError"
Cohesion: 0.21
Nodes (3): AINotConfiguredError, RemoteMoondreamProvider, 2. `cli/src/photosphere/ai/protocol.py` (Modify)

### Community 30 - "request-parsers.ts"
Cohesion: 0.22
Nodes (17): h3, SearchSuggestionItem, getLanguageDictionaries(), getMediaDatabase(), normalizeLanguageCode(), getRuntimeDatabaseNames(), loadFilterDependencies(), parseDecodedAlbumNameParam() (+9 more)

### Community 31 - "ingest"
Cohesion: 0.13
Nodes (19): _ai_runtime_options(), annotate(), _build_ai_overrides(), _build_gcs_client(), doctor(), ingest(), _inspect_cached_models(), prefetch_models() (+11 more)

### Community 32 - "[albumName].vue"
Cohesion: 0.05
Nodes (33): vue, iconComponent, iconMap, props, hasMobileVisibleContent, props, slots, emit (+25 more)

### Community 33 - "dependencies"
Cohesion: 0.11
Nodes (18): dependencies, class-variance-authority, clsx, firebase, firebase-admin, h3, leaflet, leaflet.heat (+10 more)

### Community 34 - "rest_client.py"
Cohesion: 0.11
Nodes (3): GoogleRestClient, _parse_error_details(), RestApiError

### Community 35 - "StorageSyncError"
Cohesion: 0.14
Nodes (17): BucketClassError, StorageConflictError, StorageSyncError, 10. `cli/tests/media/test_video.py` (Modify), 11. `cli/tests/test_main.py` (Modify), 1. `cli/src/photosphere/storage/gcs_client.py` (Modify), 1. GCS Precondition Conflict Handling (`cli/src/photosphere/storage/gcs_client.py`), 6. `cli/tests/<pkg>/__init__.py` (Create — 7 files) (+9 more)

### Community 36 - "MediaLightbox.vue"
Cohesion: 0.16
Nodes (15): emit, formattedDate, onKeyDown(), props, showInfo, emit, groupedByDate, props (+7 more)

### Community 37 - "useMapSettings.ts"
Cohesion: 0.11
Nodes (22): 21. `./ssr/test/app/use-map-settings.test.ts` (Create), draft, handleReset(), handleSave(), { settings, saveMapSettings, resetMapSettings }, showToast(), toastMessage, clamp() (+14 more)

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
Nodes (25): 13. `./cli/src/photosphere/storage/gcs_client.py` (Modify), 17. `./cli/tests/test_ingest_pipeline.py` (Modify), 1. Architecture & Provisioning Data Flow, 2. Unified Configuration Schema & Precedence, 3. REST API Provisioning Sequence & Interactive Console Fallback, Alternative A: Shell Script Wrapping `gcloud` and `firebase-tools` CLIs, Alternative B: Terraform / OpenTofu Module Under `infra/`, Alternative C: Generating Separate `cli/.env` and `ssr/.env` Files Instead of `photosphere.config.json` (+17 more)

### Community 42 - "video.py"
Cohesion: 0.06
Nodes (30): MediaDecodeError, create_jpeg_thumbnail_from_pil(), _apply_frame_rotation(), _build_collage(), _compute_video_hash(), _extract_first_frame_jpeg(), _extract_video_metadata(), _first_frame_from_container() (+22 more)

### Community 43 - "properties"
Cohesion: 0.10
Nodes (20): minLength, type, minLength, type, minLength, type, additionalProperties, properties (+12 more)

### Community 44 - "components.json"
Cohesion: 0.12
Nodes (15): aliases, components, composables, lib, ui, utils, iconLibrary, $schema (+7 more)

### Community 45 - "typing"
Cohesion: 0.09
Nodes (7): _factory(), TqdmPrintLogger, truncate_label(), test_gcs_storage_client_enforces_bucket_classes_and_aborts_on_missing_db(), test_tqdm_print_logger_writes_via_tqdm(), test_translator_progress_tracks_only_missing_entries(), test_truncate_label_keeps_short_and_truncates_long()

### Community 46 - "media-cache.service.ts"
Cohesion: 0.09
Nodes (28): CacheRecord, locationCache, LocationSearchOptions, LocationSearchResultDto, resetLocationProxyForTests(), runWithRateLimit(), withRateLimitMutex, getEventLogger() (+20 more)

### Community 47 - "Photosphere"
Cohesion: 0.22
Nodes (7): Photosphere, Prerequisites, Run the CLI via Docker, Run the Web App via Docker, Table of Contents, Troubleshooting, Using Docker (Last-Resort Alternative)

### Community 48 - "Moondream2Provider"
Cohesion: 0.19
Nodes (6): Moondream2Provider, Stage 0: Baseline Profiling & A/B Validation Gate (Pre-Implementation), Stage 1: Inference Fast-Path (`protocol.py`, `config.py`, `moondream2.py`, `remote.py`), Stage 2: Single-Pass Decode Cascade & Pipeline I/O Cleanup (`media/base.py`, `media/image.py`, `ai/protocol.py`, `ai/moondream2.py`, `pipeline/ingest.py`, `dedup/hashing.py`), Stage 3 (Conditional): Bounded 1-Worker CPU Prefetch Queue, Technical Plan (Architecture)

### Community 49 - "PhotosphereSettings"
Cohesion: 0.08
Nodes (12): ConfigFileError, default_models_dir(), _extract_settings_from_json(), _PhotosphereJsonSource, PhotosphereSettings, profile_root_dir(), resolve_photosphere_config_path(), test_default_cache_dir_uses_home_photosphere_cache() (+4 more)

### Community 50 - "usePhotosphereApi"
Cohesion: 0.07
Nodes (37): Phase 4 — Writable Albums (`/albums`, `/albums/[albumName]`), Shared Contracts & State Boundaries, firebase, pinia, authStore, { initialized, isAuthenticated }, route, useAlbumPicker() (+29 more)

### Community 51 - "properties"
Cohesion: 0.15
Nodes (13): minLength, type, enum, type, minLength, type, enum, type (+5 more)

### Community 52 - "Component Changes"
Cohesion: 0.20
Nodes (9): Alternatives Considered, Architecture Overview, Component Changes, Goals, Host-Native CLI Packaging and Cross-Platform Distribution, Non-Goals, Overview, Technical Plan (+1 more)

### Community 53 - "properties"
Cohesion: 0.14
Nodes (14): additionalProperties, type, minLength, type, properties, metadata, profile, storage (+6 more)

### Community 54 - "pathlib"
Cohesion: 0.13
Nodes (5): classify_media_type(), compute_sha1(), test_skipped_manager_moves_collision_safely_and_logs_manifest(), test_compute_sha1_and_classify_media_type(), test_media_metadata_properties_and_decode_error()

### Community 55 - "test_main.py"
Cohesion: 0.25
Nodes (7): moondream2_tokenizer_snapshot_dir(), test_ingest_cli_dry_run_and_routing_mode(), test_prefetch_models_cli_invokes_provider_and_translator(), test_profile_confirmation_prompt_and_doctor_propagation(), test_translate_and_verify_db_catch_storage_sync_error(), test_verify_db_uses_load_remote_kv_store_and_handles_conflict(), test_version_and_doctor_cli()

### Community 56 - "Photosphere v3 SSR — Frontend Design System & Organism Component Architecture"
Cohesion: 0.11
Nodes (17): 1. Purpose & Document Boundary, 2. Frontend Stack & Configuration Contract, 3. Semantic Color Tokens (Light & Dark), 4. Typography, Spacing & Touch Ergonomics, 5. Responsive Layout & Deterministic Gallery Masonry, 6. Three-Tier Component Architecture & Directory Map, 7. Standard UX State & Accessibility Rules, Anti-FOUC Theme Initialization (+9 more)

### Community 57 - "kv_dictionary.schema.json"
Cohesion: 0.18
Nodes (10): additionalProperties, minLength, type, description, $id, propertyNames, pattern, $schema (+2 more)

### Community 58 - "pipeline"
Cohesion: 0.18
Nodes (11): minLength, type, additionalProperties, properties, required, type, default_lang, pipeline (+3 more)

### Community 59 - "translator.py"
Cohesion: 0.29
Nodes (7): _normalize_whitespace(), _should_drop_parenthetical(), _strip_meta_parenthetical_notes(), _replace(), _strip_trailing_meta_note(), translate_text(), test_translate_text_cleans_meta_notes()

### Community 60 - "test_database.py"
Cohesion: 0.36
Nodes (4): _load(), test_fixtures_pass_json_schemas_and_pydantic_models(), test_photosphere_config_fixture_matches_schema_and_model(), test_schema_and_models_reject_tinydb_wrapper_and_local_file_path()

### Community 61 - "photosphere/ai/__init__.py"
Cohesion: 0.13
Nodes (12): normalize_caption(), normalize_tags(), parse_tags_response(), load_capped_rgb_image(), test_normalize_caption_collapses_whitespace_and_keeps_first_sentence(), test_normalize_tags_accepts_fewer_than_three_without_padding(), test_normalize_tags_cleans_deduplicates_and_caps_at_five(), test_parse_tags_response_handles_json_and_delimited_fallback() (+4 more)

### Community 63 - "media_database.schema.json"
Cohesion: 0.20
Nodes (9): additionalProperties, $ref, description, $id, propertyNames, pattern, $schema, title (+1 more)

### Community 64 - "11. `./ssr/app/types/leaflet-heat.d.ts` (Create)"
Cohesion: 0.33
Nodes (5): 11. `./ssr/app/types/leaflet-heat.d.ts` (Create), HeatLatLngTuple, HeatLayer, HeatMapOptions, leaflet

### Community 65 - "scripts"
Cohesion: 0.20
Nodes (10): scripts, build, dev, format, format:fix, generate, postinstall, preview (+2 more)

### Community 66 - "Marble Bust of Victor Hugo (S.00464)"
Cohesion: 0.25
Nodes (8): Auguste Rodin, Expressive Open-Mouthed Face, Musée Rodin, Paris, The Tempest (Rodin S.01092), Victor Hugo, Marble Bust of Victor Hugo (S.00464), White Marble, White Marble Sculpture

### Community 67 - "properties"
Cohesion: 0.22
Nodes (9): type, pattern, type, properties, geohash, hash, source_bucket_uri, pattern (+1 more)

### Community 68 - ".created_at_timestamp"
Cohesion: 0.33
Nodes (4): 4. `./contracts/media_database.schema.json`, `./contracts/kv_dictionary.schema.json`, `./contracts/albums.schema.json` & `./contracts/fixtures/*.json` (Create), 3. API Contracts, Extended `GET /api/files` (`ssr/server/api/files/index.get.ts` & `ssr/server/utils/file-filters.ts`), `GET /api/map/heatmap` (`ssr/server/api/map/heatmap.get.ts`)

### Community 69 - "Azov (151)"
Cohesion: 0.25
Nodes (7): Azov (151), Coastal Cityscape, Forward Gun Turret, Hull Number 151, Mast Radome, Project 775M, Russian Navy Ensign

### Community 70 - "CLI Refactor Follow-ups (Post-Review Hardening)"
Cohesion: 0.17
Nodes (11): CLI Refactor Follow-ups (Post-Review Hardening), Critical User Journeys (CUJs), CUJ 2: Corrupt Video Stream Handling, Detailed Implementation Plan, Goals, Non-Functional Requirements, Non-Goals, Open Questions (+3 more)

### Community 71 - "test_checkpoint.py"
Cohesion: 0.47
Nodes (3): test_checkpoint_store_fails_fast_on_mid_file_corruption(), test_checkpoint_store_survives_trailing_truncated_line(), test_checkpoint_store_validates_routing_mode_and_clears()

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

### Community 76 - "Target Files to Create/Modify"
Cohesion: 0.07
Nodes (26): 11. `cli/README.md` (Modify), 12. `cli/tests/conftest.py`, `cli/tests/test_models_contracts.py`, and `cli/tests/test_ingest_pipeline.py` (Modify), 1. `contracts/photosphere_config.schema.json` (Modify), 2. `contracts/fixtures/valid_photosphere_config.json` and `photosphere.config.json` (Modify), 3. `scripts/init/models.py`, `scripts/init/cli.py`, and `scripts/init/provisioner.py` (Modify), 6. `cli/src/photosphere/main.py` (Modify), 7. `cli/src/photosphere/models/database.py` and `cli/src/photosphere/dedup/skipped.py` (Modify), 8. `cli/src/photosphere/storage/checkpoint.py` (Modify) (+18 more)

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

### Community 99 - "main.py"
Cohesion: 0.15
Nodes (6): normalize_profile_name(), profile_display_name(), cli(), _configure_logging(), _is_interactive_tty(), tqdm_logger_factory()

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
Cohesion: 0.11
Nodes (34): ServeMediaInput, AlbumMutationResult, albumsSingleFlight, AlbumSummaryDto, createAlbum(), deleteAlbum(), findAlbumIndexByName(), getAlbums() (+26 more)

### Community 107 - "h3.d.ts"
Cohesion: 0.47
Nodes (4): pino, AuthUser, h3, H3EventContext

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

### Community 127 - "Commands Reference"
Cohesion: 0.22
Nodes (9): Commands Reference, `photosphere annotate`, `photosphere doctor` & `photosphere version`, `photosphere ingest <INPUT_DIR>`, `photosphere init`, `photosphere translate`, `photosphere verify-db`, Supported Media Formats (+1 more)

### Community 129 - "Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch)"
Cohesion: 0.17
Nodes (11): Critical User Journeys (CUJs), CUJ 1: Fast Local Offline Ingest on macOS Metal (Apple M2 Pro), CUJ 2: Cross-Platform Local & Remote Parity, CUJ 3: Re-Running or Inspecting Latency Breakdown, Detailed Implementation Plan, Goals, Local Ingest Latency Reduction (macOS Metal & Cross-Platform PyTorch), Open Questions (+3 more)

### Community 132 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Concurrent `ThreadPoolExecutor` for `caption()` and `query()` on MPS (`photosphere-v2` Pattern), Alternative B: Single Combined JSON Prompt (Caption + Tags in One `query()` Call), Alternative C: OS-Specific Runtimes (MLX, CoreML, llama.cpp/GGUF, ONNX) or `torch.compile` on MPS, Alternative D: Reusing `280px` JPEG Thumbnails as AI Input (`photosphere-v2` Pattern), Alternative E: `PIL.Image.draft()` Fast JPEG Decode, Alternative F: BK-Tree or LSH Index for Perceptual Deduplication, Alternative G: Separate `ai_max_image_size` Defaults for Local (`378px`) vs. Remote (`1024px`), Alternatives Considered

### Community 133 - "Alternatives Considered"
Cohesion: 0.25
Nodes (8): Alternative A: Retaining Protobuf (`photosphere_database_cloud.pb`), Alternative B: Keeping TinyDB (`{"_default": {"1": ...}}`) or Permanent Migration Logic Inside `cli/`, Alternative C: Continuing to Maintain `vikhyatk/moondream2` for Local AI Labeling, Alternative D: Moving `thumbnails/` from Archive GCS to Standard GCS, Alternative E: Switching SSR to GCS IAM V4 Signed URLs Instead of Firebase Token Proxy, Alternative F: Keying `photosphere_database_cloud.json` on `average_hash` and Auto-Skipping Visual Collisions, Alternative G: Evolving `../photosphere-v2` In Place Instead of Greenfield `photosphere-v3`, Alternatives Considered

### Community 136 - "Target Files to Create/Modify"
Cohesion: 0.18
Nodes (11): 10. `./ssr/` Package Config, Env & Container (Create), 11. `./ssr/server/` API, Auth, Dual-Bucket Proxy & Cache Modules (Create), 12. `./ssr/app/` & `./ssr/test/` Frontend Pages, Composables & Tests (Create), 1. `./Makefile` (Create), 2. `./.gitignore` & `./docker-compose.yml` (Create), 3. `./README.md` (Modify), 5. `./infra/firebase.json`, `./infra/storage.rules`, `./infra/cors.json` & `./infra/README.md` (Create), 6. `./scripts/migrate_v2_to_v3.py` & `./scripts/test_migrate_v2_to_v3.py` (Create — Disposable) (+3 more)

### Community 137 - "VideoProcessor"
Cohesion: 0.15
Nodes (11): ImageProcessor, VideoProcessor, Goal Description, 1. `cli/src/photosphere/config.py` (Modify), 3. `cli/src/photosphere/ai/moondream2.py` (Modify), 4. `cli/src/photosphere/ai/remote.py` (Modify), 6. `cli/src/photosphere/media/image.py` (Modify), 7. `cli/src/photosphere/dedup/hashing.py` & `cli/src/photosphere/dedup/__init__.py` (Modify) (+3 more)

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

### Community 143 - "conftest.py"
Cohesion: 0.14
Nodes (7): cli_settings(), create_sample_mp4(), create_sample_rgba_png(), fake_translator(), test_image_processor_raises_media_decode_error_on_corrupt_file(), test_image_processor_scales_thumbnails_transposes_exif_and_preserves_rgba(), test_process_for_ingest_single_pass_cascade_and_skip_thumbnail()

### Community 144 - ".geohash"
Cohesion: 0.20
Nodes (8): 7. `./cli/mise.toml`, `./cli/.python-version`, `./cli/pyproject.toml`, `./cli/ruff.toml`, `./cli/pyrightconfig.json`, `./cli/Dockerfile`, `./cli/.env.example` & `./cli/README.md` (Create), 15. `./ssr/app/components/organisms/MapSettingsCard.vue` (Create), 6. `./ssr/server/utils/map-aggregation.ts` (Create), 8. [`./ssr/server/api/files/index.get.ts`](../../ssr/server/api/files/index.get.ts) (Modify), Non-Functional Requirements, The Problem, MediaGridItemDto, sortMediaHashesByDistance()

### Community 145 - "infra"
Cohesion: 0.50
Nodes (3): infra, Package Boundary & Ownership, Provisioning Workflow

### Community 146 - "Configuration, Cache & Environment Variables"
Cohesion: 0.40
Nodes (5): Configuration, Cache & Environment Variables, Shared vs. Profile-Scoped Directories (`~/.photosphere/`), Useful Environment Variables, Where Photosphere Looks for Google Cloud Credentials, Where Photosphere Looks for `photosphere.config.json`

### Community 147 - "Photosphere v3 SSR Webapp"
Cohesion: 0.50
Nodes (3): Architecture, Commands, Photosphere v3 SSR Webapp

### Community 157 - "PhotosphereConfig"
Cohesion: 0.12
Nodes (7): load_and_validate_config(), PhotosphereConfig, resolve_config_path(), write_config_atomic(), test_init_backup_upload_and_remote_recovery_flow(), run(), 10. `./scripts/init/cli.py` (Create)

### Community 158 - "EasyNMTTranslator"
Cohesion: 0.12
Nodes (10): cli, Host-Native Install & Diagnostics, Invariants, Package Boundary & Ownership, Verification, AIProvider, EasyNMTTranslator, test_translator_offline_flag_and_error_wrapping() (+2 more)

### Community 163 - "Alternatives Considered"
Cohesion: 0.40
Nodes (5): Alternative A: Standalone Vanilla JavaScript Modules (`map-heatmap.js` & `map-settings.js`), Alternative B: Embedded In-Memory SQLite Database (`better-sqlite3` / `sql.js`), Alternative C: Unbounded `raw` Coordinate Mode at All Zoom Levels, Alternative D: Single Geohash Prefix Filtering for Click-to-Inspect (`geohash.startsWith(clickedPrefix)`), Alternatives Considered

## Knowledge Gaps
- **622 isolated node(s):** `photosphere`, `$schema`, `$id`, `title`, `description` (+617 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1102 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MediaRecord` connect `MediaRecord` to `create_sample_jpeg`, `.created_at_timestamp`, `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `ingest.py`, `database.py`, `VideoProcessor`, `usePhotosphereApi.ts`, `IngestPipeline`?**
  _High betweenness centrality (0.217) - this node is a cross-community bridge._
- **Why does `Phase 1 — Media Proxy, Derived Indexes & Read-Only Gallery + Lightbox (`/`)` connect `usePhotosphereApi.ts` to `Photosphere v3 SSR Webapp — Feature-by-Feature Recreation Roadmap`, `usePhotosphereApi`, `MediaRecord`?**
  _High betweenness centrality (0.170) - this node is a cross-community bridge._
- **Why does `MediaGridItem` connect `usePhotosphereApi.ts` to `file-database-cache.ts`, `map.vue`, `.created_at_timestamp`, `MediaLightbox.vue`, `settings.vue`, `MediaTile.vue`, `composables-and-shared.test.ts`, `Target Files to Create/Modify`, `usePhotosphereApi`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 39 inferred relationships involving `PhotosphereSettings` (e.g. with `_build_gcs_client()` and `doctor()`) actually correct?**
  _`PhotosphereSettings` has 39 INFERRED edges - model-reasoned connections that need verification._
- **Are the 24 inferred relationships involving `KeyValueStore` (e.g. with `Package Boundary & Ownership` and `KeyValueDictionary`) actually correct?**
  _`KeyValueStore` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Are the 29 inferred relationships involving `IngestPipeline` (e.g. with `ingest()` and `AIProvider`) actually correct?**
  _`IngestPipeline` has 29 INFERRED edges - model-reasoned connections that need verification._
- **Are the 19 inferred relationships involving `MediaRecord` (e.g. with `find_similar_annotated_record()` and `PerceptualHashIndex`) actually correct?**
  _`MediaRecord` has 19 INFERRED edges - model-reasoned connections that need verification._