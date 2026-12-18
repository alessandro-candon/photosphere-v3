export const SUPPORTED_LANGUAGES = [
  { code: 'en', label: 'English' },
  { code: 'it', label: 'Italiano' },
] as const

export type SupportedLocale = (typeof SUPPORTED_LANGUAGES)[number]['code']

export const normalizeSupportedLocale = (
  raw: unknown,
  fallback: SupportedLocale = 'en'
): SupportedLocale => {
  if (typeof raw !== 'string') {
    return fallback
  }
  const clean = raw.trim().toLowerCase()
  if (clean === 'it' || clean.startsWith('it-')) {
    return 'it'
  }
  if (clean === 'en' || clean.startsWith('en-')) {
    return 'en'
  }
  return fallback
}
