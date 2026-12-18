import { defineEventHandler, getQuery } from 'h3'
import { useRuntimeConfig } from '#imports'
import { computeSearchSuggestions } from '#shared/search-suggestions'
import type { SearchSuggestion } from '#shared/types'
import { getLanguageDictionaries, normalizeLanguageCode } from '../../utils/file-database-cache'
import {
  getRuntimeDatabaseNames,
  parsePaginationParams,
  parseSearchFieldParam,
} from '../../utils/request-parsers'
import { getRuntimeStorageOptions, requireBearerToken } from '../../utils/runtime-storage'

export type SearchSuggestionItem = SearchSuggestion

export default defineEventHandler(async (event) => {
  const query = getQuery(event)
  const field = parseSearchFieldParam(query.field, 'field')
  const rawQ = typeof query.q === 'string' ? query.q.trim() : ''
  if (!rawQ || field === 'filename') {
    return { suggestions: [] as SearchSuggestionItem[] }
  }

  const { limit } = parsePaginationParams(query, 10, 25)
  const cfg = useRuntimeConfig(event)
  const idToken = requireBearerToken(event)
  const storageOpts = getRuntimeStorageOptions(event)
  const dbNames = getRuntimeDatabaseNames(event)
  const lang = normalizeLanguageCode(query.lang, cfg.public?.defaultLang || 'en')

  const dicts = await getLanguageDictionaries(lang, idToken, {
    ...storageOpts,
    labelsSuffix: dbNames.labelsSuffix,
    captionsSuffix: dbNames.captionsSuffix,
  })

  return {
    suggestions: computeSearchSuggestions(dicts, rawQ, field, limit),
  }
})
