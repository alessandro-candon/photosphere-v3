import { existsSync, readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { describe, expect, it } from 'vitest'
import { buildSsrWebManifest, isIosUserAgent } from '../../server/routes/site.webmanifest.get'

const ssrPublicDir = resolve(__dirname, '../../public')
const demoManifestPath = resolve(__dirname, '../../../demo/public/site.webmanifest')

describe('web app manifest and icon assets', () => {
  it('returns standalone display for Android, desktop, and missing user agents', () => {
    const androidUa =
      'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
    const desktopUa =
      'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'

    expect(isIosUserAgent(androidUa)).toBe(false)
    expect(isIosUserAgent(desktopUa)).toBe(false)
    expect(isIosUserAgent(undefined)).toBe(false)

    expect(buildSsrWebManifest(androidUa).display).toBe('standalone')
    expect(buildSsrWebManifest(desktopUa).display).toBe('standalone')
    expect(buildSsrWebManifest(undefined).display).toBe('standalone')
  })

  it('returns browser display for iOS Safari user agents to preserve shortcut behavior', () => {
    const iphoneUa =
      'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1'
    const ipadUa =
      'Mozilla/5.0 (iPad; CPU OS 17_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1'

    expect(isIosUserAgent(iphoneUa)).toBe(true)
    expect(isIosUserAgent(ipadUa)).toBe(true)
    expect(buildSsrWebManifest(iphoneUa).display).toBe('browser')
    expect(buildSsrWebManifest(ipadUa).display).toBe('browser')
  })

  it('references existing separate any and maskable icons in ssr/public', () => {
    const manifest = buildSsrWebManifest(undefined)
    expect(manifest.name).toBe('Photosphere')
    expect(manifest.start_url).toBe('./')
    expect(manifest.scope).toBe('./')

    const purposes = manifest.icons.map((icon) => `${icon.sizes}:${icon.purpose}`)
    expect(purposes).toEqual(['192x192:any', '512x512:any', '192x192:maskable', '512x512:maskable'])

    for (const icon of manifest.icons) {
      const relative = icon.src.replace(/^\.\//, '')
      expect(existsSync(resolve(ssrPublicDir, relative))).toBe(true)
    }

    for (const rootAsset of [
      'favicon.ico',
      'favicon-16x16.png',
      'favicon-32x32.png',
      'apple-touch-icon.png',
    ]) {
      expect(existsSync(resolve(ssrPublicDir, rootAsset))).toBe(true)
    }
  })

  it('ships a valid subpath-safe static manifest for demo/', () => {
    const raw = readFileSync(demoManifestPath, 'utf-8')
    const manifest = JSON.parse(raw) as {
      name: string
      short_name: string
      start_url: string
      scope: string
      display: string
      icons: Array<{ src: string; sizes: string; purpose: string }>
    }

    expect(manifest.name).toBe('Photosphere Demo')
    expect(manifest.start_url).toBe('./')
    expect(manifest.scope).toBe('./')
    expect(manifest.display).toBe('standalone')

    for (const icon of manifest.icons) {
      expect(icon.src.startsWith('./icons/')).toBe(true)
      const relative = icon.src.replace(/^\.\//, '')
      expect(existsSync(resolve(ssrPublicDir, relative))).toBe(true)
    }
  })
})
