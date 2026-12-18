import { createError, defineEventHandler, readBody } from 'h3'
import { getEventLogger } from '../../services/logger.service'
import { updateDeletedHashes } from '../../utils/deleted-cache'
import { getRuntimeDatabaseNames } from '../../utils/request-parsers'
import { getRuntimeStorageOptions, requireBearerToken } from '../../utils/runtime-storage'

export default defineEventHandler(async (event) => {
  const idToken = requireBearerToken(event)
  const storageOpts = getRuntimeStorageOptions(event)
  const dbNames = getRuntimeDatabaseNames(event)
  const body = (await readBody(event)) as {
    addHashes?: unknown
    removeHashes?: unknown
  } | null

  if (
    !body ||
    typeof body !== 'object' ||
    Array.isArray(body) ||
    (body.addHashes === undefined && body.removeHashes === undefined)
  ) {
    throw createError({
      statusCode: 400,
      statusMessage: 'Request body must provide addHashes or removeHashes',
    })
  }

  const startedAt = Date.now()
  const result = await updateDeletedHashes(
    {
      addHashes: body.addHashes,
      removeHashes: body.removeHashes,
    },
    idToken,
    { ...storageOpts, deletedFileName: dbNames.deletedFileName }
  )

  getEventLogger(event).info(
    {
      actorEmail: event.context.auth?.email,
      totalCount: result.hashes.length,
      gcsGeneration: result.generation,
      durationMs: Date.now() - startedAt,
    },
    'deleted_hashes_mutated'
  )

  return {
    hashes: result.hashes,
    totalCount: result.hashes.length,
  }
})
