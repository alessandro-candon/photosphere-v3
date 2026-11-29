<template>
  <Dialog :open="open" :title="title" :description="description" @close="emit('cancel')">
    <div class="mt-4 flex flex-wrap justify-end gap-2">
      <Button variant="outline" :disabled="submitting" @click="emit('cancel')">
        {{ t('common.cancel') }}
      </Button>
      <Button
        :variant="destructive ? 'destructive' : 'default'"
        :disabled="submitting"
        @click="emit('confirm')"
      >
        {{ submitting ? t('common.working') : confirmLabel || t('common.confirm') }}
      </Button>
    </div>
  </Dialog>
</template>

<script setup lang="ts">
import { useAppI18n } from '../../i18n'
import Button from '../ui/Button.vue'
import Dialog from '../ui/Dialog.vue'

const { t } = useAppI18n()

withDefaults(
  defineProps<{
    open: boolean
    title: string
    description?: string
    confirmLabel?: string
    destructive?: boolean
    submitting?: boolean
  }>(),
  {
    description: undefined,
    confirmLabel: undefined,
    destructive: false,
    submitting: false,
  }
)

const emit = defineEmits<{
  confirm: []
  cancel: []
}>()
</script>
