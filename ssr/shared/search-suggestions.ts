import type { SearchFieldMode } from './constants'
import type { LanguageDictionaries } from './media-index'
import type { SearchSuggestion } from './types'

export const computeSearchSuggestions = (
  dicts: LanguageDictionaries,
  rawQuery: string,
  field?: SearchFieldMode,
  limit = 10
): SearchSuggestion[] => {
  const clean = rawQuery.trim()
  if (!clean || field === 'filename') {
    return []
  }

  const needle = clean.toLowerCase()
  const prefixMatches: SearchSuggestion[] = []
  const substringMatches: SearchSuggestion[] = []
  const seenText = new Set<string>()

  const collectFromDict = (dict: Record<string, string>, kind: 'label' | 'caption') => {
    for (const [rawIdx, text] of Object.entries(dict)) {
      const lower = text.toLowerCase()
      if (!lower.includes(needle)) continue
      const dedupeKey = `${kind}:${lower}`
      if (seenText.has(dedupeKey)) continue
      seenText.add(dedupeKey)

      const entry: SearchSuggestion = {
        text,
        kind,
        index: Number(rawIdx),
      }
      if (lower.startsWith(needle)) {
        prefixMatches.push(entry)
      } else {
        substringMatches.push(entry)
      }
    }
  }

  if (!field || field === 'labels') {
    collectFromDict(dicts.labels, 'label')
  }
  if (!field || field === 'captions') {
    collectFromDict(dicts.captions, 'caption')
  }

  return [...prefixMatches, ...substringMatches].slice(0, limit)
}
