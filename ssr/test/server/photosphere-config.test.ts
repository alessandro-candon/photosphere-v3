import { afterEach, describe, expect, it } from 'vitest'
import {
  loadPhotosphereConfigFromEnv,
  parseNonNegativeIntEnv,
} from '../../server/utils/photosphere-config'

describe('photosphere-config env-only loading and cache byte parsing', () => {
  const savedEnv = { ...process.env }

  afterEach(() => {
    for (const key of Object.keys(process.env)) {
      if (!(key in savedEnv)) {
        delete process.env[key]
      }
    }
    Object.assign(process.env, savedEnv)
  })

  it('builds a validated PhotosphereConfig purely from environment variables', () => {
    const cfg = loadPhotosphereConfigFromEnv({
      FIREBASE_API_KEY: 'api-key-123',
      FIREBASE_AUTH_DOMAIN: 'demo.firebaseapp.com',
      FIREBASE_PROJECT_ID: 'demo-proj',
      FIREBASE_STORAGE_BUCKET: 'demo-media-bucket',
      FIREBASE_APP_ID: '1:123:web:abc',
      PHOTOSPHERE_MEDIA_BUCKET: 'demo-media-bucket',
      PHOTOSPHERE_DATA_BUCKET: 'demo-data-bucket',
      ALLOWED_EMAILS: 'Alice@Example.com, bob@example.com',
      ADMIN_EMAIL: 'ALICE@example.com',
      NUXT_PUBLIC_DEFAULT_LANG: 'it',
      GCP_LOCATION: 'europe-west1',
    })

    expect(cfg).not.toBeNull()
    expect(cfg?.gcp).toEqual({ project_id: 'demo-proj', location: 'europe-west1' })
    expect(cfg?.storage).toEqual({
      media_bucket: 'demo-media-bucket',
      media_storage_class: 'ARCHIVE',
      data_bucket: 'demo-data-bucket',
      data_storage_class: 'STANDARD',
    })
    expect(cfg?.firebase.project_id).toBe('demo-proj')
    expect(cfg?.auth.allowed_emails).toEqual(['alice@example.com', 'bob@example.com'])
    expect(cfg?.auth.admin_email).toBe('alice@example.com')
    expect(cfg?.pipeline.default_lang).toBe('it')
  })

  it('returns null when required env vars are missing', () => {
    const cfg = loadPhotosphereConfigFromEnv({
      FIREBASE_PROJECT_ID: 'demo-proj',
    })
    expect(cfg).toBeNull()
  })

  it('parses non-negative integer env vars and preserves explicit zero', () => {
    expect(parseNonNegativeIntEnv('0', 100)).toBe(0)
    expect(parseNonNegativeIntEnv('134217728', 100)).toBe(134217728)
    expect(parseNonNegativeIntEnv(undefined, 100)).toBe(100)
    expect(parseNonNegativeIntEnv('', 100)).toBe(100)
    expect(parseNonNegativeIntEnv('-5', 100)).toBe(100)
    expect(parseNonNegativeIntEnv('not-a-number', 100)).toBe(100)
  })
})
