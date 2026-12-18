import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import tailwindcss from '@tailwindcss/vite'
import { defineNuxtConfig } from 'nuxt/config'
import {
  isBuildWithoutConfig,
  isOfflineTestOrTypecheck,
  loadPhotosphereConfig,
  parseNonNegativeIntEnv,
  type PhotosphereConfig,
} from './server/utils/photosphere-config'
import { normalizeAllowedEmails } from './shared/constants'

const currentDir = dirname(fileURLToPath(import.meta.url))
const appBaseURL = (process.env.NUXT_APP_BASE_URL || '/').replace(/\/?$/, '/')
const skipConfigLoad = isOfflineTestOrTypecheck() || isBuildWithoutConfig()
const fileConfig: PhotosphereConfig | null = skipConfigLoad ? null : loadPhotosphereConfig()

const THEME_INIT_SCRIPT = `(function(){try{var raw=localStorage.getItem('photosphere_settings');var parsed=raw?JSON.parse(raw):null;var s=parsed&&parsed.theme;var l=parsed&&parsed.locale;var d=window.matchMedia('(prefers-color-scheme: dark)').matches;if(s==='dark'||s==='light'?s==='dark':d){document.documentElement.classList.add('dark')}else{document.documentElement.classList.remove('dark')}document.documentElement.lang=(l==='it'||l==='en')?l:'en'}catch(e){}})();`

export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },
  modules: ['@pinia/nuxt'],
  css: [resolve(currentDir, 'app/assets/main.css')],
  vite: {
    plugins: [tailwindcss()],
  },
  components: [
    { path: resolve(currentDir, 'app/components/ui'), pathPrefix: false },
    { path: resolve(currentDir, 'app/components/common'), pathPrefix: false },
    { path: resolve(currentDir, 'app/components/organisms'), pathPrefix: false },
  ],
  app: {
    head: {
      title: 'Photosphere',
      meta: [
        {
          key: 'theme-color-light',
          name: 'theme-color',
          content: '#ffffff',
          media: '(prefers-color-scheme: light)',
        },
        {
          key: 'theme-color-dark',
          name: 'theme-color',
          content: '#0b0f17',
          media: '(prefers-color-scheme: dark)',
        },
        {
          key: 'apple-mobile-web-app-title',
          name: 'apple-mobile-web-app-title',
          content: 'Photosphere',
        },
      ],
      link: [
        { rel: 'icon', href: `${appBaseURL}favicon.ico`, sizes: 'any' },
        {
          rel: 'icon',
          type: 'image/png',
          sizes: '32x32',
          href: `${appBaseURL}favicon-32x32.png`,
        },
        {
          rel: 'icon',
          type: 'image/png',
          sizes: '16x16',
          href: `${appBaseURL}favicon-16x16.png`,
        },
        {
          rel: 'apple-touch-icon',
          sizes: '180x180',
          href: `${appBaseURL}apple-touch-icon.png`,
        },
        { rel: 'manifest', href: `${appBaseURL}site.webmanifest` },
      ],
      script: [
        {
          innerHTML: THEME_INIT_SCRIPT,
          tagPosition: 'head',
        },
      ],
    },
  },
  typescript: {
    strict: true,
    typeCheck: false,
  },
  runtimeConfig: {
    public: {
      firebase: {
        apiKey: process.env.FIREBASE_API_KEY || fileConfig?.firebase.api_key || '',
        authDomain: process.env.FIREBASE_AUTH_DOMAIN || fileConfig?.firebase.auth_domain || '',
        projectId: process.env.FIREBASE_PROJECT_ID || fileConfig?.firebase.project_id || '',
        storageBucket:
          process.env.FIREBASE_STORAGE_BUCKET ||
          process.env.PHOTOSPHERE_MEDIA_BUCKET ||
          fileConfig?.firebase.storage_bucket ||
          '',
        appId: process.env.FIREBASE_APP_ID || fileConfig?.firebase.app_id || '',
      },
      defaultLang:
        process.env.NUXT_PUBLIC_DEFAULT_LANG ||
        fileConfig?.pipeline.default_lang ||
        (isBuildWithoutConfig() ? '' : 'en'),
    },
    storage: {
      mediaBucket: process.env.PHOTOSPHERE_MEDIA_BUCKET || fileConfig?.storage.media_bucket || '',
      dataBucket: process.env.PHOTOSPHERE_DATA_BUCKET || fileConfig?.storage.data_bucket || '',
      mountedVolumePath:
        process.env.PHOTOSPHERE_MOUNTED_VOLUME_PATH ||
        (isBuildWithoutConfig() ? '' : resolve(process.cwd(), '.photosphere-cache')),
    },
    mediaCache: {
      directoryName: 'media',
      maxCacheBytes: parseNonNegativeIntEnv(
        process.env.PHOTOSPHERE_MEDIA_CACHE_MAX_BYTES,
        2 * 1024 * 1024 * 1024
      ),
      maxCacheableVideoBytes: parseNonNegativeIntEnv(
        process.env.PHOTOSPHERE_MEDIA_CACHE_MAX_VIDEO_BYTES,
        100 * 1024 * 1024
      ),
    },
    location: {
      nominatimBaseUrl:
        process.env.PHOTOSPHERE_NOMINATIM_URL || 'https://nominatim.openstreetmap.org',
      minIntervalMs: Number(process.env.PHOTOSPHERE_LOCATION_RATE_LIMIT_MS) || 1000,
      timeoutMs: Number(process.env.PHOTOSPHERE_LOCATION_TIMEOUT_MS) || 5000,
      userAgent: process.env.PHOTOSPHERE_LOCATION_USER_AGENT || 'Photosphere-v3/1.0',
    },
    auth: {
      allowedEmails: process.env.ALLOWED_EMAILS
        ? normalizeAllowedEmails(process.env.ALLOWED_EMAILS)
        : (fileConfig?.auth.allowed_emails ?? []),
      adminEmail: (process.env.ADMIN_EMAIL || fileConfig?.auth.admin_email || '')
        .trim()
        .toLowerCase(),
      sessionSecret: process.env.PHOTOSPHERE_SESSION_SECRET || '',
    },
    database: {
      jsonFileName: 'photosphere_database_cloud.json',
      labelsJsonFileName: 'photosphere_image_labelling_database_cloud.json',
      captionsJsonFileName: 'photosphere_image_caption_database_cloud.json',
      albumsJsonFileName: 'photosphere_albums.json',
      deletedJsonFileName: 'photosphere_deleted.json',
    },
  },
})
