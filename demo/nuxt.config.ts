import { dirname, normalize, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineNuxtConfig } from 'nuxt/config'

const demoRoot = dirname(fileURLToPath(import.meta.url))
const ssrRoot = resolve(demoRoot, '../ssr')
const ssrServerDir = normalize(resolve(ssrRoot, 'server'))

const stripTsExt = (p: string): string => normalize(p).replace(/\.(ts|mts|js|mjs)$/, '')

const MODULE_OVERRIDES = new Map<string, string>([
  [
    stripTsExt(resolve(ssrRoot, 'app/composables/usePhotosphereApi')),
    resolve(demoRoot, 'app/composables/usePhotosphereApi.ts'),
  ],
  [
    stripTsExt(resolve(ssrRoot, 'app/composables/useFirebaseAuth')),
    resolve(demoRoot, 'app/composables/useFirebaseAuth.ts'),
  ],
  [
    stripTsExt(resolve(ssrRoot, 'app/plugins/firebase.client')),
    resolve(demoRoot, 'app/plugins/demo-auth.client.ts'),
  ],
])

const ALIAS_OVERRIDES = new Map<string, string>([
  ['~/composables/usePhotosphereApi', resolve(demoRoot, 'app/composables/usePhotosphereApi.ts')],
  ['@/composables/usePhotosphereApi', resolve(demoRoot, 'app/composables/usePhotosphereApi.ts')],
  ['~/composables/useFirebaseAuth', resolve(demoRoot, 'app/composables/useFirebaseAuth.ts')],
  ['@/composables/useFirebaseAuth', resolve(demoRoot, 'app/composables/useFirebaseAuth.ts')],
  ['~/plugins/firebase.client', resolve(demoRoot, 'app/plugins/demo-auth.client.ts')],
  ['@/plugins/firebase.client', resolve(demoRoot, 'app/plugins/demo-auth.client.ts')],
])

const demoModuleOverridePlugin = () => ({
  name: 'photosphere-demo-module-overrides',
  enforce: 'pre' as const,
  resolveId(source: string, importer?: string) {
    const cleanSource = source.split('?')[0] || source
    const normalizedAlias = cleanSource.replace(/\.(ts|mts|js|mjs)$/, '')
    const aliasMatch = ALIAS_OVERRIDES.get(normalizedAlias)
    if (aliasMatch) {
      return aliasMatch
    }

    if (cleanSource.startsWith('.') && importer) {
      const cleanImporter = importer.split('?')[0] || importer
      const candidate = stripTsExt(resolve(dirname(cleanImporter), cleanSource))
      const match = MODULE_OVERRIDES.get(candidate)
      if (match) {
        return match
      }
    }

    const directMatch = MODULE_OVERRIDES.get(stripTsExt(cleanSource))
    if (directMatch) {
      return directMatch
    }

    return null
  },
})

const isSsrServerPath = (value: unknown): boolean => {
  if (typeof value !== 'string') return false
  return normalize(value).startsWith(ssrServerDir)
}

export default defineNuxtConfig({
  extends: ['../ssr'],
  ssr: false,
  devtools: { enabled: false },
  alias: {
    '#shared': resolve(ssrRoot, 'shared'),
  },
  app: {
    baseURL: process.env.NUXT_APP_BASE_URL || '/',
    head: {
      title: 'Photosphere Demo',
      meta: [
        {
          key: 'apple-mobile-web-app-title',
          name: 'apple-mobile-web-app-title',
          content: 'Photosphere Demo',
        },
      ],
    },
  },
  runtimeConfig: {
    public: {
      demoMode: true,
      defaultLang: 'en',
      firebase: {
        apiKey: '',
        authDomain: '',
        projectId: '',
        storageBucket: '',
        appId: '',
      },
    },
  },
  vite: {
    resolve: {
      dedupe: ['vue', 'vue-router', 'pinia', 'vue-i18n', 'reka-ui', 'lucide-vue-next'],
    },
    plugins: [demoModuleOverridePlugin()],
  },
  nitro: {
    preset: 'static',
    prerender: {
      routes: ['/'],
      crawlLinks: false,
    },
  },
  hooks: {
    'app:resolve'(app) {
      app.plugins = app.plugins.filter(
        (plugin) => stripTsExt(plugin.src) !== stripTsExt(resolve(ssrRoot, 'app/plugins/firebase.client'))
      )
    },
    'nitro:config'(nitroConfig) {
      if (Array.isArray(nitroConfig.scanDirs)) {
        nitroConfig.scanDirs = nitroConfig.scanDirs.filter((dir) => !isSsrServerPath(dir))
      }
      if (Array.isArray(nitroConfig.plugins)) {
        nitroConfig.plugins = nitroConfig.plugins.filter((plugin) => !isSsrServerPath(plugin))
      }
      if (Array.isArray(nitroConfig.handlers)) {
        nitroConfig.handlers = nitroConfig.handlers.filter(
          (handler) => !isSsrServerPath(handler?.handler)
        )
      }
    },
  },
})
