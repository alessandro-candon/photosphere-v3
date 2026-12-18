import { GEOHASH_PRECISIONS, LANG_REGEX, type GeohashPrecision } from './constants'
import { formatUtcMonthDay } from './date'
import { encodeGeohash, isValidCoordinatePair } from './geohash'
import type { KeyValueDictionary, RawMediaRecord } from './types'

export interface GeohashClusterBucket {
  prefix: string
  count: number
  avgLat: number
  avgLng: number
}

export interface MediaDatabaseSnapshot {
  recordsByHash: Record<string, RawMediaRecord>
  sortedHashes: string[]
  byMonthDay: Record<string, string[]>
  byLabelIndex: Record<number, string[]>
  byCaptionIndex: Record<number, string[]>
  geolocatedHashes: string[]
  unfilteredGeohashBuckets: Record<GeohashPrecision, GeohashClusterBucket[]>
  loadedAt: number
}

export interface LanguageDictionaries {
  lang: string
  labels: KeyValueDictionary
  captions: KeyValueDictionary
  loadedAt: number
}

export const normalizeLanguageCode = (raw: unknown, fallback = 'en'): string => {
  if (typeof raw !== 'string') {
    return fallback
  }
  const clean = raw.trim().toLowerCase()
  return LANG_REGEX.test(clean) ? clean : fallback
}

export const sortMediaHashesDescending = (records: Record<string, RawMediaRecord>): string[] =>
  Object.keys(records).sort((a, b) => {
    const tsA = records[a]?.created_at_timestamp ?? -Infinity
    const tsB = records[b]?.created_at_timestamp ?? -Infinity
    if (tsB !== tsA) {
      return tsB - tsA
    }
    return a.localeCompare(b)
  })

export const buildDerivedMediaIndexes = (
  recordsByHash: Record<string, RawMediaRecord>,
  sortedHashes: string[]
): {
  byMonthDay: Record<string, string[]>
  byLabelIndex: Record<number, string[]>
  byCaptionIndex: Record<number, string[]>
  geolocatedHashes: string[]
  unfilteredGeohashBuckets: Record<GeohashPrecision, GeohashClusterBucket[]>
} => {
  const byMonthDay: Record<string, string[]> = {}
  const byLabelIndex: Record<number, string[]> = {}
  const byCaptionIndex: Record<number, string[]> = {}
  const geolocatedHashes: string[] = []
  const accumulators: Record<
    GeohashPrecision,
    Map<string, { count: number; sumLat: number; sumLng: number }>
  > = {
    2: new Map(),
    3: new Map(),
    4: new Map(),
    5: new Map(),
    6: new Map(),
  }

  for (const hash of sortedHashes) {
    const rec = recordsByHash[hash]
    if (!rec) continue

    if (typeof rec.created_at_timestamp === 'number' && Number.isFinite(rec.created_at_timestamp)) {
      const mmdd = formatUtcMonthDay(rec.created_at_timestamp)
      if (mmdd) {
        if (!byMonthDay[mmdd]) {
          byMonthDay[mmdd] = []
        }
        byMonthDay[mmdd].push(hash)
      }
    }

    for (const labelIndex of new Set(rec.label_indexes)) {
      if (!byLabelIndex[labelIndex]) {
        byLabelIndex[labelIndex] = []
      }
      byLabelIndex[labelIndex].push(hash)
    }

    if (typeof rec.caption_index === 'number' && Number.isInteger(rec.caption_index)) {
      if (!byCaptionIndex[rec.caption_index]) {
        byCaptionIndex[rec.caption_index] = []
      }
      byCaptionIndex[rec.caption_index]!.push(hash)
    }

    if (isValidCoordinatePair(rec.latitude, rec.longitude)) {
      const lat = rec.latitude as number
      const lng = rec.longitude as number
      geolocatedHashes.push(hash)

      const existingGeohash =
        typeof rec.geohash === 'string' ? rec.geohash.trim().toLowerCase() : ''
      const canonicalGeohash =
        existingGeohash.length >= 6 ? existingGeohash : encodeGeohash(lat, lng, 6)
      if (rec.geohash !== canonicalGeohash) {
        rec.geohash = canonicalGeohash
      }

      for (const precision of GEOHASH_PRECISIONS) {
        const prefix = canonicalGeohash.slice(0, precision)
        const map = accumulators[precision]
        const bucket = map.get(prefix)
        if (bucket) {
          bucket.count += 1
          bucket.sumLat += lat
          bucket.sumLng += lng
        } else {
          map.set(prefix, { count: 1, sumLat: lat, sumLng: lng })
        }
      }
    }
  }

  const unfilteredGeohashBuckets = {} as Record<GeohashPrecision, GeohashClusterBucket[]>
  for (const precision of GEOHASH_PRECISIONS) {
    const list: GeohashClusterBucket[] = []
    for (const [prefix, acc] of accumulators[precision].entries()) {
      list.push({
        prefix,
        count: acc.count,
        avgLat: acc.sumLat / acc.count,
        avgLng: acc.sumLng / acc.count,
      })
    }
    unfilteredGeohashBuckets[precision] = list
  }

  return { byMonthDay, byLabelIndex, byCaptionIndex, geolocatedHashes, unfilteredGeohashBuckets }
}

export const buildMediaDatabaseSnapshot = (
  recordsByHash: Record<string, RawMediaRecord>,
  loadedAt = Date.now()
): MediaDatabaseSnapshot => {
  const sortedHashes = sortMediaHashesDescending(recordsByHash)
  const derived = buildDerivedMediaIndexes(recordsByHash, sortedHashes)
  return {
    recordsByHash,
    sortedHashes,
    ...derived,
    loadedAt,
  }
}
