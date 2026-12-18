<template>
  <Button
    variant="ghost"
    :size="showLabel ? 'default' : 'icon'"
    :aria-label="theme === 'dark' ? t('common.switchToLightTheme') : t('common.switchToDarkTheme')"
    @click="emit('toggle')"
  >
    <Sun v-if="theme === 'dark'" class="h-4 w-4" />
    <Moon v-else class="h-4 w-4" />
    <span v-if="showLabel">
      {{ theme === 'dark' ? t('common.lightMode') : t('common.darkMode') }}
    </span>
  </Button>
</template>

<script setup lang="ts">
import { Moon, Sun } from 'lucide-vue-next'
import { useAppI18n } from '../../i18n'
import Button from '../ui/Button.vue'

const { t } = useAppI18n()

withDefaults(
  defineProps<{
    theme: 'light' | 'dark'
    showLabel?: boolean
  }>(),
  {
    showLabel: false,
  }
)

const emit = defineEmits<{
  toggle: []
}>()
</script>
