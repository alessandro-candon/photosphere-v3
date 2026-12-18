import { defineStore } from 'pinia'
import { createPersistedState, type StorageLike } from 'pinia-plugin-persistedstate'
import { ref } from 'vue'
import { useRuntimeConfig } from '#imports'
import {
  DEFAULT_WORLD_HEATMAP_SETTINGS,
  validateAndMergeMapSettings,
  type ThemeMode,
} from '../composables/useMapSettings'
import { normalizeSupportedLocale, type SupportedLocale } from '../constants'
import type { WorldHeatmapSettings } from '../types'

export const SETTINGS_STORAGE_KEY = 'photosphere_settings'
const COOKIE_MAX_AGE_SECONDS = 60 * 60 * 24 * 365

export interface PersistedSettingsPayload {
  locale: SupportedLocale
  theme: ThemeMode
  map: WorldHeatmapSettings
}

const isBrowserDom = (): boolean => typeof document !== 'undefined'

export const applyThemeClass = (mode: ThemeMode): void => {
  if (!isBrowserDom()) return
  if (mode === 'dark') {
    document.documentElement.classList.add('dark')
  } else {
    document.documentElement.classList.remove('dark')
  }
}

export const applyDocumentLang = (locale: SupportedLocale): void => {
  if (!isBrowserDom()) return
  document.documentElement.lang = locale
}

const resolveSystemDefaultTheme = (): ThemeMode => {
  if (
    typeof window !== 'undefined' &&
    typeof window.matchMedia === 'function' &&
    window.matchMedia('(prefers-color-scheme: dark)').matches
  ) {
    return 'dark'
  }
  return typeof window === 'undefined' ? 'dark' : 'light'
}

export const normalizePersistedSettings = (
  raw: unknown,
  fallbackLocale: SupportedLocale = 'en'
): PersistedSettingsPayload => {
  const obj =
    raw && typeof raw === 'object' && !Array.isArray(raw) ? (raw as Record<string, unknown>) : null

  const locale = normalizeSupportedLocale(obj?.locale, fallbackLocale)
  const theme: ThemeMode =
    obj?.theme === 'light' || obj?.theme === 'dark' ? obj.theme : resolveSystemDefaultTheme()
  const map = validateAndMergeMapSettings(obj?.map, theme)

  return {
    locale,
    theme,
    map,
  }
}

export const parseSettingsCookieHeader = (
  cookieHeader: string | undefined | null,
  fallbackLocale: SupportedLocale = 'en'
): PersistedSettingsPayload | null => {
  if (!cookieHeader) return null
  const prefix = `${SETTINGS_STORAGE_KEY}=`
  const parts = cookieHeader.split(';')
  for (const part of parts) {
    const trimmed = part.trim()
    if (!trimmed.startsWith(prefix)) continue
    const encoded = trimmed.slice(prefix.length)
    if (!encoded) return null
    try {
      const decoded = decodeURIComponent(encoded)
      return normalizePersistedSettings(JSON.parse(decoded) as unknown, fallbackLocale)
    } catch {
      return null
    }
  }
  return null
}

const writeSettingsCookie = (payload: PersistedSettingsPayload): void => {
  if (!isBrowserDom()) return
  try {
    const encoded = encodeURIComponent(JSON.stringify(payload))
    document.cookie = `${SETTINGS_STORAGE_KEY}=${encoded}; Path=/; Max-Age=${COOKIE_MAX_AGE_SECONDS}; SameSite=Lax`
  } catch {
    // Ignore cookie write errors in restricted browsing modes
  }
}

export const readPersistedSettingsFromStorage = (
  fallbackLocale: SupportedLocale = 'en'
): PersistedSettingsPayload => {
  if (typeof localStorage === 'undefined') {
    return normalizePersistedSettings(null, fallbackLocale)
  }
  try {
    const raw = localStorage.getItem(SETTINGS_STORAGE_KEY)
    if (!raw) {
      return normalizePersistedSettings(null, fallbackLocale)
    }
    return normalizePersistedSettings(JSON.parse(raw) as unknown, fallbackLocale)
  } catch {
    return normalizePersistedSettings(null, fallbackLocale)
  }
}

export const writePersistedSettingsToStorage = (payload: PersistedSettingsPayload): void => {
  if (typeof localStorage !== 'undefined') {
    try {
      localStorage.setItem(SETTINGS_STORAGE_KEY, JSON.stringify(payload))
    } catch {
      // Ignore quota or storage errors in restricted browsing modes
    }
  }
  writeSettingsCookie(payload)
}

const createSafeSettingsStorage = (): StorageLike => ({
  getItem: (key: string) => {
    if (typeof localStorage === 'undefined') return null
    try {
      return localStorage.getItem(key)
    } catch {
      return null
    }
  },
  setItem: (key: string, value: string) => {
    if (typeof localStorage !== 'undefined') {
      try {
        localStorage.setItem(key, value)
      } catch {
        // Ignore quota or storage errors
      }
    }
    if (key === SETTINGS_STORAGE_KEY && isBrowserDom()) {
      try {
        document.cookie = `${SETTINGS_STORAGE_KEY}=${encodeURIComponent(value)}; Path=/; Max-Age=${COOKIE_MAX_AGE_SECONDS}; SameSite=Lax`
      } catch {
        // Ignore cookie write errors
      }
    }
  },
})

export const createSettingsPersistedStatePlugin = () =>
  createPersistedState({
    storage: createSafeSettingsStorage(),
  })

const resolveRuntimeFallbackLocale = (): SupportedLocale => {
  try {
    const runtimeConfig = useRuntimeConfig()
    return normalizeSupportedLocale(runtimeConfig.public?.defaultLang, 'en')
  } catch {
    return 'en'
  }
}

export const useSettingsStore = defineStore(
  'settings',
  () => {
    const defaultLocale = resolveRuntimeFallbackLocale()
    const initial = readPersistedSettingsFromStorage(defaultLocale)

    const locale = ref<SupportedLocale>(initial.locale)
    const theme = ref<ThemeMode>(initial.theme)
    const map = ref<WorldHeatmapSettings>({ ...initial.map })

    const currentPayload = (): PersistedSettingsPayload => ({
      locale: locale.value,
      theme: theme.value,
      map: { ...map.value },
    })

    const persistCurrentState = (): void => {
      writePersistedSettingsToStorage(currentPayload())
    }

    const setLocale = (nextLocale: string): SupportedLocale => {
      const normalized = normalizeSupportedLocale(nextLocale, 'en')
      locale.value = normalized
      applyDocumentLang(normalized)
      persistCurrentState()
      return normalized
    }

    const setTheme = (mode: ThemeMode): ThemeMode => {
      const nextTheme: ThemeMode = mode === 'light' ? 'light' : 'dark'
      theme.value = nextTheme
      applyThemeClass(nextTheme)

      if (map.value.basemap === 'dark' || map.value.basemap === 'light') {
        map.value = {
          ...map.value,
          basemap: nextTheme,
        }
      }

      persistCurrentState()
      return nextTheme
    }

    const toggleTheme = (): ThemeMode => {
      return setTheme(theme.value === 'dark' ? 'light' : 'dark')
    }

    const updateMapSettings = (
      partial: Partial<WorldHeatmapSettings>,
      options: { syncTheme?: boolean } = { syncTheme: true }
    ): WorldHeatmapSettings => {
      const merged = validateAndMergeMapSettings({ ...map.value, ...partial }, theme.value)
      map.value = merged

      if (
        options.syncTheme !== false &&
        (merged.basemap === 'dark' || merged.basemap === 'light') &&
        theme.value !== merged.basemap
      ) {
        theme.value = merged.basemap
        applyThemeClass(merged.basemap)
      }

      persistCurrentState()
      return merged
    }

    const resetMapSettings = (): WorldHeatmapSettings => {
      const defaults = validateAndMergeMapSettings(
        {
          ...DEFAULT_WORLD_HEATMAP_SETTINGS,
          basemap: theme.value === 'light' ? 'light' : 'dark',
        },
        theme.value
      )
      map.value = defaults
      persistCurrentState()
      return defaults
    }

    const hydrateFromNormalizedState = (raw: unknown): PersistedSettingsPayload => {
      const normalized = normalizePersistedSettings(raw, resolveRuntimeFallbackLocale())
      locale.value = normalized.locale
      theme.value = normalized.theme
      map.value = { ...normalized.map }
      applyThemeClass(normalized.theme)
      applyDocumentLang(normalized.locale)
      persistCurrentState()
      return normalized
    }

    const hydrateFromStorage = (): PersistedSettingsPayload => {
      if (typeof localStorage === 'undefined') {
        return currentPayload()
      }
      try {
        const raw = localStorage.getItem(SETTINGS_STORAGE_KEY)
        if (!raw) {
          applyThemeClass(theme.value)
          applyDocumentLang(locale.value)
          return currentPayload()
        }
        try {
          return hydrateFromNormalizedState(JSON.parse(raw) as unknown)
        } catch {
          return hydrateFromNormalizedState(null)
        }
      } catch {
        return currentPayload()
      }
    }

    return {
      locale,
      theme,
      map,
      setLocale,
      setTheme,
      toggleTheme,
      updateMapSettings,
      resetMapSettings,
      hydrateFromNormalizedState,
      hydrateFromStorage,
    }
  },
  {
    persist: {
      key: SETTINGS_STORAGE_KEY,
      pick: ['locale', 'theme', 'map'],
      afterHydrate: (ctx) => {
        const store = ctx.store as ReturnType<typeof useSettingsStore>
        store.hydrateFromNormalizedState(ctx.store.$state)
      },
    },
  }
)
