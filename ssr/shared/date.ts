export type DateLocale = 'en' | 'it'

const resolveIntlLocale = (locale: DateLocale): string => (locale === 'it' ? 'it-IT' : 'en-US')

export const toEpochMilliseconds = (timestamp: number): number =>
  Math.abs(timestamp) < 1e11 ? timestamp * 1000 : timestamp

const toValidDate = (timestamp: number | null | undefined): Date | null => {
  if (timestamp === null || timestamp === undefined || !Number.isFinite(timestamp)) {
    return null
  }
  const date = new Date(toEpochMilliseconds(timestamp))
  return Number.isNaN(date.getTime()) ? null : date
}

export const formatUtcMonthDay = (timestamp: number): string | null => {
  const date = toValidDate(timestamp)
  if (!date) {
    return null
  }
  const month = String(date.getUTCMonth() + 1).padStart(2, '0')
  const day = String(date.getUTCDate()).padStart(2, '0')
  return `${month}-${day}`
}

/**
 * Day-section grouping key for MediaTimelineGrid (date-only + localized 'Undated' fallback).
 */
export const formatTimelineDateGroup = (
  timestamp: number | null | undefined,
  locale: DateLocale = 'en'
): string => {
  const date = toValidDate(timestamp)
  if (!date) {
    return locale === 'it' ? 'Senza data' : 'Undated'
  }
  return date.toLocaleDateString(resolveIntlLocale(locale), {
    weekday: 'short',
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

/**
 * Full date+time string for MediaLightbox (returns '' when timestamp and fallback are missing).
 */
export const formatMediaDateTime = (
  timestamp: number | null | undefined,
  fallbackIso?: string | null,
  locale: DateLocale = 'en'
): string => {
  const date = toValidDate(timestamp)
  if (!date) {
    return fallbackIso || ''
  }
  return date.toLocaleString(resolveIntlLocale(locale))
}

/**
 * Compact date string for MapInspectDrawer cards (returns localized 'Unknown date' when missing).
 */
export const formatCompactDate = (
  iso: string | null | undefined,
  locale: DateLocale = 'en'
): string => {
  if (!iso) return locale === 'it' ? 'Data sconosciuta' : 'Unknown date'
  const parsed = new Date(iso)
  if (Number.isNaN(parsed.getTime())) return iso
  return parsed.toLocaleDateString(resolveIntlLocale(locale), {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}
