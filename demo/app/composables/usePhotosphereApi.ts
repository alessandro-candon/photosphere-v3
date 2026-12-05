import { useRuntimeConfig } from '#imports'
import type { PhotosphereApi } from '../../../ssr/app/composables/usePhotosphereApi'
import { useAuthStore } from '../../../ssr/app/stores/auth'
import { useSettingsStore } from '../../../ssr/app/stores/settings'
import type {
  AlbumSummary,
  DatabaseSnapshotResponse,
  GalleryFilters,
  HeatmapApiResponse,
  HeatmapQueryParams,
  LocationSearchResult,
  MediaDetail,
  MediaGridItem,
  MediaSortOrder,
  PaginatedResponse,
  RefreshDatabaseResponse,
  SearchFieldMode,
  SearchSuggestion,
  UserCapabilities,
} from '#shared/types'
import { DEMO_USER } from '../plugins/demo-auth.client'
import { createDemoEngine, DemoApiError, type DemoEngine } from '../utils/demo-engine'

export const PhotosphereApiError = DemoApiError

export const appendGalleryFilterParams = (
  params: URLSearchParams,
  filters: GalleryFilters,
  options: { includeSpatial: boolean }
): void => {
  if (filters.q) params.set('q', filters.q)
  if (filters.searchField) params.set('searchField', filters.searchField)
  if (filters.labelIndex !== undefined) params.set('labelIndex', String(filters.labelIndex))
  if (filters.captionIndex !== undefined) params.set('captionIndex', String(filters.captionIndex))
  if (filters.fileType) params.set('fileType', filters.fileType)
  if (filters.dateFrom) params.set('dateFrom', filters.dateFrom)
  if (filters.dateTo) params.set('dateTo', filters.dateTo)
  if (filters.memoryDate) params.set('memoryDate', filters.memoryDate)
  if (filters.album) params.set('album', filters.album)
  if (filters.notInAlbum) params.set('notInAlbum', 'true')
  if (filters.onlyDeleted) params.set('onlyDeleted', 'true')
  if (options.includeSpatial && filters.lat !== undefined && filters.lng !== undefined) {
    params.set('lat', String(filters.lat))
    params.set('lng', String(filters.lng))
    if (filters.radiusKm !== undefined) {
      params.set('radiusKm', String(filters.radiusKm))
    }
  }
}

let sharedEngine: DemoEngine | null = null

const getDemoEngine = (baseURL: string): DemoEngine => {
  if (!sharedEngine) {
    sharedEngine = createDemoEngine({ baseURL })
  }
  return sharedEngine
}

export const usePhotosphereApi = (): PhotosphereApi => {
  const runtimeConfig = useRuntimeConfig()
  const authStore = useAuthStore()
  const settingsStore = useSettingsStore()
  const getPreferredLang = () => settingsStore.locale
  const engine = getDemoEngine(runtimeConfig.app.baseURL || '/')

  const syncMediaSession = async (_tokenOverride?: string): Promise<void> => {}

  const clearMediaSession = async (): Promise<void> => {}

  const requestJson = async <T>(
    url: string,
    _init: RequestInit = {},
    _allowRefreshRetry = true
  ): Promise<T> => {
    throw new PhotosphereApiError(`Unsupported direct API call in static demo mode: ${url}`, 501)
  }

  const fetchMe = async (_tokenOverride?: string): Promise<UserCapabilities> => ({
    email: DEMO_USER.email,
    isAdmin: true,
    canEditAlbums: true,
  })

  const bootstrapSession = async (_token: string): Promise<void> => {
    authStore.setCapabilities({
      isAdmin: true,
      canEditAlbums: true,
    })
  }

  const listFiles = async (
    filters: GalleryFilters = {},
    page = 1,
    limit = 50,
    options: { sort?: MediaSortOrder; signal?: AbortSignal } = {}
  ): Promise<PaginatedResponse<MediaGridItem>> => {
    return await engine.listFiles(getPreferredLang(), filters, page, limit, options.sort ?? 'date')
  }

  const fetchHeatmapClusters = async (
    queryParams: HeatmapQueryParams,
    filters: GalleryFilters = {},
    _signal?: AbortSignal
  ): Promise<HeatmapApiResponse> => {
    return await engine.fetchHeatmapClusters(getPreferredLang(), queryParams, filters)
  }

  const getFileDetail = async (hash: string): Promise<MediaDetail> => {
    return await engine.getFileDetail(getPreferredLang(), hash)
  }

  const fetchSearchSuggestions = async (
    q: string,
    field: SearchFieldMode = 'labels',
    limit = 10
  ): Promise<SearchSuggestion[]> => {
    return await engine.fetchSearchSuggestions(getPreferredLang(), q, field, limit)
  }

  const searchLocations = async (q: string): Promise<LocationSearchResult[]> => {
    return await engine.searchLocations(q)
  }

  const listAlbums = async (page = 1, limit = 20): Promise<PaginatedResponse<AlbumSummary>> => {
    return await engine.listAlbums(page, limit)
  }

  const getAlbum = async (albumName: string): Promise<AlbumSummary> => {
    return await engine.getAlbum(albumName)
  }

  const createAlbum = async (
    name: string,
    hashes: string[] = []
  ): Promise<{ album: AlbumSummary }> => {
    return await engine.createAlbum(name, hashes)
  }

  const updateAlbum = async (
    albumName: string,
    patch: { newName?: string; addHashes?: string[]; removeHashes?: string[] }
  ): Promise<{ album: AlbumSummary }> => {
    return await engine.updateAlbum(albumName, patch)
  }

  const deleteAlbum = async (albumName: string): Promise<{ deleted: boolean; name: string }> => {
    return await engine.deleteAlbum(albumName)
  }

  const getDeleted = async (): Promise<{ hashes: string[]; totalCount: number }> => {
    return await engine.getDeleted()
  }

  const updateDeleted = async (patch: {
    addHashes?: string[]
    removeHashes?: string[]
  }): Promise<{ hashes: string[]; totalCount: number }> => {
    return await engine.updateDeleted(patch)
  }

  const fetchDatabase = async (): Promise<DatabaseSnapshotResponse> => {
    return await engine.fetchDatabase(getPreferredLang())
  }

  const refreshDatabase = async (): Promise<RefreshDatabaseResponse> => {
    return await engine.refreshDatabase(getPreferredLang())
  }

  return {
    requestJson,
    syncMediaSession,
    clearMediaSession,
    fetchMe,
    bootstrapSession,
    listFiles,
    fetchHeatmapClusters,
    getFileDetail,
    fetchSearchSuggestions,
    searchLocations,
    listAlbums,
    getAlbum,
    createAlbum,
    updateAlbum,
    deleteAlbum,
    getDeleted,
    updateDeleted,
    fetchDatabase,
    refreshDatabase,
  }
}
