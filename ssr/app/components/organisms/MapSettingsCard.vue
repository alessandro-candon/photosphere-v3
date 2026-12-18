<template>
  <SettingsSectionCard
    :title="t('settings.mapSettings.title')"
    :description="t('settings.mapSettings.description')"
  >
    <div class="space-y-5">
      <div class="grid gap-4 sm:grid-cols-2">
        <div class="space-y-1.5">
          <label for="map-basemap-select" class="block text-sm font-medium text-foreground">
            {{ t('settings.mapSettings.basemapLabel') }}
          </label>
          <Select
            id="map-basemap-select"
            :model-value="map.basemap"
            @update:model-value="onBasemapChange"
          >
            <option value="dark">{{ t('settings.mapSettings.basemapDark') }}</option>
            <option value="light">{{ t('settings.mapSettings.basemapLight') }}</option>
            <option value="satellite">{{ t('settings.mapSettings.basemapSatellite') }}</option>
          </Select>
          <p class="text-xs text-muted-foreground">
            {{ t('settings.mapSettings.basemapHelp') }}
          </p>
        </div>

        <div class="space-y-1.5">
          <label for="map-datamode-select" class="block text-sm font-medium text-foreground">
            {{ t('settings.mapSettings.dataModeLabel') }}
          </label>
          <Select
            id="map-datamode-select"
            :model-value="map.dataMode"
            @update:model-value="onDataModeChange"
          >
            <option value="geohash">{{ t('settings.mapSettings.dataModeGeohash') }}</option>
            <option value="raw">{{ t('settings.mapSettings.dataModeRaw') }}</option>
          </Select>
          <p class="text-xs text-muted-foreground">
            {{ t('settings.mapSettings.dataModeHelp') }}
          </p>
        </div>
      </div>

      <div
        class="flex items-center justify-between gap-3 rounded-lg border border-border bg-muted/30 px-3.5 py-2.5"
      >
        <div class="space-y-0.5">
          <label for="map-dynamic-radius" class="block text-sm font-medium text-foreground">
            {{ t('settings.mapSettings.dynamicRadiusLabel') }}
          </label>
          <p class="text-xs text-muted-foreground">
            {{ t('settings.mapSettings.dynamicRadiusHelp') }}
          </p>
        </div>
        <input
          id="map-dynamic-radius"
          :checked="map.dynamicRadius"
          type="checkbox"
          class="h-4 w-4 accent-primary cursor-pointer"
          @change="onDynamicRadiusChange"
        />
      </div>

      <div class="grid gap-4 sm:grid-cols-2">
        <div class="space-y-1.5">
          <div class="flex items-center justify-between text-sm">
            <label for="map-base-radius" class="font-medium text-foreground">
              {{ t('settings.mapSettings.baseRadiusLabel') }}
            </label>
            <span class="font-mono text-xs text-muted-foreground">
              {{ t('settings.mapSettings.pxValue', { value: map.baseRadius }) }}
            </span>
          </div>
          <input
            id="map-base-radius"
            :value="map.baseRadius"
            type="range"
            min="5"
            max="45"
            step="1"
            class="w-full accent-primary cursor-pointer"
            @input="onBaseRadiusInput"
          />
          <div class="flex justify-between text-[11px] text-muted-foreground">
            <span>{{ t('settings.mapSettings.pxValue', { value: 5 }) }}</span>
            <span>{{ t('settings.mapSettings.pxValue', { value: 45 }) }}</span>
          </div>
        </div>

        <div class="space-y-1.5">
          <div class="flex items-center justify-between text-sm">
            <label for="map-blur" class="font-medium text-foreground">
              {{ t('settings.mapSettings.blurLabel') }}
            </label>
            <span class="font-mono text-xs text-muted-foreground">
              {{ t('settings.mapSettings.pxValue', { value: map.blur }) }}
            </span>
          </div>
          <input
            id="map-blur"
            :value="map.blur"
            type="range"
            min="5"
            max="35"
            step="1"
            class="w-full accent-primary cursor-pointer"
            @input="onBlurInput"
          />
          <div class="flex justify-between text-[11px] text-muted-foreground">
            <span>{{ t('settings.mapSettings.pxValue', { value: 5 }) }}</span>
            <span>{{ t('settings.mapSettings.pxValue', { value: 35 }) }}</span>
          </div>
        </div>

        <div class="space-y-1.5">
          <div class="flex items-center justify-between text-sm">
            <label for="map-max-intensity" class="font-medium text-foreground">
              {{ t('settings.mapSettings.maxIntensityLabel') }}
            </label>
            <span class="font-mono text-xs text-muted-foreground">
              {{ map.maxIntensity.toFixed(1) }}
            </span>
          </div>
          <input
            id="map-max-intensity"
            :value="map.maxIntensity"
            type="range"
            min="0.5"
            max="10"
            step="0.1"
            class="w-full accent-primary cursor-pointer"
            @input="onMaxIntensityInput"
          />
          <div class="flex justify-between text-[11px] text-muted-foreground">
            <span>0.5</span>
            <span>10.0</span>
          </div>
        </div>

        <div class="space-y-1.5">
          <label for="map-max-inspect" class="block text-sm font-medium text-foreground">
            {{ t('settings.mapSettings.maxInspectLabel') }}
          </label>
          <Input
            id="map-max-inspect"
            :model-value="String(map.maxInspectResults)"
            type="number"
            min="10"
            max="200"
            step="1"
            @update:model-value="onMaxInspectChange"
          />
        </div>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-3 pt-1">
        <Button type="button" variant="outline" @click="handleReset">
          <RotateCcw class="h-4 w-4" />
          <span>{{ t('settings.mapSettings.resetDefaults') }}</span>
        </Button>

        <div
          v-if="toastMessage"
          role="status"
          aria-live="polite"
          class="inline-flex items-center gap-1.5 rounded-lg border border-primary/30 bg-primary/10 px-3 py-1.5 text-xs font-medium text-primary"
        >
          <Check class="h-3.5 w-3.5" />
          <span>{{ toastMessage }}</span>
        </div>
      </div>
    </div>
  </SettingsSectionCard>
</template>

<script setup lang="ts">
import { onBeforeUnmount, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { Check, RotateCcw } from 'lucide-vue-next'
import SettingsSectionCard from './SettingsSectionCard.vue'
import Button from '../ui/Button.vue'
import Input from '../ui/Input.vue'
import Select from '../ui/Select.vue'
import { useAppI18n } from '../../i18n'
import { useSettingsStore } from '../../stores/settings'
import type { BasemapStyle, HeatmapDataMode } from '../../types'

const settingsStore = useSettingsStore()
const { map } = storeToRefs(settingsStore)
const { t } = useAppI18n()

const toastMessage = ref('')
let toastTimer: ReturnType<typeof setTimeout> | null = null

const showToast = (message: string) => {
  toastMessage.value = message
  if (toastTimer) {
    clearTimeout(toastTimer)
  }
  toastTimer = setTimeout(() => {
    toastMessage.value = ''
  }, 3000)
}

const onBasemapChange = (value: string) => {
  if (value === 'dark' || value === 'light' || value === 'satellite') {
    settingsStore.updateMapSettings({ basemap: value as BasemapStyle })
  }
}

const onDataModeChange = (value: string) => {
  if (value === 'geohash' || value === 'raw') {
    settingsStore.updateMapSettings({ dataMode: value as HeatmapDataMode })
  }
}

const onDynamicRadiusChange = (event: Event) => {
  const target = event.target as HTMLInputElement | null
  if (target) {
    settingsStore.updateMapSettings({ dynamicRadius: target.checked })
  }
}

const onBaseRadiusInput = (event: Event) => {
  const target = event.target as HTMLInputElement | null
  const num = Number(target?.value)
  if (Number.isFinite(num)) {
    settingsStore.updateMapSettings({ baseRadius: num })
  }
}

const onBlurInput = (event: Event) => {
  const target = event.target as HTMLInputElement | null
  const num = Number(target?.value)
  if (Number.isFinite(num)) {
    settingsStore.updateMapSettings({ blur: num })
  }
}

const onMaxIntensityInput = (event: Event) => {
  const target = event.target as HTMLInputElement | null
  const num = Number(target?.value)
  if (Number.isFinite(num)) {
    settingsStore.updateMapSettings({ maxIntensity: num })
  }
}

const onMaxInspectChange = (value: string | number) => {
  const num = Number(value)
  if (Number.isFinite(num)) {
    settingsStore.updateMapSettings({ maxInspectResults: num })
  }
}

const handleReset = () => {
  settingsStore.resetMapSettings()
  showToast(t('settings.mapSettings.resetToast'))
}

onBeforeUnmount(() => {
  if (toastTimer) {
    clearTimeout(toastTimer)
  }
})
</script>
