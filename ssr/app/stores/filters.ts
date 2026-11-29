import { defineStore } from 'pinia'
import { ref } from 'vue'
import { navigateTo, useRoute } from '#imports'
import { VALID_FILE_TYPES } from '#shared/constants'
import { usePhotosphereApi } from '../composables/usePhotosphereApi'
import { useAppI18n } from '../i18n'
import type {
  GalleryFilters,
  LocationSearchResult,
  MediaFileType,
  SearchFieldMode,
  SearchSuggestion,
} from '../types'

const firstString = (value: unknown): string | undefined => {
  if (typeof value === 'string') return value.trim() || undefined
  if (Array.isArray(value) && typeof value[0] === 'string') return value[0].trim() || undefined
  return undefined
}

const optionalNumber = (value: unknown): number | undefined => {
  const raw = firstString(value)
  if (!raw) return undefined
  const num = Number(raw)
  return Number.isFinite(num) ? num : undefined
}

const optionalNonNegativeInt = (value: unknown): number | undefined => {
  const raw = firstString(value)
  if (!raw) return undefined
  const num = Number(raw)
  return Number.isInteger(num) && num >= 0 ? num : undefined
}

const parseSearchField = (value: unknown): SearchFieldMode | undefined => {
  const raw = firstString(value)?.toLowerCase()
  if (raw === 'labels' || raw === 'tags') return 'labels'
  if (raw === 'captions') return 'captions'
  if (raw === 'filename' || raw === 'filenames') return 'filename'
  return undefined
}

export const parseFiltersFromQuery = (query: Record<string, unknown>): GalleryFilters => {
  const q = firstString(query.q)
  const searchField = parseSearchField(query.searchField)
  const labelIndex = optionalNonNegativeInt(query.labelIndex)
  const captionIndex = optionalNonNegativeInt(query.captionIndex)
  const rawType = firstString(query.fileType)?.toUpperCase()
  const fileType =
    rawType && VALID_FILE_TYPES.has(rawType as MediaFileType)
      ? (rawType as MediaFileType)
      : undefined
  const dateFrom = firstString(query.dateFrom)
  const dateTo = firstString(query.dateTo)
  const memoryDate = firstString(query.memoryDate)
  const album = firstString(query.album)
  const lat = optionalNumber(query.lat)
  const lng = optionalNumber(query.lng)
  const radiusKm = optionalNumber(query.radiusKm)
  const place = firstString(query.place)
  const notInAlbum = firstString(query.notInAlbum) === 'true'
  const onlyDeleted = firstString(query.onlyDeleted) === 'true'

  return {
    ...(q ? { q } : {}),
    ...(searchField ? { searchField } : {}),
    ...(labelIndex !== undefined ? { labelIndex } : {}),
    ...(captionIndex !== undefined ? { captionIndex } : {}),
    ...(fileType ? { fileType } : {}),
    ...(dateFrom ? { dateFrom } : {}),
    ...(dateTo ? { dateTo } : {}),
    ...(memoryDate ? { memoryDate } : {}),
    ...(album ? { album } : {}),
    ...(lat !== undefined && lng !== undefined ? { lat, lng } : {}),
    ...(radiusKm !== undefined ? { radiusKm } : {}),
    ...(place ? { place } : {}),
    ...(notInAlbum ? { notInAlbum: true } : {}),
    ...(onlyDeleted ? { onlyDeleted: true } : {}),
  }
}

export const serializeFiltersToQuery = (next: GalleryFilters): Record<string, string> => {
  const query: Record<string, string> = {}
  if (next.q?.trim()) query.q = next.q.trim()
  if (next.searchField) query.searchField = next.searchField
  if (next.labelIndex !== undefined) query.labelIndex = String(next.labelIndex)
  if (next.captionIndex !== undefined) query.captionIndex = String(next.captionIndex)
  if (next.fileType) query.fileType = next.fileType
  if (next.dateFrom) query.dateFrom = next.dateFrom
  if (next.dateTo) query.dateTo = next.dateTo
  if (next.memoryDate) query.memoryDate = next.memoryDate
  if (next.album) query.album = next.album
  if (next.notInAlbum) query.notInAlbum = 'true'
  if (next.onlyDeleted) query.onlyDeleted = 'true'
  if (next.lat !== undefined && next.lng !== undefined) {
    query.lat = String(next.lat)
    query.lng = String(next.lng)
    query.radiusKm = String(next.radiusKm ?? 10)
    if (next.place) query.place = next.place
  }
  return query
}

export const hasActiveFilterKeys = (filters: GalleryFilters): boolean =>
  Object.keys(filters).length > 0

export const queryHasFilterParams = (query: Record<string, unknown>): boolean =>
  Object.keys(parseFiltersFromQuery(query)).length > 0

export const useFilterStore = defineStore('filters', () => {
  const { t } = useAppI18n()
  const { fetchSearchSuggestions, searchLocations } = usePhotosphereApi()

  const filters = ref<GalleryFilters>({})
  const suggestions = ref<SearchSuggestion[]>([])
  const locationResults = ref<LocationSearchResult[]>([])
  const locationLoading = ref(false)
  const locationError = ref('')
  const lastSyncedPath = ref<string | null>(null)

  let suggestionSeq = 0
  let locationSeq = 0

  const syncFromRoute = async (route: {
    path: string
    query: Record<string, unknown>
  }): Promise<void> => {
    const isPathChange = lastSyncedPath.value !== null && lastSyncedPath.value !== route.path
    const isInitialSync = lastSyncedPath.value === null
    lastSyncedPath.value = route.path

    if (queryHasFilterParams(route.query)) {
      filters.value = parseFiltersFromQuery(route.query)
      return
    }

    if ((isPathChange || isInitialSync) && hasActiveFilterKeys(filters.value)) {
      await navigateTo(
        { path: route.path, query: serializeFiltersToQuery(filters.value) },
        { replace: true }
      )
      return
    }

    filters.value = {}
  }

  const applyFilters = async (
    next: GalleryFilters,
    options?: { replace?: boolean }
  ): Promise<void> => {
    const query = serializeFiltersToQuery(next)
    const normalized = parseFiltersFromQuery(query)
    filters.value = normalized

    const route = useRoute()
    lastSyncedPath.value = route.path
    await navigateTo({ path: route.path, query }, { replace: options?.replace ?? false })
  }

  const clearAllFilters = async (): Promise<void> => {
    suggestionSeq += 1
    locationSeq += 1
    filters.value = {}
    suggestions.value = []
    locationResults.value = []
    locationError.value = ''
    locationLoading.value = false

    const route = useRoute()
    lastSyncedPath.value = route.path
    await navigateTo({ path: route.path, query: {} })
  }

  const handleSuggestionQuery = async ({
    q,
    field,
  }: {
    q: string
    field: SearchFieldMode
  }): Promise<void> => {
    suggestionSeq += 1
    const seq = suggestionSeq

    if (!q.trim() || field === 'filename') {
      suggestions.value = []
      return
    }

    try {
      const results = await fetchSearchSuggestions(q, field, 10)
      if (seq === suggestionSeq) {
        suggestions.value = results
      }
    } catch {
      if (seq === suggestionSeq) {
        suggestions.value = []
      }
    }
  }

  const handleLocationSearch = async (q: string): Promise<void> => {
    locationSeq += 1
    const seq = locationSeq
    locationLoading.value = true
    locationError.value = ''

    try {
      const results = await searchLocations(q)
      if (seq === locationSeq) {
        locationResults.value = results
      }
    } catch (error) {
      if (seq === locationSeq) {
        locationResults.value = []
        locationError.value = error instanceof Error ? error.message : t('errors.searchLocation')
      }
    } finally {
      if (seq === locationSeq) {
        locationLoading.value = false
      }
    }
  }

  return {
    filters,
    suggestions,
    locationResults,
    locationLoading,
    locationError,
    lastSyncedPath,
    syncFromRoute,
    applyFilters,
    clearAllFilters,
    handleSuggestionQuery,
    handleLocationSearch,
  }
})
