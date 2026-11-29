<template>
  <div class="mb-4 space-y-2.5">
    <div class="flex items-center gap-1.5 sm:gap-2">
      <!-- Scope Selector (Tags vs Captions vs Filename) -->
      <Select
        id="search-field-select"
        :model-value="selectedField"
        :aria-label="t('search.scopeAria')"
        class="w-26 sm:w-30 shrink-0 px-2 text-xs sm:text-sm"
        @update:model-value="onFieldChange"
      >
        <option value="labels">{{ t('search.scopes.labels.scope') }}</option>
        <option value="captions">{{ t('search.scopes.captions.scope') }}</option>
        <option value="filename">{{ t('search.scopes.filename.scope') }}</option>
      </Select>

      <!-- Search box + autocomplete suggestions -->
      <div class="relative min-w-0 flex-1">
        <Search
          class="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground"
        />
        <Input
          :model-value="searchText"
          type="search"
          :placeholder="searchPlaceholder"
          :aria-label="searchAriaLabel"
          class="pl-9 pr-9"
          @update:model-value="onSearchInput"
          @keydown.enter.prevent="submitSearch"
          @focus="suggestionsOpen = selectedField !== 'filename'"
        />
        <button
          v-if="searchText"
          type="button"
          :aria-label="t('search.clearQueryAria')"
          class="absolute right-1 top-1/2 flex min-h-9 min-w-9 -translate-y-1/2 items-center justify-center rounded-md text-muted-foreground hover:bg-muted hover:text-foreground"
          @click="clearQuery"
        >
          <X class="h-4 w-4" />
        </button>

        <!-- Suggestions dropdown -->
        <div
          v-if="suggestionsOpen && suggestions.length > 0 && searchText.trim().length >= 2"
          class="absolute left-0 right-0 top-full z-20 mt-1 max-h-64 overflow-y-auto rounded-xl border border-border bg-surface-elevated p-1 shadow-lg"
          role="listbox"
        >
          <button
            v-for="item in suggestions"
            :key="`${item.kind}-${item.index}`"
            type="button"
            class="flex min-h-11 w-full items-center justify-between gap-2 rounded-lg px-3 py-2 text-left text-sm hover:bg-muted"
            @click="pickSuggestion(item)"
          >
            <span class="truncate text-foreground">{{ item.text }}</span>
            <Badge variant="outline">
              {{
                item.kind === 'label'
                  ? t('search.suggestionKind.label')
                  : t('search.suggestionKind.caption')
              }}
            </Badge>
          </button>
        </div>
      </div>

      <Button
        variant="outline"
        size="icon"
        class="relative shrink-0"
        :aria-label="t('search.filtersAria')"
        @click="openFilterSheet"
      >
        <SlidersHorizontal class="h-4 w-4" />
        <span
          v-if="activeFilterCount > 0"
          class="pointer-events-none absolute -right-1.5 -top-1.5 flex h-4 min-w-4 items-center justify-center rounded-full bg-primary px-1 text-[10px] font-semibold text-primary-foreground"
        >
          {{ activeFilterCount }}
        </span>
      </Button>
    </div>

    <!-- Active filter chips -->
    <div v-if="hasAnyActiveFilter" class="flex flex-wrap items-center gap-1.5">
      <Badge
        v-if="filters.q || filters.labelIndex !== undefined || filters.captionIndex !== undefined"
        variant="secondary"
        class="gap-1.5 py-1 pl-2.5 pr-1.5"
      >
        <span>
          {{ activeScopeLabel }}: "{{
            filters.q ||
            (filters.labelIndex !== undefined
              ? `#${filters.labelIndex}`
              : `#${filters.captionIndex}`)
          }}"
        </span>
        <button
          type="button"
          :aria-label="t('search.chips.removeQueryAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('q')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Badge v-if="filters.fileType" variant="secondary" class="gap-1.5 py-1 pl-2.5 pr-1.5">
        <span>{{ t('search.chips.type', { type: filters.fileType }) }}</span>
        <button
          type="button"
          :aria-label="t('search.chips.removeFileTypeAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('fileType')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Badge
        v-if="filters.dateFrom || filters.dateTo"
        variant="secondary"
        class="gap-1.5 py-1 pl-2.5 pr-1.5"
      >
        <span>
          {{
            t('search.chips.dates', {
              from: filters.dateFrom || '...',
              to: filters.dateTo || '...',
            })
          }}
        </span>
        <button
          type="button"
          :aria-label="t('search.chips.removeDatesAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('dates')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Badge
        v-if="filters.lat !== undefined && filters.lng !== undefined"
        variant="secondary"
        class="gap-1.5 py-1 pl-2.5 pr-1.5"
      >
        <MapPin class="h-3 w-3" />
        <span>
          {{ filters.place || `${filters.lat.toFixed(2)}, ${filters.lng.toFixed(2)}` }}
          ({{ filters.radiusKm ?? 10 }} km)
        </span>
        <button
          type="button"
          :aria-label="t('search.chips.removeLocationAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('location')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Badge v-if="filters.notInAlbum" variant="secondary" class="gap-1.5 py-1 pl-2.5 pr-1.5">
        <span>{{ t('search.chips.notInAlbum') }}</span>
        <button
          type="button"
          :aria-label="t('search.chips.removeNotInAlbumAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('notInAlbum')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Badge v-if="filters.onlyDeleted" variant="secondary" class="gap-1.5 py-1 pl-2.5 pr-1.5">
        <span>{{ t('search.chips.onlyDeleted') }}</span>
        <button
          type="button"
          :aria-label="t('search.chips.removeOnlyDeletedAria')"
          class="rounded-full p-0.5 hover:bg-background/60"
          @click="removeFilter('onlyDeleted')"
        >
          <X class="h-3 w-3" />
        </button>
      </Badge>

      <Button variant="ghost" size="sm" @click="clearAllFilters">{{ t('search.clearAll') }}</Button>
    </div>

    <!-- Filter Sheet -->
    <Sheet
      :open="sheetOpen"
      :title="t('search.sheet.title')"
      :description="t('search.sheet.description')"
      @close="sheetOpen = false"
    >
      <div class="space-y-5">
        <div class="space-y-1.5">
          <label for="filter-file-type" class="text-xs font-medium text-muted-foreground">
            {{ t('search.sheet.mediaTypeLabel') }}
          </label>
          <Select id="filter-file-type" v-model="draftFileType">
            <option value="">{{ t('search.sheet.allTypes') }}</option>
            <option value="IMAGE">{{ t('search.sheet.images') }}</option>
            <option value="VIDEO">{{ t('search.sheet.videos') }}</option>
            <option value="FILE">{{ t('search.sheet.files') }}</option>
          </Select>
        </div>

        <div class="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <div class="space-y-1.5">
            <label for="filter-date-from" class="text-xs font-medium text-muted-foreground">
              {{ t('search.sheet.fromDate') }}
            </label>
            <Input id="filter-date-from" v-model="draftDateFrom" type="date" />
          </div>
          <div class="space-y-1.5">
            <label for="filter-date-to" class="text-xs font-medium text-muted-foreground">
              {{ t('search.sheet.toDate') }}
            </label>
            <Input id="filter-date-to" v-model="draftDateTo" type="date" />
          </div>
        </div>

        <label class="flex min-h-11 cursor-pointer items-center gap-2.5 text-sm">
          <input
            v-model="draftNotInAlbum"
            type="checkbox"
            class="h-4 w-4 rounded border-border accent-primary"
          />
          <span>{{ t('search.sheet.onlyNotInAlbum') }}</span>
        </label>

        <label class="flex min-h-11 cursor-pointer items-center gap-2.5 text-sm">
          <input
            v-model="draftOnlyDeleted"
            type="checkbox"
            class="h-4 w-4 rounded border-border accent-primary"
          />
          <span>{{ t('search.sheet.onlyDeleted') }}</span>
        </label>

        <!-- OSM Location Search -->
        <div class="space-y-2.5 rounded-xl border border-border bg-surface p-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-semibold uppercase tracking-wide text-muted-foreground">
              {{ t('search.sheet.locationTitle') }}
            </span>
            <Button
              v-if="draftLat !== undefined"
              variant="ghost"
              size="sm"
              @click="clearDraftLocation"
            >
              {{ t('search.sheet.clearPlace') }}
            </Button>
          </div>

          <div class="flex gap-2">
            <Input
              v-model="placeInput"
              :placeholder="t('search.sheet.placePlaceholder')"
              :aria-label="t('search.sheet.placeAria')"
              @keydown.enter.prevent="triggerLocationSearch"
            />
            <Button
              variant="secondary"
              :disabled="locationLoading || placeInput.trim().length < 2"
              @click="triggerLocationSearch"
            >
              {{ locationLoading ? t('search.sheet.searching') : t('search.sheet.find') }}
            </Button>
          </div>

          <ErrorBanner v-if="locationError" :message="locationError" />

          <div v-if="locationResults.length > 0" class="max-h-40 space-y-1 overflow-y-auto">
            <button
              v-for="loc in locationResults"
              :key="loc.placeId"
              type="button"
              class="flex min-h-11 w-full items-start gap-2 rounded-lg border border-border bg-background px-3 py-2 text-left text-xs hover:bg-muted"
              @click="selectLocationResult(loc)"
            >
              <MapPin class="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
              <span class="text-foreground">{{ loc.displayName }}</span>
            </button>
          </div>

          <div v-if="draftLat !== undefined && draftLng !== undefined" class="space-y-2">
            <p class="text-xs text-foreground">
              {{ t('search.sheet.selectedPlace') }}
              <strong>{{ draftPlace || `${draftLat.toFixed(3)}, ${draftLng.toFixed(3)}` }}</strong>
            </p>
            <div class="space-y-1">
              <label for="filter-radius" class="text-xs text-muted-foreground">
                {{ t('search.sheet.radius') }}
              </label>
              <Select id="filter-radius" v-model="draftRadiusStr">
                <option value="1">{{ t('search.sheet.radiusKmOption', { km: 1 }) }}</option>
                <option value="5">{{ t('search.sheet.radiusKmOption', { km: 5 }) }}</option>
                <option value="10">{{ t('search.sheet.radiusKmOption', { km: 10 }) }}</option>
                <option value="25">{{ t('search.sheet.radiusKmOption', { km: 25 }) }}</option>
                <option value="50">{{ t('search.sheet.radiusKmOption', { km: 50 }) }}</option>
                <option value="100">{{ t('search.sheet.radiusKmOption', { km: 100 }) }}</option>
              </Select>
            </div>
          </div>
        </div>

        <div class="flex flex-wrap justify-end gap-2 border-t border-border pt-3">
          <Button variant="outline" @click="sheetOpen = false">{{ t('common.cancel') }}</Button>
          <Button @click="applyDraftFilters">{{ t('search.sheet.applyFilters') }}</Button>
        </div>
      </div>
    </Sheet>
  </div>
</template>

<script setup lang="ts">
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { MapPin, Search, SlidersHorizontal, X } from 'lucide-vue-next'
import { useAppI18n } from '../../i18n'
import { useFilterStore } from '../../stores/filters'
import ErrorBanner from '../common/ErrorBanner.vue'
import Badge from '../ui/Badge.vue'
import Button from '../ui/Button.vue'
import Input from '../ui/Input.vue'
import Select from '../ui/Select.vue'
import Sheet from '../ui/Sheet.vue'
import type {
  GalleryFilters,
  LocationSearchResult,
  MediaFileType,
  SearchFieldMode,
  SearchSuggestion,
} from '../../types'

const SEARCH_DEBOUNCE_MS = 500
const MIN_AUTO_SEARCH_CHARS = 2

const { t } = useAppI18n()
const filterStore = useFilterStore()
const { filters, suggestions, locationResults, locationLoading, locationError } =
  storeToRefs(filterStore)

const selectedField = ref<SearchFieldMode>(filters.value.searchField || 'labels')
const searchText = ref(filters.value.q || '')
const suggestionsOpen = ref(false)
const sheetOpen = ref(false)

const draftFileType = ref<string>(filters.value.fileType || '')
const draftDateFrom = ref(filters.value.dateFrom || '')
const draftDateTo = ref(filters.value.dateTo || '')
const draftNotInAlbum = ref(Boolean(filters.value.notInAlbum))
const draftOnlyDeleted = ref(Boolean(filters.value.onlyDeleted))
const placeInput = ref(filters.value.place || '')
const draftLat = ref<number | undefined>(filters.value.lat)
const draftLng = ref<number | undefined>(filters.value.lng)
const draftPlace = ref<string | undefined>(filters.value.place)
const draftRadiusStr = ref(String(filters.value.radiusKm ?? 10))

let searchDebounceTimer: ReturnType<typeof setTimeout> | null = null

const clearDebounceTimer = () => {
  if (searchDebounceTimer) {
    clearTimeout(searchDebounceTimer)
    searchDebounceTimer = null
  }
}

watch(
  filters,
  (next) => {
    if (next.searchField) {
      selectedField.value = next.searchField
    } else if (next.captionIndex !== undefined) {
      selectedField.value = 'captions'
    } else if (next.labelIndex !== undefined) {
      selectedField.value = 'labels'
    }
    if ((next.q || '') !== searchText.value.trim()) {
      searchText.value = next.q || ''
    }
    draftFileType.value = next.fileType || ''
    draftDateFrom.value = next.dateFrom || ''
    draftDateTo.value = next.dateTo || ''
    draftNotInAlbum.value = Boolean(next.notInAlbum)
    draftOnlyDeleted.value = Boolean(next.onlyDeleted)
    draftLat.value = next.lat
    draftLng.value = next.lng
    draftPlace.value = next.place
    placeInput.value = next.place || ''
    draftRadiusStr.value = String(next.radiusKm ?? 10)
  },
  { deep: true }
)

const searchPlaceholder = computed(() => t(`search.scopes.${selectedField.value}.placeholder`))
const searchAriaLabel = computed(() => t(`search.scopes.${selectedField.value}.aria`))

const activeScopeLabel = computed(() => {
  if (filters.value.searchField) {
    return t(`search.scopes.${filters.value.searchField}.scope`)
  }
  if (filters.value.captionIndex !== undefined) {
    return t('search.scopes.captions.scope')
  }
  return t('search.scopes.labels.scope')
})

const activeFilterCount = computed(() => {
  let count = 0
  if (filters.value.fileType) count += 1
  if (filters.value.dateFrom || filters.value.dateTo) count += 1
  if (filters.value.lat !== undefined && filters.value.lng !== undefined) count += 1
  if (filters.value.notInAlbum) count += 1
  if (filters.value.onlyDeleted) count += 1
  return count
})

const hasAnyActiveFilter = computed(
  () =>
    Boolean(filters.value.q) ||
    filters.value.labelIndex !== undefined ||
    filters.value.captionIndex !== undefined ||
    activeFilterCount.value > 0
)

const onFieldChange = (rawField: string) => {
  const nextField: SearchFieldMode =
    rawField === 'captions' || rawField === 'filename' ? rawField : 'labels'
  selectedField.value = nextField
  searchText.value = ''
  suggestionsOpen.value = false
  clearDebounceTimer()
  void filterStore.handleSuggestionQuery({ q: '', field: nextField })

  if (
    filters.value.q ||
    filters.value.labelIndex !== undefined ||
    filters.value.captionIndex !== undefined ||
    filters.value.searchField
  ) {
    void filterStore.applyFilters({
      ...filters.value,
      searchField: nextField,
      q: undefined,
      labelIndex: undefined,
      captionIndex: undefined,
    })
  }
}

const onSearchInput = (value: string) => {
  searchText.value = value
  clearDebounceTimer()

  const trimmed = value.trim()
  if (trimmed.length < MIN_AUTO_SEARCH_CHARS) {
    suggestionsOpen.value = false
    void filterStore.handleSuggestionQuery({ q: '', field: selectedField.value })

    if (trimmed.length === 0) {
      searchDebounceTimer = setTimeout(() => {
        searchDebounceTimer = null
        if (searchText.value.trim().length > 0) return
        if (
          filters.value.q ||
          filters.value.labelIndex !== undefined ||
          filters.value.captionIndex !== undefined
        ) {
          void filterStore.applyFilters(
            {
              ...filters.value,
              q: undefined,
              labelIndex: undefined,
              captionIndex: undefined,
            },
            { replace: true }
          )
        }
      }, SEARCH_DEBOUNCE_MS)
    }
    return
  }

  suggestionsOpen.value = selectedField.value !== 'filename'
  searchDebounceTimer = setTimeout(() => {
    searchDebounceTimer = null
    const currentTrimmed = searchText.value.trim()
    if (currentTrimmed.length < MIN_AUTO_SEARCH_CHARS) return
    if (selectedField.value !== 'filename') {
      void filterStore.handleSuggestionQuery({ q: currentTrimmed, field: selectedField.value })
    }
    void filterStore.applyFilters(
      {
        ...filters.value,
        searchField: selectedField.value,
        q: currentTrimmed,
        labelIndex: undefined,
        captionIndex: undefined,
      },
      { replace: true }
    )
  }, SEARCH_DEBOUNCE_MS)
}

const submitSearch = () => {
  clearDebounceTimer()
  suggestionsOpen.value = false
  const trimmed = searchText.value.trim()
  void filterStore.applyFilters({
    ...filters.value,
    searchField: trimmed ? selectedField.value : filters.value.searchField,
    q: trimmed || undefined,
    labelIndex: undefined,
    captionIndex: undefined,
  })
}

const pickSuggestion = (item: SearchSuggestion) => {
  clearDebounceTimer()
  const itemField: SearchFieldMode = item.kind === 'caption' ? 'captions' : 'labels'
  selectedField.value = itemField
  searchText.value = item.text
  suggestionsOpen.value = false
  void filterStore.applyFilters({
    ...filters.value,
    searchField: itemField,
    q: item.text,
    labelIndex: itemField === 'labels' ? item.index : undefined,
    captionIndex: itemField === 'captions' ? item.index : undefined,
  })
}

const clearQuery = () => {
  clearDebounceTimer()
  searchText.value = ''
  suggestionsOpen.value = false
  void filterStore.handleSuggestionQuery({ q: '', field: selectedField.value })
  void filterStore.applyFilters({
    ...filters.value,
    q: undefined,
    labelIndex: undefined,
    captionIndex: undefined,
  })
}

const openFilterSheet = () => {
  suggestionsOpen.value = false
  sheetOpen.value = true
}

const triggerLocationSearch = () => {
  if (placeInput.value.trim().length >= 2) {
    void filterStore.handleLocationSearch(placeInput.value.trim())
  }
}

const selectLocationResult = (loc: LocationSearchResult) => {
  draftLat.value = loc.lat
  draftLng.value = loc.lng
  draftPlace.value = loc.displayName
  placeInput.value = loc.displayName
}

const clearDraftLocation = () => {
  draftLat.value = undefined
  draftLng.value = undefined
  draftPlace.value = undefined
  placeInput.value = ''
}

const applyDraftFilters = () => {
  clearDebounceTimer()
  sheetOpen.value = false
  const trimmed = searchText.value.trim()
  void filterStore.applyFilters({
    q: trimmed || undefined,
    searchField: trimmed || filters.value.searchField ? selectedField.value : undefined,
    labelIndex: trimmed === filters.value.q ? filters.value.labelIndex : undefined,
    captionIndex: trimmed === filters.value.q ? filters.value.captionIndex : undefined,
    fileType: (draftFileType.value || undefined) as MediaFileType | undefined,
    dateFrom: draftDateFrom.value || undefined,
    dateTo: draftDateTo.value || undefined,
    notInAlbum: draftNotInAlbum.value || undefined,
    onlyDeleted: draftOnlyDeleted.value || undefined,
    lat: draftLat.value,
    lng: draftLng.value,
    place: draftPlace.value,
    radiusKm:
      draftLat.value !== undefined && draftLng.value !== undefined
        ? Number(draftRadiusStr.value) || 10
        : undefined,
  })
}

const removeFilter = (
  key: 'q' | 'fileType' | 'dates' | 'location' | 'notInAlbum' | 'onlyDeleted'
) => {
  const next: GalleryFilters = { ...filters.value }
  if (key === 'q') {
    next.q = undefined
    next.labelIndex = undefined
    next.captionIndex = undefined
  }
  if (key === 'fileType') next.fileType = undefined
  if (key === 'dates') {
    next.dateFrom = undefined
    next.dateTo = undefined
  }
  if (key === 'location') {
    next.lat = undefined
    next.lng = undefined
    next.radiusKm = undefined
    next.place = undefined
  }
  if (key === 'notInAlbum') next.notInAlbum = undefined
  if (key === 'onlyDeleted') next.onlyDeleted = undefined
  void filterStore.applyFilters(next)
}

const clearAllFilters = () => {
  clearDebounceTimer()
  suggestionsOpen.value = false
  void filterStore.clearAllFilters()
}

onBeforeUnmount(() => {
  clearDebounceTimer()
})
</script>
