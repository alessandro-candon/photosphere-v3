import { effectScope, ref } from 'vue'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { useGalleryFilters } from '../../app/composables/useGalleryFilters'
import { useMediaFeed } from '../../app/composables/useMediaFeed'
import { useMediaLightbox } from '../../app/composables/useMediaLightbox'
import { appendGalleryFilterParams } from '../../app/composables/usePhotosphereApi'
import { useAppI18n } from '../../app/i18n'
import { en } from '../../app/i18n/locales/en'
import { it as itMessages } from '../../app/i18n/locales/it'
import { useAuthStore } from '../../app/stores/auth'
import { useFilterStore } from '../../app/stores/filters'
import { useSelectionStore } from '../../app/stores/selection'
import { useSettingsStore } from '../../app/stores/settings'
import type { GalleryFilters, MediaGridItem } from '../../app/types'
import {
  formatCompactDate,
  formatMediaDateTime,
  formatTimelineDateGroup,
  formatUtcMonthDay,
  toEpochMilliseconds,
} from '../../shared'
import { setMockNavigateTo, setMockNuxtApp, setMockRoute } from '../nuxt-imports-stub'

const makeGridItem = (idx: number): MediaGridItem => ({
  hash: idx.toString(16).padStart(40, '0'),
  fileType: 'IMAGE',
  createdAt: '2024-05-09T10:00:00Z',
  createdAtTimestamp: 1715248800 + idx,
  fileName: `IMG_${idx}.jpg`,
  hasThumbnail: true,
  thumbnailUrl: `/api/media/${idx.toString(16).padStart(40, '0')}?variant=thumbnail`,
  sourceUrl: `/api/media/${idx.toString(16).padStart(40, '0')}?variant=source`,
  latitude: 45.4642,
  longitude: 9.19,
  geohash: 'u0nd9h',
})

describe('Shared Date Helpers, useMediaFeed Race Cancellation & useMediaLightbox', () => {
  const originalFetch = globalThis.fetch

  beforeEach(() => {
    setActivePinia(createPinia())
    setMockNuxtApp({})
    setMockRoute({ path: '/', query: {}, params: {} })
    setMockNavigateTo(async () => {})
  })

  afterEach(() => {
    globalThis.fetch = originalFetch
  })

  it('formats timestamps consistently across timeline, lightbox, and inspector modes in en and it', () => {
    expect(toEpochMilliseconds(1715248800)).toBe(1715248800000)
    expect(toEpochMilliseconds(1715248800000)).toBe(1715248800000)
    expect(formatUtcMonthDay(1715248800)).toBe('05-09')
    expect(formatTimelineDateGroup(null)).toBe('Undated')
    expect(formatTimelineDateGroup(null, 'it')).toBe('Senza data')
    expect(formatMediaDateTime(null, null)).toBe('')
    expect(formatMediaDateTime(null, '2024-05-09')).toBe('2024-05-09')
    expect(formatCompactDate(null)).toBe('Unknown date')
    expect(formatCompactDate(null, 'it')).toBe('Data sconosciuta')
    expect(formatTimelineDateGroup(1715248800, 'it')).not.toBe('')
    expect(formatCompactDate('2024-05-09T10:00:00Z', 'it')).toContain('2024')
  })

  it('cancels stale loadInitial requests via AbortController without clobbering loading state', async () => {
    const authStore = useAuthStore()
    authStore.setSession(
      { uid: 'u1', email: 'u@example.com', displayName: null, photoURL: null },
      'tok'
    )
    authStore.setInitialized(true)

    const filters = ref<GalleryFilters>({})
    let callCount = 0
    let resolveSecond!: (res: Response) => void

    globalThis.fetch = vi.fn((_url: string | URL | Request, init?: RequestInit) => {
      callCount += 1
      if (callCount === 1) {
        return new Promise<Response>((_resolve, reject) => {
          init?.signal?.addEventListener('abort', () => {
            reject(new DOMException('Aborted', 'AbortError'))
          })
        })
      }
      return new Promise<Response>((resolve) => {
        resolveSecond = resolve
      })
    }) as unknown as typeof fetch

    const feed = useMediaFeed(() => filters.value, 20)
    expect(feed.loading.value).toBe(true)

    // Trigger filter change while first request is still pending
    filters.value = { fileType: 'IMAGE' }
    await Promise.resolve()
    await Promise.resolve()

    // First request aborted, but second is still pending so loading must stay true
    expect(feed.loading.value).toBe(true)

    resolveSecond(
      new Response(
        JSON.stringify({
          items: [makeGridItem(2)],
          totalCount: 1,
          page: 1,
          limit: 20,
          hasMore: false,
        }),
        { status: 200 }
      )
    )
    await new Promise((r) => setTimeout(r, 10))
    expect(feed.loading.value).toBe(false)
    expect(feed.items.value.map((i) => i.fileName)).toEqual(['IMG_2.jpg'])
  })

  it('caches MediaDetail by hash, invalidates on language change, and auto-paginates on nextItem', async () => {
    const authStore = useAuthStore()
    authStore.setSession(
      { uid: 'u1', email: 'u@example.com', displayName: null, photoURL: null },
      'tok'
    )

    const items = ref<MediaGridItem[]>([makeGridItem(1)])
    const hasMore = ref(true)
    const loadMore = vi.fn(async () => {
      items.value.push(makeGridItem(2))
      hasMore.value = false
    })

    const detailFetchMock = vi.fn(async (url: string | URL | Request) => {
      const target = String(url)
      const isIt = target.includes('lang=it')
      return new Response(
        JSON.stringify({
          ...makeGridItem(target.includes('0002') ? 2 : 1),
          labels: [isIt ? 'cane' : 'dog'],
          caption: isIt ? 'Un cane' : 'A dog',
        }),
        { status: 200 }
      )
    }) as unknown as typeof fetch
    globalThis.fetch = detailFetchMock

    const lightbox = useMediaLightbox({ items, hasMore, loadMore })
    await lightbox.openLightbox(0)
    expect(lightbox.activeDetail.value?.labels).toEqual(['dog'])
    expect(detailFetchMock).toHaveBeenCalledTimes(1)

    // Re-opening item 0 uses cached detail
    await lightbox.nextItem()
    expect(loadMore).toHaveBeenCalledTimes(1)
    expect(lightbox.activeItem.value?.fileName).toBe('IMG_2.jpg')
    await lightbox.prevItem()
    expect(detailFetchMock).toHaveBeenCalledTimes(2)

    // Changing language clears detailCache and re-fetches active item
    useSettingsStore().setLocale('it')
    await new Promise((r) => setTimeout(r, 10))
    expect(lightbox.activeDetail.value?.labels).toEqual(['cane'])
    expect(detailFetchMock).toHaveBeenCalledTimes(3)
  })
})

const collectKeyPaths = (obj: Record<string, unknown>, prefix = ''): string[] => {
  const keys: string[] = []
  for (const [k, v] of Object.entries(obj)) {
    const path = prefix ? `${prefix}.${k}` : k
    if (v && typeof v === 'object' && !Array.isArray(v)) {
      keys.push(...collectKeyPaths(v as Record<string, unknown>, path))
    } else {
      keys.push(path)
    }
  }
  return keys.sort()
}

describe('i18n catalogs & reactive locale switching', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
  })

  it('maintains 100% key parity between en and it dictionaries and updates translations reactively', () => {
    expect(collectKeyPaths(en)).toEqual(collectKeyPaths(itMessages))

    const settingsStore = useSettingsStore()
    const { t, locale } = useAppI18n()

    expect(locale.value).toBe('en')
    expect(t('nav.photos')).toBe('Photos')
    expect(t('albums.itemCount', { count: 1 }, 1)).toBe('1 item')
    expect(t('albums.itemCount', { count: 3 }, 3)).toBe('3 items')

    settingsStore.setLocale('it')
    expect(locale.value).toBe('it')
    expect(t('nav.photos')).toBe('Foto')
    expect(t('settings.title')).toBe('Impostazioni')
    expect(t('albums.itemCount', { count: 1 }, 1)).toBe('1 elemento')
    expect(t('albums.itemCount', { count: 3 }, 3)).toBe('3 elementi')
  })
})

describe('useSelectionStore', () => {
  beforeEach(() => {
    setActivePinia(createPinia())
  })

  it('activates selecting on first toggleHash and resets selecting when last hash is deselected', () => {
    const selectionStore = useSelectionStore()
    expect(selectionStore.selecting).toBe(false)
    expect(selectionStore.selectedCount).toBe(0)

    selectionStore.toggleHash('hash-1')
    expect(selectionStore.selecting).toBe(true)
    expect(selectionStore.selectedCount).toBe(1)

    selectionStore.toggleHash('hash-2')
    expect(selectionStore.selecting).toBe(true)
    expect(selectionStore.selectedCount).toBe(2)

    selectionStore.toggleHash('hash-1')
    expect(selectionStore.selecting).toBe(true)
    expect(selectionStore.selectedCount).toBe(1)

    selectionStore.toggleHash('hash-2')
    expect(selectionStore.selecting).toBe(false)
    expect(selectionStore.selectedCount).toBe(0)
  })

  it('clears all hashes and exits selecting mode via clearSelection', () => {
    const selectionStore = useSelectionStore()
    selectionStore.toggleHash('hash-1')
    selectionStore.toggleHash('hash-2')
    expect(selectionStore.selecting).toBe(true)

    selectionStore.clearSelection()
    expect(selectionStore.selecting).toBe(false)
    expect(selectionStore.selectedCount).toBe(0)
    expect(selectionStore.selectedList).toEqual([])
  })
})

describe('useFilterStore & useGalleryFilters', () => {
  const originalFetch = globalThis.fetch

  beforeEach(() => {
    setActivePinia(createPinia())
    setMockNuxtApp({})
    setMockRoute({ path: '/', query: {}, params: {} })
    setMockNavigateTo(async () => {})
  })

  afterEach(() => {
    globalThis.fetch = originalFetch
  })

  it('hydrates from URL query and persists active filters across navigation between / and /map', async () => {
    const navigateMock = vi.fn(async () => {})
    setMockNavigateTo(navigateMock)
    setMockRoute({ path: '/', query: { q: 'cat', searchField: 'labels' } })

    const scope1 = effectScope()
    const first = scope1.run(() => useGalleryFilters())!
    expect(first.filters.value).toEqual({ q: 'cat', searchField: 'labels' })
    scope1.stop()

    // Simulate navigating to /map with empty query string; Pinia preserves active filters
    setMockRoute({ path: '/map', query: {} })
    const scope2 = effectScope()
    const second = scope2.run(() => useGalleryFilters())!
    await Promise.resolve()

    expect(second.filters.value).toEqual({ q: 'cat', searchField: 'labels' })
    expect(navigateMock).toHaveBeenCalledWith({
      path: '/map',
      query: { q: 'cat', searchField: 'labels' },
    })

    await second.clearAllFilters()
    expect(second.filters.value).toEqual({})
    expect(navigateMock).toHaveBeenLastCalledWith({ path: '/map', query: {} })
    scope2.stop()

    // Filename scope round-trips through route query
    setMockRoute({ path: '/', query: { q: 'IMG_001', searchField: 'filename' } })
    const scope3 = effectScope()
    const third = scope3.run(() => useGalleryFilters())!
    expect(third.filters.value).toEqual({ q: 'IMG_001', searchField: 'filename' })
    scope3.stop()

    // onlyDeleted filter round-trips through route query and appends to API URLSearchParams
    setMockRoute({ path: '/', query: { onlyDeleted: 'true' } })
    const scope4 = effectScope()
    const fourth = scope4.run(() => useGalleryFilters())!
    expect(fourth.filters.value).toEqual({ onlyDeleted: true })
    const params = new URLSearchParams()
    appendGalleryFilterParams(params, fourth.filters.value, { includeSpatial: true })
    expect(params.get('onlyDeleted')).toBe('true')
    scope4.stop()
  })

  it('manages search suggestions and location search state including errors', async () => {
    const filterStore = useFilterStore()
    globalThis.fetch = vi.fn(async (url: string | URL | Request) => {
      const target = String(url)
      if (target.includes('/api/search/suggestions')) {
        return new Response(
          JSON.stringify({
            suggestions: [{ text: 'sunset', kind: 'label', index: 4 }],
          }),
          { status: 200 }
        )
      }
      if (target.includes('q=fail')) {
        return new Response(JSON.stringify({ message: 'Nominatim unavailable' }), {
          status: 502,
          statusText: 'Bad Gateway',
        })
      }
      return new Response(
        JSON.stringify({
          results: [{ placeId: '1', displayName: 'Milan, Italy', lat: 45.4642, lng: 9.19 }],
        }),
        { status: 200 }
      )
    }) as unknown as typeof fetch

    await filterStore.handleSuggestionQuery({ q: 'su', field: 'labels' })
    expect(filterStore.suggestions).toEqual([{ text: 'sunset', kind: 'label', index: 4 }])

    await filterStore.handleSuggestionQuery({ q: ' ', field: 'labels' })
    expect(filterStore.suggestions).toEqual([])

    await filterStore.handleSuggestionQuery({ q: 'IMG_1234', field: 'filename' })
    expect(filterStore.suggestions).toEqual([])

    await filterStore.handleLocationSearch('Milan')
    expect(filterStore.locationLoading).toBe(false)
    expect(filterStore.locationError).toBe('')
    expect(filterStore.locationResults).toEqual([
      { placeId: '1', displayName: 'Milan, Italy', lat: 45.4642, lng: 9.19 },
    ])

    await filterStore.handleLocationSearch('fail')
    expect(filterStore.locationLoading).toBe(false)
    expect(filterStore.locationResults).toEqual([])
    expect(filterStore.locationError).toBe('Nominatim unavailable')
  })
})
