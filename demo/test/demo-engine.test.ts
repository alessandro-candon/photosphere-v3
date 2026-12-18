import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { describe, expect, it } from 'vitest'
import { createDemoEngine, type DemoStorageLike } from '../app/utils/demo-engine'

const PUBLIC_DIR = resolve(__dirname, '../public')

const createLocalDiskFetch = (): typeof fetch => {
  return (async (input: string | URL | Request) => {
    const rawUrl = typeof input === 'string' ? input : input instanceof URL ? input.pathname : input.url
    const rel = rawUrl.replace(/^\/+/, '').replace(/^demo-subpath\//, '')
    const fullPath = resolve(PUBLIC_DIR, rel)
    try {
      const content = readFileSync(fullPath, 'utf-8')
      return new Response(content, {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      })
    } catch {
      return new Response(JSON.stringify({ message: 'Not found' }), { status: 404 })
    }
  }) as typeof fetch
}

const createMemoryStorage = (): DemoStorageLike => {
  const map = new Map<string, string>()
  return {
    getItem: (key) => map.get(key) ?? null,
    setItem: (key, value) => map.set(key, value),
    removeItem: (key) => map.delete(key),
  }
}

describe('demo-engine', () => {
  it('lists files, resolves local media URLs with baseURL, and supports EN/IT search', async () => {
    const engine = createDemoEngine({
      baseURL: '/demo-subpath/',
      fetchImpl: createLocalDiskFetch(),
      storage: createMemoryStorage(),
    })

    const all = await engine.listFiles('en', {}, 1, 50)
    expect(all.totalCount).toBeGreaterThanOrEqual(15)
    expect(all.items[0]?.sourceUrl.startsWith('/demo-subpath/demo-media/sources/')).toBe(true)

    const imageItem = all.items.find((item) => item.fileType === 'IMAGE')
    expect(imageItem?.thumbnailUrl?.startsWith('/demo-subpath/demo-media/thumbnails/')).toBe(true)

    const enSearch = await engine.listFiles('en', { q: 'travel', searchField: 'labels' })
    expect(enSearch.totalCount).toBeGreaterThanOrEqual(2)

    const itSearch = await engine.listFiles('it', { q: 'viaggio', searchField: 'labels' })
    expect(itSearch.totalCount).toBe(enSearch.totalCount)

    const suggestions = await engine.fetchSearchSuggestions('it', 'viag', 'labels', 5)
    expect(suggestions.some((s) => s.text === 'viaggio')).toBe(true)
  })

  it('computes heatmap clusters and offline location search', async () => {
    const engine = createDemoEngine({
      baseURL: '/',
      fetchImpl: createLocalDiskFetch(),
      storage: createMemoryStorage(),
    })

    const heatmap = await engine.fetchHeatmapClusters('en', {
      north: 60,
      south: 30,
      east: 30,
      west: -10,
      zoom: 5,
      mode: 'geohash',
    })
    expect(heatmap.totalGeolocatedCount).toBeGreaterThan(0)
    expect(heatmap.points.length).toBeGreaterThan(0)

    const locations = await engine.searchLocations('dub')
    expect(locations.length).toBeGreaterThanOrEqual(1)
    expect(locations[0]?.displayName).toContain('Dubrovnik')
  })

  it('persists album and deleted mutations to storage and resets on refreshDatabase', async () => {
    const storage = createMemoryStorage()
    const engine1 = createDemoEngine({
      baseURL: '/',
      fetchImpl: createLocalDiskFetch(),
      storage,
    })

    const files = await engine1.listFiles('en', {}, 1, 5)
    const firstHash = files.items[0]!.hash

    const created = await engine1.createAlbum('My Static Demo Album', [firstHash])
    expect(created.album.name).toBe('My Static Demo Album')
    expect(created.album.totalFiles).toBe(1)

    await engine1.updateDeleted({ addHashes: [firstHash] })

    // Re-instantiate engine with same storage to verify persistence across reloads
    const engine2 = createDemoEngine({
      baseURL: '/',
      fetchImpl: createLocalDiskFetch(),
      storage,
    })
    const loadedAlbum = await engine2.getAlbum('My Static Demo Album')
    expect(loadedAlbum.totalFiles).toBe(1)

    const deleted = await engine2.getDeleted()
    expect(deleted.hashes).toContain(firstHash)

    // Refresh resets demo state back to initial static JSON
    const refreshed = await engine2.refreshDatabase('en')
    expect(refreshed.refreshed).toBe(true)
    expect(refreshed.totalDeleted).toBe(0)
    await expect(engine2.getAlbum('My Static Demo Album')).rejects.toThrow()
  })
})
