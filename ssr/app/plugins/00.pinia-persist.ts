import type { Pinia } from 'pinia'
import { defineNuxtPlugin, useRuntimeConfig } from '#imports'
import { normalizeSupportedLocale } from '../constants'
import {
  applyDocumentLang,
  applyThemeClass,
  createSettingsPersistedStatePlugin,
  parseSettingsCookieHeader,
  useSettingsStore,
} from '../stores/settings'

export default defineNuxtPlugin((nuxtApp) => {
  const pinia = nuxtApp.$pinia as Pinia | undefined
  if (pinia) {
    pinia.use(createSettingsPersistedStatePlugin())
  }

  const settingsStore = useSettingsStore(pinia)

  if (import.meta.server) {
    const runtimeConfig = useRuntimeConfig()
    const fallbackLocale = normalizeSupportedLocale(runtimeConfig.public?.defaultLang, 'en')
    const event = nuxtApp.ssrContext?.event
    const cookieHeader =
      event?.headers?.get('cookie') ??
      (event?.node?.req?.headers?.cookie as string | undefined) ??
      undefined
    const fromCookie = parseSettingsCookieHeader(cookieHeader, fallbackLocale)
    if (fromCookie) {
      settingsStore.hydrateFromNormalizedState(fromCookie)
    } else {
      settingsStore.hydrateFromNormalizedState({
        locale: fallbackLocale,
        theme: 'dark',
        map: settingsStore.map,
      })
    }
  }

  if (import.meta.client) {
    settingsStore.hydrateFromStorage()
    applyThemeClass(settingsStore.theme)
    applyDocumentLang(settingsStore.locale)
    nuxtApp.hook('app:mounted', () => {
      settingsStore.hydrateFromStorage()
    })
  }
})
