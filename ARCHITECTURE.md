# ARCHITECTURE.md

## 1. High-Level Overview
Photosphere v3 è una piattaforma self-hosted per l'archiviazione, l'indicizzazione AI e la consultazione privata di foto e video su Google Cloud Platform. Il sistema separa nettamente la pipeline locale di elaborazione (CLI) dall'interfaccia web di consultazione (SSR) tramite contratti JSON condivisi e un'architettura **dual-bucket** su Google Cloud Storage (GCS):

- **CLI (`cli/`, Python 3.12+)**: ingestione locale, estrazione metadati/GPS, hashing SHA-1 e percettivo (deduplicazione), generazione thumbnail (`280x280`), tagging/captioning/traduzione AI (locale o remota), bootstrap infrastruttura GCP/Firebase (`photosphere init`), riconciliazione eliminazioni e deploy su Cloud Run (`photosphere deploy`).
- **Web App SSR (`ssr/`, Nuxt 4 + Nitro/H3)**: galleria responsive, ricerca full-text/spaziale, mappa heatmap, "On This Day" (Memories), gestione album e soft-delete, streaming media proxy autenticato con cache LRU su disco.
- **Demo statica (`demo/`, Nuxt 4 `generate`)**: build client-only senza backend con dataset sintetico (`demo/scripts/build_demo_dataset.py`).
- **Contratti (`contracts/`)**: JSON Schema Draft 2020-12 condivisi tra CLI e SSR per i database JSON su GCS e `photosphere.config.json`.

## 2. Architecture Diagram

```mermaid
flowchart LR
    subgraph Local["Ambiente Locale / Operatore"]
        MEDIA_FS["Media Locali (Foto / Video)"]
        CLI["CLI photosphere (Click + Pipelines)"]
        AI_LOCAL["AI Locale (Moondream2 / Opus-MT)"]
        CKPT["Checkpoint Locale (.photosphere-cache)"]
    end

    subgraph GCP["Google Cloud Platform & Firebase"]
        FB_AUTH["Firebase Auth (ID Token)"]
        GCS_MEDIA[("GCS Media Bucket\n(ARCHIVE: originali + thumbnails/)")]
        GCS_DATA[("GCS Data Bucket\n(STANDARD: 4 JSON DB + albums)")]
        CLOUD_RUN["Cloud Run (photosphere-ssr :3000)"]
    end

    subgraph Browser["Client Browser"]
        VUE["Nuxt 4 / Vue 3 + Pinia"]
    end

    subgraph Ext["Servizi Esterni"]
        NOMINATIM["OpenStreetMap Nominatim"]
    end

    MEDIA_FS --> CLI
    CLI <--> AI_LOCAL
    CLI <--> CKPT
    CLI -->|"Upload originali + thumbnails"| GCS_MEDIA
    CLI <-->|"Read/Write JSON DBs (optimistic)"| GCS_DATA
    CLI -.->|"init / deploy (REST API)"| CLOUD_RUN

    VUE -->|"Login Firebase"| FB_AUTH
    VUE -->|"API JSON (Bearer Token)\nMedia Stream (Cookie __ps_media)"| CLOUD_RUN
    CLOUD_RUN -->|"Verifica JWT + email"| FB_AUTH
    CLOUD_RUN -->|"Download JSON DB / Write albums & deleted\n(ifGenerationMatch)"| GCS_DATA
    CLOUD_RUN -->|"Range / Byte stream"| GCS_MEDIA
    CLOUD_RUN -->|"Proxy geocoding (1 req/s + LRU)"| NOMINATIM

    subgraph SSR_Cache["Cache In-Process & Disco (SSR)"]
        MEM_CACHE["Memory Snapshot + Single-Flight Mutex\n(DB, Dizionari, Album, Deleted)"]
        DISK_CACHE["Bounded LRU Disk Cache\n(mountedVolumePath/media + .session-secret)"]
    end

    CLOUD_RUN <--> MEM_CACHE
    CLOUD_RUN <--> DISK_CACHE
```

## 3. Key Modules & Responsibilities

| Modulo / Package | Responsabilità | Entry Point |
| :--- | :--- | :--- |
| **`cli/src/photosphere/`** | CLI presentation layer (`click`, `rich`) separato dai servizi headless (`pipeline/`, `init/`, `deploy/`, `doctor.py`). | `cli/src/photosphere/main.py` (`cli`) |
| **`cli/src/photosphere/pipeline/`** | Workflow core: `IngestPipeline`, `AnnotatePipeline`, `ReconcileDeletionsPipeline`, `verify.py`, traduzione e commit atomici su GCS. | `cli/src/photosphere/pipeline/ingest.py`, `annotate.py`, `reconcile.py` |
| **`cli/src/photosphere/media/` & `dedup/`** | Decodifica immagini/video (Pillow, `pillow-heif`, PyAV), estrazione EXIF/GPS, SHA-1 e `PerceptualHashIndex`. | `cli/src/photosphere/media/base.py`, `dedup/hashing.py` |
| **`cli/src/photosphere/ai/`** | Astrazione `AIProvider` (`moondream2`, `remote`), normalizzazione tag e traduzione `OpusMTTranslator`. | `cli/src/photosphere/ai/protocol.py` |
| **`cli/src/photosphere/storage/`** | Client GCS (`gcs_client.py`), client REST GCP (`rest_client.py`), `KeyValueStore` e `CheckpointStore` locale. | `cli/src/photosphere/storage/gcs_client.py` |
| **`cli/src/photosphere/init/` & `deploy/`** | Provisioning bucket/CORS/Firebase (`BootstrapProvisioner`) e deploy idempotente su Cloud Run (`CloudRunDeployer`). | `cli/src/photosphere/init/provisioner.py`, `deploy/deployer.py` |
| **`ssr/shared/`** | Tipi DTO isomorfi, regex di validazione (`SHA1_REGEX`, `UINT_KEY_REGEX`), filtri media, geohash e aggregazione heatmap condivisi tra client e server. | `ssr/shared/index.ts` |
| **`ssr/server/`** | API Nitro/H3: middleware logging/auth, servizi (`auth.service.ts`, `media-cache.service.ts`, `location-proxy.service.ts`, `firebase-admin.service.ts`) e cache/storage utils. | `ssr/server/middleware/auth.ts`, `ssr/server/api/**` |
| **`ssr/app/`** | Frontend Vue 3: pagine (`/`, `/login`, `/memories`, `/albums`, `/map`, `/settings`), store Pinia, composables (`usePhotosphereApi`, `useMediaFeed`, `useMediaLightbox`) e UI `reka-ui`. | `ssr/app/app.vue`, `ssr/app/pages/index.vue` |
| **`contracts/`** | Contratti canonici JSON Schema Draft 2020-12 e fixture cross-linguaggio per DB e `photosphere.config.json`. | `contracts/README.md` |
| **`demo/`** | Variante statica client-only con `demo-engine.ts` al posto del backend Nitro. | `demo/app/utils/demo-engine.ts` |

## 4. Data Flow

### Flusso 1: Ingestione CLI (`photosphere ingest`)
1. **Scan & Dedup**: `IngestPipeline.run()` scansiona la directory locale, classifica foto/video (`classify_media_type`), calcola SHA-1 ed esegue deduplicazione percettiva tramite `PerceptualHashIndex` (eventuali file scartati o non supportati vanno in `SkippedManager`).
2. **Metadata & Thumbnail**: estrae timestamp, dimensioni e coordinate GPS; genera la thumbnail `280x280`.
3. **AI & Traduzione (opzionale)**: se non è attivo `--no-ai`, `AIProvider` genera label e caption in inglese; `OpusMTTranslator` traduce verso `target_lang`.
4. **Upload Dual-Bucket**: carica originale e thumbnail nel bucket Media (`ARCHIVE` in prod), registrando l'avanzamento in `CheckpointStore` locale.
5. **Commit Database**: aggiorna `photosphere_database_cloud.json` e i dizionari KV (`en_*` e `<target_lang>_*`) sul bucket Data (`STANDARD`).

### Flusso 2: Richiesta API & Streaming Media (`ssr/server/`)
1. **Config & Logging**: `00.photosphere-config.ts` e `00.request-logger.ts` risolvono `photosphere.config.json` (con override `process.env.*`) e associano un logger `pino` alla richiesta.
2. **Autenticazione (`server/middleware/auth.ts`)**:
   - Esenta solo `/api/healthz`, `/api/readyz` e `DELETE /api/auth/session`.
   - Per le API JSON/mutazioni richiede `Authorization: Bearer <firebase_id_token>`, `email_verified === true` e presenza in `ALLOWED_EMAILS` (`ADMIN_EMAIL` per `/api/admin/*`).
   - Per `GET /api/media/[hash]` accetta Bearer token oppure cookie `HttpOnly; SameSite=Lax` firmato HMAC (`__ps_media`, emesso da `POST /api/auth/session`).
3. **Query / Mutazione**:
   - Letture (`GET /api/files`, `GET /api/map/heatmap`, `GET /api/search/suggestions`): leggono lo snapshot `MediaDatabaseSnapshot` in memoria (`file-database-cache.ts`, protetto da `createSingleFlight`), applicano filtri/ricerca/geohash e restituiscono JSON paginato.
   - Mutazioni (`albums`, `deleted`): usano un mutex in-process serializzato, sidecar `.meta.json` e precondizione GCS `ifGenerationMatch` su `photosphere_albums.json` / `photosphere_deleted.json`.
   - Streaming media (`GET /api/media/[hash]?variant=thumbnail|source`): controlla la cache LRU su disco (`media-cache.service.ts`); in caso di miss scarica da GCS Media Bucket, scrive in cache (rispettando `maxCacheBytes` e `maxCacheableVideoBytes`) e risponde con `ETag`, `Cache-Control: private, max-age=31536000, immutable` e supporto `206 Partial Content` (`Range`).

## 5. State & Data Storage
Lo stato persistente non usa un RDBMS né un database NoSQL documentale: tutti i metadati vivono come file JSON canonici nel bucket GCS Data (`STANDARD`), validati contro `contracts/*.schema.json`:
- **`photosphere_database_cloud.json`**: mappa piatta `sha1 -> RawMediaRecord` (40 char hex lowercase, `record["hash"] === key`). Rifiuta esplicitamente wrapper legacy TinyDB (`_default`) e campi `local_file_path`.
- **`<lang>_photosphere_image_labelling_database_cloud.json`** e **`<lang>_photosphere_image_caption_database_cloud.json`**: dizionari piatti `uint_id -> testo` (`UINT_KEY_REGEX`).
- **`photosphere_albums.json`**: lista album modificabile dalla Web App.
- **`photosphere_deleted.json`**: lista di SHA-1 marcati per soft-delete dalla Web App; la cancellazione fisica da GCS e dai DB avviene solo via CLI (`photosphere reconcile-deletions`).
- **Media binari**: originali e `thumbnails/` nel bucket GCS Media (`ARCHIVE` in prod, `STANDARD` in dev).
- **Cache & Stato locale**:
  - CLI: `.photosphere-cache/` (checkpoint upload, modelli HuggingFace/PyTorch `HF_HOME`/`TORCH_HOME`, snapshot locali per profilo in `~/.photosphere/profiles/`).
  - SSR: cache in-process (`MediaDatabaseSnapshot`, `languageDictCache`, album/deleted cache, Nominatim LRU) + cache LRU su disco in `PHOTOSPHERE_MOUNTED_VOLUME_PATH` (dove viene anche persistito `.session-secret` se `PHOTOSPHERE_SESSION_SECRET` non è impostato).
- **Migrazioni**: non esiste un framework di migrazione automatico; il passaggio da v2 (TinyDB) a v3 avviene tramite verifica/rifiuto esplicito in `validateMediaDatabasePayload` e comandi CLI dedicati.

## 6. Deployment & Runtime
- **Container SSR (`ssr/Dockerfile`)**: build multi-stage Node 22 (`pnpm build` con `PHOTOSPHERE_SKIP_BUILD_CONFIG=1`), runner non-root (`nuxtjs`, UID 1001) su porta `3000` (`NITRO_HOST=0.0.0.0`, `NITRO_PORT=3000`), comando `node .output/server/index.mjs`. Target `static` incorpora `photosphere.config.json`; target `runner` (pubblicato su Google Artifact Registry dal workflow `.github/workflows/ssr-docker-publish.yml`) attende config/env a runtime.
- **Cloud Run (`cli/src/photosphere/deploy/deployer.py`)**: deploy idempotente via Cloud Run Admin API v2 (`photosphere-ssr`, default `europe-west8`, `1Gi` RAM, `1` CPU, `min_instances=0`, `max_instances=1`, timeout `300s`), `PHOTOSPHERE_MOUNTED_VOLUME_PATH=/tmp/photosphere-cache` (in-memory `/tmp`), cache media `128 MiB` e `max_video_cache_bytes=0` (streaming video diretto per non saturare `/tmp`).
- **Health check**: `GET /api/healthz` (usato anche dal `HEALTHCHECK` Docker ogni 30s) e `GET /api/readyz` (pubblici senza auth).
- **Container CLI (`cli/Dockerfile`) & Compose (`docker-compose.yml`)**: target `bootstrap` (profilo `init`), `runtime` (profilo `cli`), `ssr` (profilo `full`) e `fake-gcs-server` (porta `4443`, solo per test automatici).
- **Variabili d'ambiente critiche**:
  - SSR: `PHOTOSPHERE_CONFIG_PATH`, `PHOTOSPHERE_MEDIA_BUCKET`, `PHOTOSPHERE_DATA_BUCKET`, `PHOTOSPHERE_MOUNTED_VOLUME_PATH`, `ALLOWED_EMAILS`, `ADMIN_EMAIL`, `PHOTOSPHERE_SESSION_SECRET`, `FIREBASE_*`, `PHOTOSPHERE_MEDIA_CACHE_MAX_BYTES`, `PHOTOSPHERE_MEDIA_CACHE_MAX_VIDEO_BYTES`, `NUXT_PUBLIC_DEFAULT_LANG`.
  - CLI: `PHOTOSPHERE_PROFILE`, `PHOTOSPHERE_MEDIA_BUCKET`, `PHOTOSPHERE_DATA_BUCKET`, `PHOTOSPHERE_CACHE_DIR`, `PHOTOSPHERE_SKIPPED_DIR`, `HF_HOME`, `TORCH_HOME`, `STORAGE_EMULATOR_HOST` (solo test).

## 7. Key Architectural Decisions / Trade-offs
- **JSON su GCS al posto di un DB gestito**: azzera i costi fissi di database sempre accesi e semplifica il backup, ma implica caricamento e indicizzazione full-snapshot in RAM lato SSR (`MediaDatabaseSnapshot`) e concorrenza sulle mutazioni limitata da mutex in-process + `ifGenerationMatch` su GCS.
- **Single-instance Cloud Run (`max_instances=1`) & cache in-memory**: la cache dei JSON DB, il mutex di scrittura album/deleted e il rate limiter Nominatim (1 req/s) sono locali al singolo processo Node; scalare orizzontalmente oltre 1 istanza introdurrebbe inconsistenze temporanee tra snapshot in memoria e richiederebbe invalidazione distribuita o storage condiviso.
- **Dual-mode Auth (`Bearer` + cookie HMAC `__ps_media`)**: evita di esporre Firebase ID token nelle URL di `<img>`/`<video>` abilitando caching browser e HTTP `Range`, al costo di gestire la firma HMAC e l'allineamento della scadenza al claim `exp` del token Firebase.
- **Dual-Bucket (`ARCHIVE` + `STANDARD`) + Media Proxy**: riduce i costi di storage degli originali mantenendo i metadati su `STANDARD`, ma impone che lo streaming passi dal server SSR (con LRU su disco e `max_video_cache_bytes=0` su Cloud Run per proteggere la RAM di `/tmp`).
- **Soft-delete disaccoppiato**: la Web App scrive solo hash in `photosphere_deleted.json` senza toccare i file su GCS Media (`ARCHIVE`), demandando la rimozione definitiva a `photosphere reconcile-deletions` dalla CLI per prevenire perdite accidentali e costi di early-deletion su storage `ARCHIVE`.
