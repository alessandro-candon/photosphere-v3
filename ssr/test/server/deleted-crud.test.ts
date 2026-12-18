import { IncomingMessage, ServerResponse } from 'node:http'
import { mkdtempSync, readFileSync, rmSync } from 'node:fs'
import { Socket } from 'node:net'
import { tmpdir } from 'node:os'
import { resolve } from 'node:path'
import { createEvent, type H3Event } from 'h3'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import deletedGetHandler from '../../server/api/deleted/index.get'
import deletedPatchHandler from '../../server/api/deleted/index.patch'
import fileDetailHandler from '../../server/api/files/[hash].get'
import filesListHandler from '../../server/api/files/index.get'
import { attachRequestLogger } from '../../server/middleware/00.request-logger'
import { invalidateAlbumsCache } from '../../server/utils/albums-cache'
import { getDeletedHashes, invalidateDeletedCache } from '../../server/utils/deleted-cache'
import { invalidateFileDatabaseCache } from '../../server/utils/file-database-cache'
import { setMockRuntimeConfig } from '../nuxt-imports-stub'

const HASH_1 = 'a1b2c3d4e5f60718293a4b5c6d7e8f9012345678'
const HASH_2 = '0123456789abcdef0123456789abcdef01234567'

const makeEvent = (
  path: string,
  options: { method?: string; body?: unknown; params?: Record<string, string> } = {}
): H3Event => {
  const req = new IncomingMessage(new Socket())
  req.url = path
  req.method = options.method || 'GET'
  req.headers.authorization = 'Bearer tok-deleted'
  if (options.body !== undefined) {
    const raw = JSON.stringify(options.body)
    req.headers['content-type'] = 'application/json'
    req.headers['content-length'] = String(Buffer.byteLength(raw))
    req.push(raw)
    req.push(null)
  }
  const res = new ServerResponse(req)
  const event = createEvent(req, res)
  if (options.params) {
    event.context.params = options.params
  }
  event.context.auth = { uid: 'u1', email: 'user@example.com', email_verified: true }
  event.context.idToken = 'tok-deleted'
  attachRequestLogger(event)
  return event
}

describe('Soft-Delete API (/api/deleted), Optimistic Concurrency & Filtering', () => {
  const tempDirs: string[] = []
  const originalFetch = globalThis.fetch

  beforeEach(() => {
    invalidateDeletedCache()
    invalidateAlbumsCache()
    invalidateFileDatabaseCache()
  })

  afterEach(() => {
    globalThis.fetch = originalFetch
    invalidateDeletedCache()
    invalidateAlbumsCache()
    invalidateFileDatabaseCache()
    for (const dir of tempDirs.splice(0)) {
      rmSync(dir, { recursive: true, force: true })
    }
  })

  const setupTestStorage = (options: { uploadMode?: 'ok' | '412' | '500' } = {}) => {
    const vol = mkdtempSync(resolve(tmpdir(), 'ps-deleted-'))
    tempDirs.push(vol)

    setMockRuntimeConfig({
      public: { defaultLang: 'en' },
      storage: { dataBucket: 'data-bkt', mediaBucket: 'media-bkt', mountedVolumePath: vol },
      database: {
        jsonFileName: 'photosphere_database_cloud.json',
        labelsJsonFileName: 'photosphere_image_labelling_database_cloud.json',
        captionsJsonFileName: 'photosphere_image_caption_database_cloud.json',
        albumsJsonFileName: 'photosphere_albums.json',
        deletedJsonFileName: 'photosphere_deleted.json',
      },
    })

    const mediaDb = {
      [HASH_1]: {
        hash: HASH_1,
        average_hash: null,
        source_bucket_uri: 'gs://media-bkt/1.jpg',
        thumbnail_bucket_uri: 'gs://media-bkt/t1.jpg',
        file_type: 'IMAGE',
        created_at: null,
        created_at_timestamp: 200,
        latitude: null,
        longitude: null,
        geohash: null,
        label_indexes: [0],
        caption_index: 0,
      },
      [HASH_2]: {
        hash: HASH_2,
        average_hash: null,
        source_bucket_uri: 'gs://media-bkt/2.mp4',
        thumbnail_bucket_uri: 'gs://media-bkt/t2.jpg',
        file_type: 'VIDEO',
        created_at: null,
        created_at_timestamp: 100,
        latitude: null,
        longitude: null,
        geohash: null,
        label_indexes: [],
        caption_index: null,
      },
    }

    let remoteGeneration = 200
    let remoteDeleted: string[] = [HASH_1]
    let currentUploadMode = options.uploadMode || 'ok'

    globalThis.fetch = vi.fn(async (url: string | URL | Request, init?: RequestInit) => {
      const target = String(url)
      if (target.includes('photosphere_database_cloud.json')) {
        return new Response(JSON.stringify(mediaDb), { status: 200 })
      }
      if (target.includes('labelling')) {
        return new Response(JSON.stringify({ '0': 'dog' }), { status: 200 })
      }
      if (target.includes('caption')) {
        return new Response(JSON.stringify({ '0': 'A dog' }), { status: 200 })
      }
      if (target.includes('photosphere_deleted.json') && init?.method === 'POST') {
        if (currentUploadMode === '412') {
          return new Response('precondition failed', { status: 412 })
        }
        if (currentUploadMode === '500') {
          return new Response('upstream error', { status: 500 })
        }
        const expectedGen = (init.headers as Record<string, string>)['x-goog-if-generation-match']
        expect(expectedGen).toBe(String(remoteGeneration))
        remoteDeleted = JSON.parse(String(init.body))
        remoteGeneration += 1
        return new Response(JSON.stringify({ generation: String(remoteGeneration) }), {
          status: 200,
          headers: { 'x-goog-generation': String(remoteGeneration) },
        })
      }
      return new Response(JSON.stringify(remoteDeleted), {
        status: 200,
        headers: { 'x-goog-generation': String(remoteGeneration) },
      })
    }) as unknown as typeof fetch

    return {
      vol,
      setUploadMode: (m: 'ok' | '412' | '500') => {
        currentUploadMode = m
      },
    }
  }

  it('reads/updates deleted hashes, exposes markedForDeletion DTO flag, and filters onlyDeleted', async () => {
    const { vol } = setupTestStorage()

    const initial = await deletedGetHandler(makeEvent('/api/deleted'))
    expect(initial).toEqual({ hashes: [HASH_1], totalCount: 1 })

    // GET /api/files marks HASH_1 and leaves HASH_2 unmarked
    const allFiles = await filesListHandler(makeEvent('/api/files'))
    expect(allFiles.items.map((i) => [i.hash, i.markedForDeletion])).toEqual([
      [HASH_1, true],
      [HASH_2, false],
    ])

    // GET /api/files?onlyDeleted=true returns only HASH_1
    const onlyDel = await filesListHandler(makeEvent('/api/files?onlyDeleted=true'))
    expect(onlyDel.items.map((i) => i.hash)).toEqual([HASH_1])

    // GET /api/files/[hash] includes markedForDeletion
    const detail1 = await fileDetailHandler(
      makeEvent(`/api/files/${HASH_1}`, { params: { hash: HASH_1 } })
    )
    expect(detail1.markedForDeletion).toBe(true)

    // PATCH /api/deleted adds HASH_2 (deduped) and removes HASH_1
    const patchEv = makeEvent('/api/deleted', {
      method: 'PATCH',
      body: { addHashes: [HASH_1, HASH_2, HASH_2], removeHashes: [HASH_1] },
    })
    const logSpy = vi.spyOn(patchEv.context.logger!, 'info')
    const updated = await deletedPatchHandler(patchEv)
    expect(updated).toEqual({ hashes: [HASH_2], totalCount: 1 })
    expect(logSpy).toHaveBeenCalledWith(
      expect.objectContaining({ totalCount: 1 }),
      'deleted_hashes_mutated'
    )

    const diskJson = JSON.parse(
      readFileSync(resolve(vol, 'photosphere_deleted.json'), 'utf-8')
    ) as string[]
    expect(diskJson).toEqual([HASH_2])
  })

  it('rejects invalid payloads, handles 412/500 safely without mutating caches, and preserves generation across restarts', async () => {
    const { vol, setUploadMode } = setupTestStorage()

    await deletedGetHandler(makeEvent('/api/deleted'))
    const diskBefore = readFileSync(resolve(vol, 'photosphere_deleted.json'), 'utf-8')

    await expect(
      deletedPatchHandler(makeEvent('/api/deleted', { method: 'PATCH', body: {} }))
    ).rejects.toMatchObject({ statusCode: 400 })

    await expect(
      deletedPatchHandler(
        makeEvent('/api/deleted', { method: 'PATCH', body: { addHashes: ['bad-hash'] } })
      )
    ).rejects.toMatchObject({ statusCode: 400 })

    setUploadMode('412')
    await expect(
      deletedPatchHandler(
        makeEvent('/api/deleted', { method: 'PATCH', body: { addHashes: [HASH_2] } })
      )
    ).rejects.toMatchObject({ statusCode: 409 })
    expect(readFileSync(resolve(vol, 'photosphere_deleted.json'), 'utf-8')).toBe(diskBefore)
    expect(
      await getDeletedHashes('tok-deleted', { dataBucket: 'data-bkt', mountedVolumePath: vol })
    ).toEqual([HASH_1])

    setUploadMode('500')
    await expect(
      deletedPatchHandler(
        makeEvent('/api/deleted', { method: 'PATCH', body: { addHashes: [HASH_2] } })
      )
    ).rejects.toMatchObject({ statusCode: 502 })
    expect(readFileSync(resolve(vol, 'photosphere_deleted.json'), 'utf-8')).toBe(diskBefore)

    // Warm disk-cache restart preserves generation sidecar
    setUploadMode('ok')
    invalidateDeletedCache()
    const afterRestart = await deletedPatchHandler(
      makeEvent('/api/deleted', { method: 'PATCH', body: { addHashes: [HASH_2] } })
    )
    expect(afterRestart).toEqual({ hashes: [HASH_1, HASH_2], totalCount: 2 })
    const meta = JSON.parse(
      readFileSync(resolve(vol, 'photosphere_deleted.json.meta.json'), 'utf-8')
    ) as { generation: string }
    expect(meta.generation).toBe('201')
  })
})
