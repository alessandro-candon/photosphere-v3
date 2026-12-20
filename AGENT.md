# AGENT.md

## 1. Project Overview
Photosphere v3 è un archivio privato di foto e video basato su Google Cloud Storage (architettura dual-bucket: bucket Media `ARCHIVE` per originali/thumbnail e bucket Data `STANDARD` per i database JSON) e Firebase Auth.
- **CLI (`cli/`)**: Python 3.12+, Click, Pydantic v2, `structlog`, Pillow/PyAV/`imagehash`, AI locale opzionale (PyTorch/Transformers).
- **Web App (`ssr/`)**: Nuxt 4, Vue 3, TypeScript (`strict`), Pinia, Tailwind CSS v4, `reka-ui`/`shadcn-vue`, server Nitro/H3, Pino, Firebase Admin.
- **Demo (`demo/`) & Contratti (`contracts/`)**: sito statico Nuxt 4 (`generate`) e schemi JSON Schema Draft 2020-12 condivisi.

## 2. Commands

### Setup
```bash
make setup                # cli (uv sync --dev) + ssr (pnpm install --frozen-lockfile)
make demo-setup           # demo (pnpm install)
uv tool install ./cli     # installa CLI senza dipendenze AI
uv tool install "./cli[ai]" --torch-backend=auto  # installa CLI con AI locale
```

### Avvio Locale
```bash
make dev                  # ssr dev server (cd ssr && pnpm dev)
make demo-dev             # demo dev server sulla porta 3001
make cli ARGS="<cmd>"     # esegue photosphere CLI via uv
make init                 # wizard bootstrap GCP/Firebase (uv run --project cli photosphere init)
make dev-gcs              # avvia fake-gcs-server (porta 4443) solo per test emulator
```

### Build
```bash
make build                # build SSR (cd ssr && pnpm build)
make demo-build           # genera sito statico demo e copia in demo/dist
make docker-build         # build immagini Docker locali cli + ssr
make ssr-docker-build     # build immagine statica SSR con PHOTOSPHERE_CONFIG_FILE
```

### Lint & Format
```bash
make lint                 # ruff check/format su cli + prettier --check su ssr
cd cli && uv run ruff check . && uv run ruff format --check .
cd ssr && pnpm format     # prettier --check .
cd ssr && pnpm format:fix # prettier --write .
# TODO: demo/ non ha script lint/format definiti in demo/package.json
```

### Type-check
```bash
make typecheck            # pyright + mypy su cli, nuxt typecheck + vue-tsc su ssr
cd cli && uv run pyright src tests && uv run mypy src tests
cd ssr && pnpm type-check
cd demo && pnpm type-check
```

### Test
```bash
make test                 # suite completa cli (pytest) + ssr (vitest)
make check                # lint + typecheck + test
make demo-test            # vitest + type-check su demo

# Singolo file o singolo test:
cd cli && uv run pytest tests/<path_file.py>
cd cli && uv run pytest tests/<path_file.py> -k "<nome_test>"
cd ssr && pnpm test <path_file.test.ts>
cd ssr && pnpm test -t "<nome_test>"
cd demo && pnpm test <path_file.test.ts>
```

## 3. Directory Map
- `cli/` — Package Python `photosphere`: `src/photosphere/` (`commands/`, `pipeline/`, `media/`, `dedup/`, `ai/`, `storage/`, `models/`, `init/`, `deploy/`) e `tests/`.
- `ssr/` — Web app Nuxt 4: `app/` (pagine, componenti, composables, stores Pinia, i18n), `server/` (API Nitro/H3, middleware auth/logging, services, utils), `shared/` (tipi e logica condivisa client/server), `test/` (Vitest).
- `demo/` — Demo statica Nuxt 4 senza backend (`app/`, `scripts/build_demo_dataset.py`, `test/`, `dist/`).
- `contracts/` — JSON Schema Draft 2020-12 (`media_database.schema.json`, `kv_dictionary.schema.json`, `albums.schema.json`, `deleted.schema.json`, `photosphere_config.schema.json`) e `fixtures/`.
- `infra/` — Configurazioni GCP/Firebase (`cors.json`, `firebase.json`, `storage.rules`).
- `docs/` — Documenti di design (`designs/`, `originals/`) e asset.
- `resources/` — Media campione per test (`original_images/`, `original_videos/`, `file_to_be_skipped/`).
- `.github/workflows/` — CI: `ssr-docker-publish.yml` (build & push Docker SSR su Artifact Registry per `main`/`v*` quando cambia `ssr/**`).

## 4. Code Style & Conventions
- **Python (`cli/`)**:
  - Python `>=3.12`, `from __future__ import annotations`.
  - Ruff (`cli/ruff.toml`): `line-length = 88`, doppi apici, indentazione a spazi, regole `E, W, F, C90, I, B` con `max-complexity = 10`.
  - Typing: `pyright` (`typeCheckingMode = "standard"`, `cli/pyrightconfig.json`) e `mypy` (`cli/pyproject.toml`).
  - Modelli e config con Pydantic v2 / `pydantic-settings` (`PhotosphereSettings`); errori di config tramite `ConfigFileError(RuntimeError)`.
  - CLI con `click`; logging strutturato JSON su stderr con `structlog`.
- **TypeScript / Nuxt (`ssr/`, `demo/`)**:
  - TypeScript `strict: true` (`ssr/tsconfig.json`).
  - Prettier (`ssr/.prettierrc.json`): `semi: false`, `singleQuote: true`, `trailingComma: "es5"`, `tabWidth: 2`, `printWidth: 100`.
  - Alias: `#shared` -> `ssr/shared`, `~`/`@` -> `ssr/app`; nei test `#imports` usa `ssr/test/nuxt-imports-stub.ts`.
  - Server (`ssr/server/`): handler H3 (`defineEventHandler`), logging con `pino` (`getEventLogger`), autenticazione fail-closed in `ssr/server/middleware/auth.ts` (Bearer token o cookie HMAC `__ps_media` contro `ALLOWED_EMAILS`; esenti solo `/api/healthz`, `/api/readyz`, `DELETE /api/auth/session`).
  - Frontend (`ssr/app/`): Vue 3 Composition API, Pinia + `pinia-plugin-persistedstate`, `vue-i18n`, UI `new-york` (`shadcn-vue`/`reka-ui` + Tailwind v4 + `lucide-vue-next`).

## 5. Boundaries & Gotchas
- **Non modificare manualmente**:
  - Lockfile: `cli/uv.lock`, `ssr/pnpm-lock.yaml`, `demo/pnpm-lock.yaml`, `skills-lock.json` (usa `uv` / `pnpm`).
  - Output e cache generati: `.nuxt/`, `.output/`, `.nitro/`, `cli/.venv/`, `.photosphere-cache/`, `.mypy_cache/`, `.pytest_cache/`, `.ruff_cache/`, `graphify-out/cache/`.
  - `demo/dist/` è tracciato in git (`!demo/dist/` in `.gitignore`) ma generato da `make demo-build`: non editarlo a mano.
- **Segreti e ambiente**:
  - Mai committare `.env`, `.env.*` (eccetto `.env.example`), `photosphere.config.json`, `photosphere.**.config.json`, `/firebase.json`, `infra/firebase.local.json` o credenziali GCP/Firebase.
  - `ALLOWED_EMAILS` vuoto in `ssr/` blocca tutte le richieste autenticate (fail-closed).
  - `STORAGE_EMULATOR_HOST=http://localhost:4443` va usato solo per `fake-gcs-server` nei test.
  - I comandi `demo/` richiedono `PHOTOSPHERE_BUILD_WITHOUT_CONFIG=1` (già incluso in `demo/package.json`).
- **Contratti & CI**:
  - Invariante `contracts/`: in `photosphere_database_cloud.json` la chiave deve essere lo SHA-1 lowercase a 40 char esadecimali e uguale a `record["hash"]` (vietati wrapper `_default` e campi `local_file_path`).
  - `.github/workflows/ssr-docker-publish.yml` non esegue `make check`: lint, typecheck e test vanno sempre eseguiti localmente.

## 6. Workflow
Prima di considerare finito un task:
1. Per modifiche a `cli/`: esegui `cd cli && uv run ruff check . && uv run ruff format --check . && uv run pyright src tests && uv run mypy src tests && uv run pytest tests`.
2. Per modifiche a `ssr/`: esegui `cd ssr && pnpm format && pnpm type-check && pnpm test`.
3. Per modifiche a `demo/`: esegui `make demo-test`.
4. Per modifiche trasversali (incluso `contracts/`): esegui `make check`.
5. Dopo aver modificato file di codice: esegui `graphify update .` per mantenere aggiornato `graphify-out/`.

## 7. Git Workflow & Commits
- **Nessun commit diretto su `main` (o `master`)**: sviluppa ogni modifica, fix o feature su una branch dedicata (es. `feat/...`, `fix/...`, `chore/...`), da integrare poi tramite PR o merge esplicito.
- **Conventional Commits**: tutti i messaggi di commit devono rispettare la specifica Conventional Commits. Prima di proporre un messaggio o eseguire un commit, consulta e segui:
  - `.agents/skills/conventional-commit/SKILL.md` (formato e validazione del messaggio)
  - `.agents/skills/git-commit/SKILL.md` (staging ed esecuzione di `git commit`)

## 8. Skills & External Guidelines
Consulta i file seguenti in `.agents/` quando pertinenti al task:
- `.agents/rules/graphify.md` — Regola sempre attiva: usa `graphify query/path/explain` per domande su architettura/codebase ed esegui `graphify update .` dopo modifiche al codice.
- `.agents/skills/graphify/SKILL.md` — Carica per analisi strutturali del codebase o aggiornamento del grafo `graphify-out/`.
- `.agents/workflows/graphify.md` — Workflow di supporto per Graphify.
- `.agents/skills/conventional-commit/SKILL.md` — Carica prima di generare o proporre messaggi di commit.
- `.agents/skills/git-commit/SKILL.md` — Carica prima di creare commit Git (non usare per push, PR o rebase).
- `.agents/skills/github-actions-hardening/SKILL.md` — Carica prima di scrivere, modificare o revisionare workflow in `.github/workflows/*.yml`.
