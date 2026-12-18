import { defineEventHandler } from 'h3'
import { getDeletedHashes } from '../../utils/deleted-cache'
import { getRuntimeDatabaseNames } from '../../utils/request-parsers'
import { getRuntimeStorageOptions, requireBearerToken } from '../../utils/runtime-storage'

export default defineEventHandler(async (event) => {
  const idToken = requireBearerToken(event)
  const storageOpts = getRuntimeStorageOptions(event)
  const dbNames = getRuntimeDatabaseNames(event)

  const hashes = await getDeletedHashes(idToken, {
    ...storageOpts,
    deletedFileName: dbNames.deletedFileName,
  })

  return {
    hashes,
    totalCount: hashes.length,
  }
})
