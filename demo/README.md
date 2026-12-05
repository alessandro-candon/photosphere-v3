# Photosphere Static Demo

Standalone **100% static** demo of Photosphere v3 built as a Nuxt 4 Layer extending [`../ssr`](../ssr).

## Key Characteristics

- **Purely static (`ssr: false` + `nuxt generate`)**: outputs a static SPA to `demo/.output/public/` deployable on GitHub Pages, Netlify, Cloudflare Pages, S3, or any static file server.
- **No Firebase Auth**: Firebase SDK is excluded from the bundle; the demo auto-authenticates as `demo@photosphere.local` with admin & album editor capabilities.
- **No GCS / Backend required**: all media and bilingual JSON databases live locally in `demo/public/`. Album edits and deletion marks persist in browser `localStorage` and can be reset via **Settings → Refresh Database**.
- **Automatically stays in sync with `ssr/`**: inherits all pages, components, layouts, stores, CSS, and i18n from `../ssr/app/` via `extends: ['../ssr']`, and shares pure filter/index/heatmap/suggestion logic via `../ssr/shared/`.

## Commands

```bash
# Install dependencies
make demo-setup

# Run locally (http://localhost:3001)
make demo-dev

# Generate static site (demo/.output/public/)
make demo-build

# Preview static build
make demo-preview

# Run demo unit tests + type-check
make demo-test

# Regenerate optimized local media & JSON from resources/
make demo-data
```

## Subpath Deployment (e.g. GitHub Pages)

```bash
NUXT_APP_BASE_URL=/photosphere-v3/ make demo-build
```
