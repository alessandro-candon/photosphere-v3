<template>
  <div
    v-if="selectedCount > 0"
    class="fixed inset-x-3 bottom-20 z-40 mx-auto flex max-w-xl items-center justify-between gap-2 rounded-xl border border-border bg-surface-elevated px-4 py-2.5 shadow-lg md:bottom-5"
  >
    <div class="flex items-center gap-2">
      <Badge variant="default">
        {{ t('gallery.selection.selectedCount', { count: selectedCount }) }}
      </Badge>
    </div>

    <div class="flex flex-wrap items-center gap-2">
      <Button
        v-if="mode === 'gallery'"
        size="sm"
        :disabled="submitting"
        @click="emit('add-to-album')"
      >
        <FolderPlus class="h-4 w-4" />
        <span>{{ t('gallery.selection.addToAlbum') }}</span>
      </Button>

      <Button
        v-else
        variant="destructive"
        size="sm"
        :disabled="submitting"
        @click="emit('remove-from-album')"
      >
        <Trash2 class="h-4 w-4" />
        <span>{{ t('gallery.selection.removeFromAlbum') }}</span>
      </Button>

      <Button variant="destructive" size="sm" :disabled="submitting" @click="emit('mark-delete')">
        <Trash2 class="h-4 w-4" />
        <span>{{ t('gallery.selection.markForDeletion') }}</span>
      </Button>

      <Button variant="outline" size="sm" :disabled="submitting" @click="emit('unmark-delete')">
        <RotateCcw class="h-4 w-4" />
        <span>{{ t('gallery.selection.restore') }}</span>
      </Button>

      <Button variant="ghost" size="sm" :disabled="submitting" @click="emit('clear')">
        <X class="h-4 w-4" />
        <span>{{ t('gallery.selection.clear') }}</span>
      </Button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { FolderPlus, RotateCcw, Trash2, X } from 'lucide-vue-next'
import { useAppI18n } from '../../i18n'
import Badge from '../ui/Badge.vue'
import Button from '../ui/Button.vue'

const { t } = useAppI18n()

withDefaults(
  defineProps<{
    selectedCount: number
    mode: 'gallery' | 'album'
    submitting?: boolean
  }>(),
  {
    submitting: false,
  }
)

const emit = defineEmits<{
  'add-to-album': []
  'remove-from-album': []
  'mark-delete': []
  'unmark-delete': []
  clear: []
}>()
</script>
