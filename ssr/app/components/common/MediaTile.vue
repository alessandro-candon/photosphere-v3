<template>
  <div
    :class="[
      'group relative h-full w-full overflow-hidden rounded-sm bg-muted transition-all cursor-pointer select-none',
      selected ? 'ring-3 ring-primary ring-offset-2 ring-offset-background' : '',
    ]"
    role="button"
    tabindex="0"
    :aria-label="
      selecting
        ? t('gallery.tile.selectItem', { name: item.fileName })
        : t('gallery.tile.openItem', { name: item.fileName })
    "
    @click="onMainClick"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="cancelLongPress"
    @pointercancel="cancelLongPress"
    @pointerleave="cancelLongPress"
    @contextmenu="onContextMenu"
    @keydown.enter.prevent="onMainClick"
    @keydown.space.prevent="onMainClick"
  >
    <img
      v-if="item.hasThumbnail && item.thumbnailUrl && !imgFailed"
      :src="item.thumbnailUrl"
      :alt="item.fileName"
      loading="lazy"
      :class="[
        'h-full w-full object-cover transition-transform duration-200 group-hover:scale-[1.02]',
        item.markedForDeletion ? 'grayscale opacity-75' : '',
      ]"
      @error="imgFailed = true"
    />

    <div
      v-else
      :class="[
        'flex h-full w-full flex-col items-center justify-center gap-1.5 bg-muted p-2 text-muted-foreground',
        item.markedForDeletion ? 'grayscale opacity-75' : '',
      ]"
    >
      <Film v-if="item.fileType === 'VIDEO'" class="h-7 w-7" />
      <FileText v-else-if="item.fileType === 'FILE'" class="h-7 w-7" />
      <ImageOff v-else class="h-7 w-7" />
      <span class="max-w-full truncate px-1 text-[11px]">{{ item.fileName }}</span>
    </div>

    <!-- Soft-delete gray overlay with trash icon -->
    <div
      v-if="item.markedForDeletion"
      :aria-label="t('gallery.tile.markedForDeletion')"
      class="pointer-events-none absolute inset-0 flex items-center justify-center bg-zinc-900/55"
    >
      <span
        class="flex h-10 w-10 items-center justify-center rounded-full bg-zinc-800/90 text-white shadow-md ring-1 ring-white/25"
      >
        <Trash2 class="h-5 w-5" />
      </span>
    </div>

    <!-- Selection checkbox (44x44 touch target, visible only during active selection) -->
    <button
      v-if="showSelectControl && selecting"
      type="button"
      :aria-label="
        selected
          ? t('gallery.tile.deselectItem', { name: item.fileName })
          : t('gallery.tile.selectItem', { name: item.fileName })
      "
      :aria-pressed="selected"
      class="absolute left-0 top-0 z-10 flex min-h-11 min-w-11 items-start justify-start p-2 opacity-100 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
      @click.stop="emit('toggle-select', item.hash)"
    >
      <span
        :class="[
          'flex h-6 w-6 items-center justify-center rounded-full border shadow-sm transition-colors',
          selected
            ? 'border-primary bg-primary text-primary-foreground'
            : 'border-white/80 bg-black/45 text-white',
        ]"
      >
        <Check v-if="selected" class="h-3.5 w-3.5" />
      </span>
    </button>

    <!-- File type indicator for video/file -->
    <div
      v-if="item.fileType !== 'IMAGE'"
      class="pointer-events-none absolute bottom-2 right-2 flex items-center gap-1 rounded-full bg-black/65 px-2 py-0.5 text-[11px] font-medium text-white backdrop-blur-xs"
    >
      <Video v-if="item.fileType === 'VIDEO'" class="h-3 w-3" />
      <FileText v-else class="h-3 w-3" />
      <span>
        {{ item.fileType === 'VIDEO' ? t('gallery.tile.videoBadge') : t('gallery.tile.fileBadge') }}
      </span>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onBeforeUnmount, ref, watch } from 'vue'
import { Check, FileText, Film, ImageOff, Trash2, Video } from 'lucide-vue-next'
import { useAppI18n } from '../../i18n'
import type { MediaGridItem } from '../../types'

const { t } = useAppI18n()

const LONG_PRESS_MS = 500
const MOVE_CANCEL_PX = 10

const props = withDefaults(
  defineProps<{
    item: MediaGridItem
    selected: boolean
    selecting: boolean
    showSelectControl?: boolean
  }>(),
  {
    showSelectControl: true,
  }
)

const emit = defineEmits<{
  open: [item: MediaGridItem]
  'toggle-select': [hash: string]
}>()

const imgFailed = ref(false)

let longPressTimer: ReturnType<typeof setTimeout> | null = null
let pressStartX = 0
let pressStartY = 0
let isPressing = false
let longPressTriggered = false

const cancelLongPress = () => {
  if (longPressTimer) {
    clearTimeout(longPressTimer)
    longPressTimer = null
  }
  isPressing = false
}

const onPointerDown = (event: PointerEvent) => {
  if (!props.showSelectControl || props.selecting) return
  if (event.pointerType === 'mouse' && event.button !== 0) return

  cancelLongPress()
  pressStartX = event.clientX
  pressStartY = event.clientY
  isPressing = true
  longPressTriggered = false

  longPressTimer = setTimeout(() => {
    longPressTimer = null
    isPressing = false
    longPressTriggered = true
    emit('toggle-select', props.item.hash)
  }, LONG_PRESS_MS)
}

const onPointerMove = (event: PointerEvent) => {
  if (!longPressTimer) return
  if (Math.hypot(event.clientX - pressStartX, event.clientY - pressStartY) > MOVE_CANCEL_PX) {
    cancelLongPress()
  }
}

const onContextMenu = (event: MouseEvent) => {
  if (props.showSelectControl && (isPressing || longPressTriggered || props.selecting)) {
    event.preventDefault()
  }
}

watch(
  () => props.item.thumbnailUrl,
  () => {
    imgFailed.value = false
  }
)

const onMainClick = () => {
  if (longPressTriggered) {
    longPressTriggered = false
    return
  }
  if (props.selecting) {
    emit('toggle-select', props.item.hash)
  } else {
    emit('open', props.item)
  }
}

onBeforeUnmount(() => {
  cancelLongPress()
})
</script>
