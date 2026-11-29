<template>
  <div>
    <SearchFilterBar />

    <div v-if="errorMessage" class="mb-4">
      <ErrorBanner
        :message="errorMessage"
        :request-id="errorRequestId"
        retryable
        @retry="loadInitial"
      />
    </div>

    <MediaTimelineGrid
      :items="items"
      :loading="loading"
      :loading-more="loadingMore"
      :has-more="hasMore"
      :selecting="selecting"
      :selected-hashes="selectedHashes"
      :show-select-control="canEditAlbums"
      @open-item="openLightbox"
      @toggle-select="selectionStore.toggleHash"
      @load-more="loadMore"
    />

    <EmptyState
      v-if="!loading && items.length === 0 && !errorMessage"
      icon="search"
      :title="t('gallery.emptyTitle')"
      :description="t('gallery.emptyDescription')"
    />

    <SelectionActionBar
      v-if="canEditAlbums"
      :selected-count="selectedCount"
      mode="gallery"
      :submitting="deleteSubmitting"
      @add-to-album="openPicker(selectedList)"
      @mark-delete="handleBatchDelete(true)"
      @unmark-delete="handleBatchDelete(false)"
      @clear="selectionStore.clearSelection"
    />

    <MediaLightbox
      :open="Boolean(activeItem)"
      :item="activeItem"
      :detail="activeDetail"
      :detail-loading="detailLoading"
      :has-prev="hasPrev"
      :has-next="hasNext"
      :can-edit-albums="canEditAlbums"
      @close="closeLightbox"
      @prev="prevItem"
      @next="nextItem"
      @add-to-album="openPicker([$event])"
      @toggle-delete="handleToggleDelete"
    />

    <AlbumPickerSheet
      :open="pickerOpen"
      :albums="albums"
      :loading="albumsLoading"
      :submitting="pickerSubmitting"
      :error="pickerError"
      :item-count="targetHashes.length"
      @select-album="addToExistingAlbum($event, onAlbumAssigned)"
      @create-and-add="createAlbumWithSelection($event, onAlbumAssigned)"
      @close="closePicker"
    />
  </div>
</template>

<script setup lang="ts">
import { onBeforeUnmount, ref } from 'vue'
import { storeToRefs } from 'pinia'
import EmptyState from '../components/common/EmptyState.vue'
import ErrorBanner from '../components/common/ErrorBanner.vue'
import AlbumPickerSheet from '../components/organisms/AlbumPickerSheet.vue'
import MediaLightbox from '../components/organisms/MediaLightbox.vue'
import MediaTimelineGrid from '../components/organisms/MediaTimelineGrid.vue'
import SearchFilterBar from '../components/organisms/SearchFilterBar.vue'
import SelectionActionBar from '../components/organisms/SelectionActionBar.vue'
import { useAlbumPicker } from '../composables/useAlbumPicker'
import { useGalleryFilters } from '../composables/useGalleryFilters'
import { useMediaFeed } from '../composables/useMediaFeed'
import { useAppI18n } from '../i18n'
import { useAuthStore } from '../stores/auth'
import { useSelectionStore } from '../stores/selection'

const { t } = useAppI18n()
const authStore = useAuthStore()
const selectionStore = useSelectionStore()
const { canEditAlbums } = storeToRefs(authStore)
const { selecting, selectedHashes, selectedCount, selectedList } = storeToRefs(selectionStore)
const { filters } = useGalleryFilters()

const {
  items,
  hasMore,
  loading,
  loadingMore,
  errorMessage,
  errorRequestId,
  activeItem,
  activeDetail,
  detailLoading,
  hasPrev,
  hasNext,
  loadInitial,
  loadMore,
  openLightbox,
  closeLightbox,
  prevItem,
  nextItem,
  setDeletedStatus,
} = useMediaFeed(() => filters.value)

const deleteSubmitting = ref(false)

const handleToggleDelete = async (hash: string, mark: boolean) => {
  await setDeletedStatus([hash], mark)
}

const handleBatchDelete = async (mark: boolean) => {
  if (selectedList.value.length === 0) return
  deleteSubmitting.value = true
  try {
    await setDeletedStatus(selectedList.value, mark)
    selectionStore.clearSelection()
  } finally {
    deleteSubmitting.value = false
  }
}

const {
  pickerOpen,
  targetHashes,
  albums,
  albumsLoading,
  submitting: pickerSubmitting,
  pickerError,
  openPicker,
  closePicker,
  addToExistingAlbum,
  createAlbumWithSelection,
} = useAlbumPicker()

const onAlbumAssigned = () => {
  if (selecting.value) {
    selectionStore.clearSelection()
  }
}

onBeforeUnmount(() => {
  selectionStore.clearSelection()
})
</script>
