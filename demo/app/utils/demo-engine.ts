import {
  buildMediaDatabaseSnapshot,
  computeSearchSuggestions,
  filterMediaHashes,
  findAlbumIndexByName,
  formatUtcMonthDay,
  normalizeLanguageCode,
  SHA1_REGEX,
  sortMediaHashesByDistance,
  toAlbumSummary,
  toMediaDetail,
  toMediaGridItem,
  aggregateViewportHeatmap,
  type AlbumRecord,
  type AlbumSummary,
  type DatabaseSnapshotResponse,
  type GalleryFilters,
  type HeatmapApiResponse,
  type HeatmapQueryParams,
  type KeyValueDictionary,
  type LanguageDictionaries,
  type LocationSearchResult,
  type MediaDatabaseSnapshot,
  type MediaDetail,
  type MediaGridItem,
  type MediaSortOrder,
  type MediaUrlResolver,
  type PaginatedResponse,
  type RawMediaRecord,
  type RefreshDatabaseResponse,
  type SearchFieldMode,
  type SearchSuggestion,
} from '#shared/index'

export class DemoApiError extends Error {
  statusCode: number
  requestId?: string

  constructor(message: string, statusCode: number, requestId?: string) {
    super(message)
    this.name = 'PhotosphereApiError'
    this.statusCode = statusCode
    this.requestId = requestId
  }
}

export interface DemoMediaManifestEntry {
  source: string
  thumbnail: string | null
}

export type DemoMediaManifest = Record<string, DemoMediaManifestEntry>

export interface DemoStorageLike {
  getItem(key: string): string | null
  setItem(key: string, value: string): void
  removeItem(key: string): void
}

export interface DemoEngineOptions {
  baseURL?: string
  fetchImpl?: typeof fetch
  storage?: DemoStorageLike | null
  nowFn?: () => number
}

const ALBUMS_STORAGE_KEY = 'photosphere_demo_albums_v1'
const DELETED_STORAGE_KEY = 'photosphere_demo_deleted_v1'
const CONTROL_CHAR_REGEX = /[\u0000-\u001f\u007f]/

const joinBaseUrl = (baseURL: string, relativePath: string): string => {
  const cleanBase = baseURL.endsWith('/') ? baseURL : `${baseURL}/`
  const cleanRel = relativePath.replace(/^\/+/, '')
  return `${cleanBase}${cleanRel}`
}

const validateAlbumName = (raw: string): string => {
  const trimmed = raw.trim()
  if (trimmed.length === 0 || trimmed.length > 120) {
    throw new DemoApiError('Album name must be between 1 and 120 characters', 400)
  }
  if (trimmed.includes('/') || trimmed.includes('\\') || CONTROL_CHAR_REGEX.test(trimmed)) {
    throw new DemoApiError('Album name cannot contain slashes or control characters', 400)
  }
  return trimmed
}

const normalizeHashes = (hashes: string[]): string[] => {
  const seen = new Set<string>()
  const clean: string[] = []
  for (const item of hashes) {
    if (typeof item !== 'string' || !SHA1_REGEX.test(item)) {
      throw new DemoApiError(`Invalid SHA-1 digest: '${String(item)}'`, 400)
    }
    if (!seen.has(item)) {
      seen.add(item)
      clean.push(item)
    }
  }
  return clean
}

export const createDemoEngine = (options: DemoEngineOptions = {}) => {
  const baseURL = options.baseURL ?? '/'
  const fetchImpl = options.fetchImpl ?? ((...args: Parameters<typeof fetch>) => fetch(...args))
  const nowFn = options.nowFn ?? Date.now
  const storage: DemoStorageLike | null =
    options.storage !== undefined
      ? options.storage
      : typeof globalThis !== 'undefined' && 'localStorage' in globalThis
        ? globalThis.localStorage
        : null

  let snapshotPromise: Promise<MediaDatabaseSnapshot> | null = null
  let manifestPromise: Promise<DemoMediaManifest> | null = null
  let locationsPromise: Promise<LocationSearchResult[]> | null = null
  const dictsPromises = new Map<string, Promise<LanguageDictionaries>>()
  let albumsState: AlbumRecord[] | null = null
  let albumsLoadPromise: Promise<AlbumRecord[]> | null = null
  let deletedState: string[] | null = null
  let deletedLoadPromise: Promise<string[]> | null = null

  const fetchJson = async <T>(relativePath: string): Promise<T> => {
    const url = joinBaseUrl(baseURL, relativePath)
    const response = await fetchImpl(url)
    if (!response.ok) {
      throw new DemoApiError(`Failed to load demo asset: ${relativePath}`, response.status)
    }
    return (await response.json()) as T
  }

  const loadManifest = async (): Promise<DemoMediaManifest> => {
    if (!manifestPromise) {
      manifestPromise = fetchJson<DemoMediaManifest>('demo-data/media_manifest.json').catch(
        () => ({})
      )
    }
    return await manifestPromise
  }

  const loadSnapshot = async (): Promise<MediaDatabaseSnapshot> => {
    if (!snapshotPromise) {
      snapshotPromise = (async () => {
        const rawRecords = await fetchJson<Record<string, RawMediaRecord>>(
          'demo-data/photosphere_database_cloud.json'
        )
        const snapshot = buildMediaDatabaseSnapshot(rawRecords, nowFn())

        // Ensure "Memories" ("On this day") always has items regardless of the current date.
        const todayMmDd = formatUtcMonthDay(nowFn())
        if (todayMmDd && (!snapshot.byMonthDay[todayMmDd] || snapshot.byMonthDay[todayMmDd].length === 0)) {
          const sample = snapshot.sortedHashes.slice(0, 4)
          if (sample.length > 0) {
            snapshot.byMonthDay[todayMmDd] = sample
          }
        }
        return snapshot
      })()
    }
    return await snapshotPromise
  }

  const loadDictionaries = async (rawLang: string): Promise<LanguageDictionaries> => {
    const lang = normalizeLanguageCode(rawLang, 'en')
    const cached = dictsPromises.get(lang)
    if (cached) return await cached

    const promise = (async (): Promise<LanguageDictionaries> => {
      const fetchPair = async (code: string) => {
        const [labels, captions] = await Promise.all([
          fetchJson<KeyValueDictionary>(
            `demo-data/${code}_photosphere_image_labelling_database_cloud.json`
          ),
          fetchJson<KeyValueDictionary>(
            `demo-data/${code}_photosphere_image_caption_database_cloud.json`
          ),
        ])
        return { lang: code, labels, captions, loadedAt: nowFn() }
      }

      try {
        return await fetchPair(lang)
      } catch {
        if (lang !== 'en') {
          return await fetchPair('en')
        }
        return { lang: 'en', labels: {}, captions: {}, loadedAt: nowFn() }
      }
    })()

    dictsPromises.set(lang, promise)
    return await promise
  }

  const readStoredJson = <T>(key: string): T | null => {
    if (!storage) return null
    try {
      const raw = storage.getItem(key)
      if (!raw) return null
      return JSON.parse(raw) as T
    } catch {
      return null
    }
  }

  const writeStoredJson = (key: string, value: unknown): void => {
    if (!storage) return
    try {
      storage.setItem(key, JSON.stringify(value))
    } catch {
      // Ignore quota / private browsing errors
    }
  }

  const loadAlbums = async (): Promise<AlbumRecord[]> => {
    if (albumsState !== null) return albumsState
    if (!albumsLoadPromise) {
      albumsLoadPromise = (async () => {
        const persisted = readStoredJson<AlbumRecord[]>(ALBUMS_STORAGE_KEY)
        if (Array.isArray(persisted)) {
          albumsState = persisted
          return albumsState
        }
        const initial = await fetchJson<AlbumRecord[]>('demo-data/photosphere_albums.json').catch(
          () => [] as AlbumRecord[]
        )
        albumsState = initial
        return albumsState
      })()
    }
    return await albumsLoadPromise
  }

  const loadDeleted = async (): Promise<string[]> => {
    if (deletedState !== null) return deletedState
    if (!deletedLoadPromise) {
      deletedLoadPromise = (async () => {
        const persisted = readStoredJson<string[]>(DELETED_STORAGE_KEY)
        if (Array.isArray(persisted)) {
          deletedState = persisted
          return deletedState
        }
        const initial = await fetchJson<string[]>('demo-data/photosphere_deleted.json').catch(
          () => [] as string[]
        )
        deletedState = initial
        return deletedState
      })()
    }
    return await deletedLoadPromise
  }

  const loadLocations = async (): Promise<LocationSearchResult[]> => {
    if (!locationsPromise) {
      locationsPromise = fetchJson<LocationSearchResult[]>('demo-data/locations.json').catch(
        () => [] as LocationSearchResult[]
      )
    }
    return await locationsPromise
  }

  const makeUrlResolver = (manifest: DemoMediaManifest): MediaUrlResolver => {
    return (hash, variant) => {
      const entry = manifest[hash]
      if (variant === 'thumbnail') {
        const rel = entry?.thumbnail || entry?.source || `demo-media/thumbnails/${hash}.webp`
        return joinBaseUrl(baseURL, rel)
      }
      const rel = entry?.source || `demo-media/sources/${hash}.jpg`
      return joinBaseUrl(baseURL, rel)
    }
  }

  const makeAlbumThumbResolver = (manifest: DemoMediaManifest) => {
    const resolver = makeUrlResolver(manifest)
    return (hash: string, rec?: RawMediaRecord) =>
      resolver(hash, 'thumbnail', rec as RawMediaRecord)
  }

  const listFiles = async (
    lang: string,
    filters: GalleryFilters = {},
    page = 1,
    limit = 50,
    sort: MediaSortOrder = 'date'
  ): Promise<PaginatedResponse<MediaGridItem>> => {
    const safePage = Math.max(1, Math.floor(page))
    const safeLimit = Math.min(Math.max(1, Math.floor(limit)), 200)
    const skip = (safePage - 1) * safeLimit

    const [snapshot, manifest, dicts, albums, deletedList] = await Promise.all([
      loadSnapshot(),
      loadManifest(),
      filters.q && filters.searchField !== 'filename' ? loadDictionaries(lang) : Promise.resolve(undefined),
      filters.album || filters.notInAlbum ? loadAlbums() : Promise.resolve(undefined),
      loadDeleted(),
    ])

    const deletedSet = new Set(deletedList)
    const resolveUrl = makeUrlResolver(manifest)
    const matchingHashes = filterMediaHashes(snapshot, filters, {
      dicts,
      albums,
      deletedHashes: deletedSet,
    })

    if (sort === 'distance' && filters.lat !== undefined && filters.lng !== undefined) {
      const distanceSorted = sortMediaHashesByDistance(
        snapshot,
        matchingHashes,
        filters.lat,
        filters.lng
      )
      const totalCount = distanceSorted.length
      const paginatedEntries = distanceSorted.slice(skip, skip + safeLimit)
      const items = paginatedEntries
        .map((entry) => {
          const rec = snapshot.recordsByHash[entry.hash]
          if (!rec) return null
          return toMediaGridItem(
            rec,
            Number(entry.distanceKm.toFixed(3)),
            deletedSet.has(rec.hash),
            resolveUrl
          )
        })
        .filter((item): item is NonNullable<typeof item> => Boolean(item))

      return {
        items,
        totalCount,
        page: safePage,
        limit: safeLimit,
        hasMore: skip + safeLimit < totalCount,
      }
    }

    const totalCount = matchingHashes.length
    const paginatedHashes = matchingHashes.slice(skip, skip + safeLimit)
    const items = paginatedHashes
      .map((hash) => snapshot.recordsByHash[hash])
      .filter((rec): rec is NonNullable<typeof rec> => Boolean(rec))
      .map((rec) => toMediaGridItem(rec, undefined, deletedSet.has(rec.hash), resolveUrl))

    return {
      items,
      totalCount,
      page: safePage,
      limit: safeLimit,
      hasMore: skip + safeLimit < totalCount,
    }
  }

  const fetchHeatmapClusters = async (
    lang: string,
    queryParams: HeatmapQueryParams,
    filters: GalleryFilters = {}
  ): Promise<HeatmapApiResponse> => {
    const [snapshot, dicts, albums, deletedList] = await Promise.all([
      loadSnapshot(),
      filters.q && filters.searchField !== 'filename' ? loadDictionaries(lang) : Promise.resolve(undefined),
      filters.album || filters.notInAlbum ? loadAlbums() : Promise.resolve(undefined),
      loadDeleted(),
    ])

    return aggregateViewportHeatmap(
      snapshot,
      {
        north: queryParams.north,
        south: queryParams.south,
        east: queryParams.east,
        west: queryParams.west,
        zoom: Math.min(Math.max(Math.round(queryParams.zoom), 2), 16),
        mode: queryParams.mode,
        filters,
      },
      {
        dicts,
        albums,
        deletedHashes: new Set(deletedList),
      }
    )
  }

  const getFileDetail = async (lang: string, hash: string): Promise<MediaDetail> => {
    const [snapshot, manifest, dicts, deletedList] = await Promise.all([
      loadSnapshot(),
      loadManifest(),
      loadDictionaries(lang),
      loadDeleted(),
    ])
    const record = snapshot.recordsByHash[hash]
    if (!record) {
      throw new DemoApiError(`File not found: ${hash}`, 404)
    }
    return toMediaDetail(record, dicts, deletedList.includes(hash), makeUrlResolver(manifest))
  }

  const fetchSearchSuggestions = async (
    lang: string,
    q: string,
    field: SearchFieldMode = 'labels',
    limit = 10
  ): Promise<SearchSuggestion[]> => {
    const clean = q.trim()
    if (!clean || field === 'filename') return []
    const dicts = await loadDictionaries(lang)
    return computeSearchSuggestions(dicts, clean, field, limit)
  }

  const searchLocations = async (q: string): Promise<LocationSearchResult[]> => {
    const clean = q.trim().toLowerCase()
    if (clean.length < 2) return []
    const all = await loadLocations()
    const prefix = all.filter((item) => item.displayName.toLowerCase().startsWith(clean))
    const contains = all.filter(
      (item) =>
        !item.displayName.toLowerCase().startsWith(clean) &&
        item.displayName.toLowerCase().includes(clean)
    )
    return [...prefix, ...contains].slice(0, 5)
  }

  const listAlbums = async (page = 1, limit = 20): Promise<PaginatedResponse<AlbumSummary>> => {
    const safePage = Math.max(1, Math.floor(page))
    const safeLimit = Math.min(Math.max(1, Math.floor(limit)), 100)
    const skip = (safePage - 1) * safeLimit
    const [albums, snapshot, manifest] = await Promise.all([
      loadAlbums(),
      loadSnapshot(),
      loadManifest(),
    ])
    const thumbResolver = makeAlbumThumbResolver(manifest)
    const totalCount = albums.length
    const items = albums
      .slice(skip, skip + safeLimit)
      .map((album) => toAlbumSummary(album, snapshot, thumbResolver))

    return {
      items,
      totalCount,
      page: safePage,
      limit: safeLimit,
      hasMore: skip + safeLimit < totalCount,
    }
  }

  const getAlbum = async (albumName: string): Promise<AlbumSummary> => {
    const [albums, snapshot, manifest] = await Promise.all([
      loadAlbums(),
      loadSnapshot(),
      loadManifest(),
    ])
    const idx = findAlbumIndexByName(albums, albumName)
    if (idx === -1) {
      throw new DemoApiError(`Album not found: ${albumName}`, 404)
    }
    return toAlbumSummary(albums[idx]!, snapshot, makeAlbumThumbResolver(manifest))
  }

  const createAlbum = async (
    name: string,
    hashes: string[] = []
  ): Promise<{ album: AlbumSummary }> => {
    const cleanName = validateAlbumName(name)
    const cleanHashes = normalizeHashes(hashes)
    const [current, snapshot, manifest] = await Promise.all([
      loadAlbums(),
      loadSnapshot(),
      loadManifest(),
    ])
    if (findAlbumIndexByName(current, cleanName) !== -1) {
      throw new DemoApiError(`Album '${cleanName}' already exists`, 409)
    }
    const created: AlbumRecord = { name: cleanName, hashes: cleanHashes }
    albumsState = [...current, created]
    writeStoredJson(ALBUMS_STORAGE_KEY, albumsState)
    return {
      album: toAlbumSummary(created, snapshot, makeAlbumThumbResolver(manifest)),
    }
  }

  const updateAlbum = async (
    albumName: string,
    patch: { newName?: string; addHashes?: string[]; removeHashes?: string[] }
  ): Promise<{ album: AlbumSummary }> => {
    const [current, snapshot, manifest] = await Promise.all([
      loadAlbums(),
      loadSnapshot(),
      loadManifest(),
    ])
    const idx = findAlbumIndexByName(current, albumName)
    if (idx === -1) {
      throw new DemoApiError(`Album not found: ${albumName}`, 404)
    }
    const existing = current[idx]!
    let nextName = existing.name
    if (patch.newName !== undefined) {
      const candidate = validateAlbumName(patch.newName)
      const collisionIdx = findAlbumIndexByName(current, candidate)
      if (collisionIdx !== -1 && collisionIdx !== idx) {
        throw new DemoApiError(`Album '${candidate}' already exists`, 409)
      }
      nextName = candidate
    }
    let nextHashes = [...existing.hashes]
    if (patch.addHashes !== undefined) {
      const toAdd = normalizeHashes(patch.addHashes)
      const existingSet = new Set(nextHashes)
      for (const h of toAdd) {
        if (!existingSet.has(h)) {
          existingSet.add(h)
          nextHashes.push(h)
        }
      }
    }
    if (patch.removeHashes !== undefined) {
      const toRemove = new Set(normalizeHashes(patch.removeHashes))
      nextHashes = nextHashes.filter((h) => !toRemove.has(h))
    }

    const updated: AlbumRecord = { name: nextName, hashes: nextHashes }
    albumsState = current.map((entry, i) => (i === idx ? updated : entry))
    writeStoredJson(ALBUMS_STORAGE_KEY, albumsState)
    return {
      album: toAlbumSummary(updated, snapshot, makeAlbumThumbResolver(manifest)),
    }
  }

  const deleteAlbum = async (albumName: string): Promise<{ deleted: boolean; name: string }> => {
    const current = await loadAlbums()
    const idx = findAlbumIndexByName(current, albumName)
    if (idx === -1) {
      throw new DemoApiError(`Album not found: ${albumName}`, 404)
    }
    const deletedName = current[idx]!.name
    albumsState = current.filter((_, i) => i !== idx)
    writeStoredJson(ALBUMS_STORAGE_KEY, albumsState)
    return { deleted: true, name: deletedName }
  }

  const getDeleted = async (): Promise<{ hashes: string[]; totalCount: number }> => {
    const hashes = await loadDeleted()
    return { hashes: [...hashes], totalCount: hashes.length }
  }

  const updateDeleted = async (patch: {
    addHashes?: string[]
    removeHashes?: string[]
  }): Promise<{ hashes: string[]; totalCount: number }> => {
    const current = await loadDeleted()
    const next = [...current]
    const seen = new Set(next)

    if (patch.addHashes !== undefined) {
      for (const h of normalizeHashes(patch.addHashes)) {
        if (!seen.has(h)) {
          seen.add(h)
          next.push(h)
        }
      }
    }
    if (patch.removeHashes !== undefined) {
      const toRemove = new Set(normalizeHashes(patch.removeHashes))
      deletedState = next.filter((h) => !toRemove.has(h))
    } else {
      deletedState = next
    }
    writeStoredJson(DELETED_STORAGE_KEY, deletedState)
    return { hashes: [...deletedState], totalCount: deletedState.length }
  }

  const fetchDatabase = async (lang: string): Promise<DatabaseSnapshotResponse> => {
    const [snapshot, dicts, albums, deleted] = await Promise.all([
      loadSnapshot(),
      loadDictionaries(lang),
      loadAlbums(),
      loadDeleted(),
    ])
    return {
      lang: dicts.lang,
      loadedAt: snapshot.loadedAt,
      files: {
        mediaDb: {
          fileName: 'photosphere_database_cloud.json',
          count: snapshot.sortedHashes.length,
          data: snapshot.recordsByHash,
        },
        labels: {
          fileName: `${dicts.lang}_photosphere_image_labelling_database_cloud.json`,
          count: Object.keys(dicts.labels).length,
          data: dicts.labels,
        },
        captions: {
          fileName: `${dicts.lang}_photosphere_image_caption_database_cloud.json`,
          count: Object.keys(dicts.captions).length,
          data: dicts.captions,
        },
        albums: {
          fileName: 'photosphere_albums.json',
          count: albums.length,
          data: albums,
        },
        deleted: {
          fileName: 'photosphere_deleted.json',
          count: deleted.length,
          data: deleted,
        },
      },
    }
  }

  const refreshDatabase = async (lang: string): Promise<RefreshDatabaseResponse> => {
    if (storage) {
      storage.removeItem(ALBUMS_STORAGE_KEY)
      storage.removeItem(DELETED_STORAGE_KEY)
    }
    snapshotPromise = null
    manifestPromise = null
    locationsPromise = null
    dictsPromises.clear()
    albumsState = null
    albumsLoadPromise = null
    deletedState = null
    deletedLoadPromise = null

    const [snapshot, dicts, albums, deleted] = await Promise.all([
      loadSnapshot(),
      loadDictionaries(lang),
      loadAlbums(),
      loadDeleted(),
    ])

    return {
      refreshed: true,
      totalRecords: snapshot.sortedHashes.length,
      totalAlbums: albums.length,
      totalDeleted: deleted.length,
      lang: dicts.lang,
      loadedAt: snapshot.loadedAt,
    }
  }

  return {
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

export type DemoEngine = ReturnType<typeof createDemoEngine>
