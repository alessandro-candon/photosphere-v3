import { computed } from 'vue'
import { createI18n } from 'vue-i18n'
import type { SupportedLocale } from '../constants'
import { useSettingsStore } from '../stores/settings'
import { en, type MessageSchema } from './locales/en'
import { it } from './locales/it'

export type { MessageSchema } from './locales/en'

export const createPhotosphereI18n = (initialLocale: SupportedLocale = 'en') =>
  createI18n<[MessageSchema], SupportedLocale, false>({
    legacy: false,
    globalInjection: true,
    locale: initialLocale,
    fallbackLocale: 'en',
    messages: {
      en,
      it,
    },
  })

let sharedI18n: ReturnType<typeof createPhotosphereI18n> | null = null

export const getSharedI18n = () => {
  if (!sharedI18n) {
    sharedI18n = createPhotosphereI18n('en')
  }
  return sharedI18n
}

export const useAppI18n = () => {
  const i18n = getSharedI18n()
  const settingsStore = useSettingsStore()

  if (i18n.global.locale.value !== settingsStore.locale) {
    i18n.global.locale.value = settingsStore.locale
  }

  const locale = computed<SupportedLocale>(() => settingsStore.locale)

  const t = (key: string, paramsOrPlural?: Record<string, unknown> | number, plural?: number) => {
    if (i18n.global.locale.value !== settingsStore.locale) {
      i18n.global.locale.value = settingsStore.locale
    }
    const globalTranslator = i18n.global as unknown as {
      t: (k: string, ...args: unknown[]) => string
    }
    if (typeof paramsOrPlural === 'number') {
      return globalTranslator.t(key, paramsOrPlural)
    }
    if (paramsOrPlural !== undefined && plural !== undefined) {
      return globalTranslator.t(key, paramsOrPlural, plural)
    }
    if (paramsOrPlural !== undefined) {
      return globalTranslator.t(key, paramsOrPlural)
    }
    return globalTranslator.t(key)
  }

  return {
    t,
    locale,
  }
}
