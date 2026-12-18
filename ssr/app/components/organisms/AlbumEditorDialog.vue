<template>
  <Dialog
    :open="open"
    :title="mode === 'create' ? t('albums.editor.createTitle') : t('albums.editor.renameTitle')"
    :description="
      mode === 'create'
        ? t('albums.editor.createDescription')
        : t('albums.editor.renameDescription')
    "
    @close="emit('close')"
  >
    <form class="space-y-4" @submit.prevent="onSubmit">
      <div class="space-y-1.5">
        <label for="album-name-input" class="text-xs font-medium text-muted-foreground">
          {{ t('albums.editor.nameLabel') }}
        </label>
        <Input
          id="album-name-input"
          v-model="nameInput"
          :placeholder="t('albums.editor.namePlaceholder')"
          :disabled="submitting"
        />
        <p v-if="validationError" class="text-xs text-destructive">
          {{ validationError }}
        </p>
      </div>

      <ErrorBanner v-if="error" :message="error" />

      <div class="flex flex-wrap justify-end gap-2">
        <Button variant="outline" :disabled="submitting" @click="emit('close')">
          {{ t('common.cancel') }}
        </Button>
        <Button type="submit" :disabled="submitting">
          {{
            submitting
              ? t('albums.editor.saving')
              : mode === 'create'
                ? t('common.create')
                : t('albums.editor.saveName')
          }}
        </Button>
      </div>
    </form>
  </Dialog>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useAppI18n } from '../../i18n'
import ErrorBanner from '../common/ErrorBanner.vue'
import Button from '../ui/Button.vue'
import Dialog from '../ui/Dialog.vue'
import Input from '../ui/Input.vue'

const { t } = useAppI18n()

const props = withDefaults(
  defineProps<{
    open: boolean
    mode: 'create' | 'rename'
    initialName?: string
    submitting: boolean
    error: string
  }>(),
  {
    initialName: '',
  }
)

const emit = defineEmits<{
  submit: [name: string]
  close: []
}>()

const nameInput = ref(props.initialName)
const validationError = ref('')

watch(
  () => [props.open, props.initialName],
  () => {
    nameInput.value = props.initialName || ''
    validationError.value = ''
  }
)

const onSubmit = () => {
  const clean = nameInput.value.trim()
  if (!clean) {
    validationError.value = t('albums.editor.emptyNameError')
    return
  }
  if (clean.length > 120) {
    validationError.value = t('albums.editor.maxLengthError')
    return
  }
  if (clean.includes('/') || clean.includes('\\')) {
    validationError.value = t('albums.editor.slashError')
    return
  }
  validationError.value = ''
  emit('submit', clean)
}
</script>
