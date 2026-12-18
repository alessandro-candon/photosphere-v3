<template>
  <div>
    <PageHeader
      :title="t('settings.title')"
      :description="t('settings.description')"
      hide-title-on-mobile
    />

    <div class="max-w-3xl space-y-4">
      <SettingsSectionCard
        :title="t('settings.appearance.title')"
        :description="t('settings.appearance.description')"
      >
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div class="text-sm text-foreground">
            {{ t('settings.appearance.currentTheme') }}
            <strong class="capitalize">{{ t(`common.themes.${theme}`) }}</strong>
          </div>
          <ThemeToggle :theme="theme" show-label @toggle="settingsStore.toggleTheme" />
        </div>
      </SettingsSectionCard>

      <SettingsSectionCard
        :title="t('settings.language.title')"
        :description="t('settings.language.description')"
      >
        <div class="max-w-xs">
          <LanguageSelector
            id="settings-lang-select"
            :model-value="locale"
            :options="SUPPORTED_LANGUAGES"
            @update:model-value="settingsStore.setLocale"
          />
        </div>
      </SettingsSectionCard>

      <MapSettingsCard />

      <SettingsSectionCard
        :title="t('settings.account.title')"
        :description="t('settings.account.description')"
      >
        <div class="flex flex-wrap items-center justify-between gap-3">
          <div class="space-y-1">
            <p class="text-sm font-medium text-foreground">
              {{ userEmail || t('auth.signedIn') }}
            </p>
            <div class="flex flex-wrap items-center gap-1.5">
              <Badge :variant="isAdmin ? 'default' : 'secondary'">
                {{ isAdmin ? t('auth.admin') : t('auth.allowlistedUser') }}
              </Badge>
              <Badge v-if="canEditAlbums" variant="outline">{{ t('auth.albumEditor') }}</Badge>
            </div>
          </div>

          <Button variant="outline" @click="logout">
            <LogOut class="h-4 w-4" />
            <span>{{ t('nav.signOut') }}</span>
          </Button>
        </div>
      </SettingsSectionCard>

      <AdminRefreshCard
        v-if="isAdmin"
        :refreshing="refreshing"
        :status-message="statusMsg"
        :error="errorMsg"
        :error-request-id="errorRequestId"
        :last-result="lastResult"
        @refresh="handleRefresh"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { storeToRefs } from 'pinia'
import { LogOut } from 'lucide-vue-next'
import LanguageSelector from '../components/common/LanguageSelector.vue'
import ThemeToggle from '../components/common/ThemeToggle.vue'
import AdminRefreshCard from '../components/organisms/AdminRefreshCard.vue'
import MapSettingsCard from '../components/organisms/MapSettingsCard.vue'
import PageHeader from '../components/organisms/PageHeader.vue'
import SettingsSectionCard from '../components/organisms/SettingsSectionCard.vue'
import Badge from '../components/ui/Badge.vue'
import Button from '../components/ui/Button.vue'
import { useFirebaseAuth } from '../composables/useFirebaseAuth'
import { PhotosphereApiError, usePhotosphereApi } from '../composables/usePhotosphereApi'
import { SUPPORTED_LANGUAGES } from '../constants'
import { useAppI18n } from '../i18n'
import { useAuthStore } from '../stores/auth'
import { useSettingsStore } from '../stores/settings'
import type { RefreshDatabaseResponse } from '../types'

const authStore = useAuthStore()
const settingsStore = useSettingsStore()
const { t } = useAppI18n()
const { isAdmin, canEditAlbums, userEmail } = storeToRefs(authStore)
const { locale, theme } = storeToRefs(settingsStore)
const { logout } = useFirebaseAuth()
const { refreshDatabase } = usePhotosphereApi()

const refreshing = ref(false)
const statusMsg = ref('')
const errorMsg = ref('')
const errorRequestId = ref<string | undefined>(undefined)
const lastResult = ref<RefreshDatabaseResponse | null>(null)

const handleRefresh = async () => {
  refreshing.value = true
  statusMsg.value = ''
  errorMsg.value = ''
  errorRequestId.value = undefined
  try {
    const res = await refreshDatabase()
    lastResult.value = res
    statusMsg.value = t('settings.admin.refreshSuccess', {
      records: res.totalRecords,
      albums: res.totalAlbums,
      lang: res.lang,
    })
  } catch (error) {
    errorMsg.value = error instanceof Error ? error.message : t('errors.refreshDatabase')
    errorRequestId.value = error instanceof PhotosphereApiError ? error.requestId : undefined
  } finally {
    refreshing.value = false
  }
}
</script>
