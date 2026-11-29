import { resolve } from 'node:path'
import { createError } from 'h3'
import { normalizeHashes } from './albums-cache'
import { createAsyncMutex, createSingleFlight } from './async-mutex'
import {
  ensureMountedVolumeDirAsync,
  getDefaultCacheDir,
  loadJsonDatabaseWithMetadata,
  writeFileAtomicAsync,
  type StorageOptions,
} from './storage-download'
import { uploadDataFile } from './storage-upload'

const DELETED_FILENAME = 'photosphere_deleted.json'

export interface DeletedMutationResult {
  hashes: string[]
  generation: string | null
}

let deletedCache: string[] | null = null
let deletedGeneration: string | null = null
let deletedEpoch = 0
const withDeletedWriteLock = createAsyncMutex()
const deletedSingleFlight = createSingleFlight<string, string[]>()

export const invalidateDeletedCache = (): void => {
  deletedEpoch += 1
  deletedCache = null
  deletedGeneration = null
  deletedSingleFlight.clear()
}

export const getCachedDeletedGeneration = (): string | null => deletedGeneration

export const setCachedDeletedGenerationForTests = (gen: string | null): void => {
  deletedGeneration = gen
}

export const validateDeletedPayload = (raw: unknown): string[] => {
  if (!Array.isArray(raw)) {
    throw createError({
      statusCode: 500,
      statusMessage: 'Invalid photosphere_deleted.json: expected array of SHA-1 hashes',
    })
  }
  return normalizeHashes(raw)
}

export const getDeletedHashes = async (
  idToken: string,
  options?: StorageOptions & { deletedFileName?: string }
): Promise<string[]> => {
  if (deletedCache && !options?.forceRefresh) {
    return deletedCache
  }
  const fileName = options?.deletedFileName || DELETED_FILENAME
  const entryEpoch = deletedEpoch

  const loadDeleted = async (): Promise<string[]> => {
    try {
      const loaded = await loadJsonDatabaseWithMetadata(
        fileName,
        fileName,
        idToken,
        validateDeletedPayload,
        options
      )
      if (entryEpoch === deletedEpoch) {
        deletedCache = loaded.data
        deletedGeneration = loaded.generation
      }
      return loaded.data
    } catch (error) {
      if ((error as { statusCode?: number }).statusCode === 404) {
        if (entryEpoch === deletedEpoch) {
          deletedCache = []
          deletedGeneration = '0'
        }
        return []
      }
      throw error
    }
  }

  if (options?.forceRefresh) {
    return await loadDeleted()
  }

  return await deletedSingleFlight.run(`${fileName}:${entryEpoch}`, loadDeleted)
}

const persistDeletedWriteThrough = async (
  nextHashes: string[],
  idToken: string,
  options?: StorageOptions & { deletedFileName?: string }
): Promise<string | null> => {
  const fileName = options?.deletedFileName || DELETED_FILENAME
  const validated = validateDeletedPayload(nextHashes)
  const serialized = JSON.stringify(validated, null, 2)

  // Upload to GCS first with ifGenerationMatch; failure must leave local disk & memory untouched
  let uploadResult: { generation: string | null }
  try {
    uploadResult = await uploadDataFile(fileName, serialized, idToken, {
      ...options,
      ifGenerationMatch: deletedGeneration,
    })
  } catch (error) {
    if ((error as { statusCode?: number }).statusCode === 409) {
      throw createError({
        statusCode: 409,
        statusMessage:
          'Conflict: Deleted media list was modified concurrently; please reload and retry',
      })
    }
    throw error
  }

  const mountedDir = await ensureMountedVolumeDirAsync(
    undefined,
    options?.mountedVolumePath ||
      process.env.PHOTOSPHERE_MOUNTED_VOLUME_PATH ||
      getDefaultCacheDir()
  )
  const localPath = resolve(mountedDir, fileName)
  const metaPath = `${localPath}.meta.json`
  await writeFileAtomicAsync(localPath, serialized)
  await writeFileAtomicAsync(metaPath, JSON.stringify({ generation: uploadResult.generation }))

  deletedEpoch += 1
  deletedSingleFlight.clear()
  deletedCache = validated
  deletedGeneration = uploadResult.generation

  return deletedGeneration
}

export const updateDeletedHashes = async (
  patch: { addHashes?: unknown; removeHashes?: unknown },
  idToken: string,
  options?: StorageOptions & { deletedFileName?: string }
): Promise<DeletedMutationResult> => {
  return await withDeletedWriteLock(async () => {
    const current = await getDeletedHashes(idToken, options)
    let nextHashes = [...current]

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

    const generation = await persistDeletedWriteThrough(nextHashes, idToken, options)
    return {
      hashes: nextHashes,
      generation,
    }
  })
}
