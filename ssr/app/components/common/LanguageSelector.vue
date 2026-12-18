<template>
  <Select
    :id="id"
    :model-value="modelValue"
    :disabled="disabled"
    :aria-label="t('common.languageSelectorAria')"
    @update:model-value="emit('update:modelValue', $event)"
  >
    <option v-for="entry in options" :key="entry.code" :value="entry.code">
      {{ entry.label }} ({{ entry.code }})
    </option>
  </Select>
</template>

<script setup lang="ts">
import { useAppI18n } from '../../i18n'
import Select from '../ui/Select.vue'

const { t } = useAppI18n()

withDefaults(
  defineProps<{
    id?: string
    modelValue: string
    options: readonly { code: string; label: string }[]
    disabled?: boolean
  }>(),
  {
    id: undefined,
    disabled: false,
  }
)

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()
</script>
