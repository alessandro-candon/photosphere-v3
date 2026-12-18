import { createError, defineEventHandler, getQuery } from 'h3'
import { useRuntimeConfig } from '#imports'
import { getDeletedHashes } from '../../utils/deleted-cache'
import {
  getLanguageDictionaries,
  getMediaDatabase,
  normalizeLanguageCode,
} from '../../utils/file-database-cache'
import { toMediaDetail } from '../../utils/file-filters'
import { getRuntimeDatabaseNames, parseSha1Param } from '../../utils/request-parsers'
import { getRuntimeStorageOptions, requireBearerToken } from '../../utils/runtime-storage'

export default defineEventHandler(async (event) => {
  const hash = parseSha1Param(event, 'hash', 'file')
  const cfg = useRuntimeConfig(event)
  const idToken = requireBearerToken(event)
  const storageOpts = getRuntimeStorageOptions(event)
  const dbNames = getRuntimeDatabaseNames(event)
  const query = getQuery(event)
  const lang = normalizeLanguageCode(query.lang, cfg.public?.defaultLang || 'en')

  const [snapshot, dicts, deletedList] = await Promise.all([
    getMediaDatabase(idToken, {
      ...storageOpts,
      dbFileName: dbNames.dbFileName,
    }),
    getLanguageDictionaries(lang, idToken, {
      ...storageOpts,
      labelsSuffix: dbNames.labelsSuffix,
      captionsSuffix: dbNames.captionsSuffix,
    }),
    getDeletedHashes(idToken, {
      ...storageOpts,
      deletedFileName: dbNames.deletedFileName,
    }).catch(() => [] as string[]),
  ])

  const record = snapshot.recordsByHash[hash]
  if (!record) {
    throw createError({
      statusCode: 404,
      statusMessage: `File not found: ${hash}`,
    })
  }

  return toMediaDetail(record, dicts, deletedList.includes(record.hash))
})
