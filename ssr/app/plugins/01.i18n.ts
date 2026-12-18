import { watch } from 'vue'
import { defineNuxtPlugin } from '#imports'
import { getSharedI18n } from '../i18n'
import { applyDocumentLang, useSettingsStore } from '../stores/settings'

export default defineNuxtPlugin((nuxtApp) => {
  const settingsStore = useSettingsStore()
  const i18n = getSharedI18n()

  i18n.global.locale.value = settingsStore.locale
  applyDocumentLang(settingsStore.locale)

  nuxtApp.vueApp.use(i18n)

  watch(
    () => settingsStore.locale,
    (nextLocale) => {
      i18n.global.locale.value = nextLocale
      applyDocumentLang(nextLocale)
    },
    { immediate: true }
  )
})
