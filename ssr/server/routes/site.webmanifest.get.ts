import { defineEventHandler, getHeader, setHeader } from 'h3'

const IOS_UA_PATTERN = /\b(iPhone|iPod|iPad)\b/i

export const isIosUserAgent = (userAgent: string | undefined): boolean =>
  Boolean(userAgent && IOS_UA_PATTERN.test(userAgent))

export const buildSsrWebManifest = (userAgent: string | undefined) => ({
  id: './',
  name: 'Photosphere',
  short_name: 'Photosphere',
  description: 'Personal photo and video gallery',
  start_url: './',
  scope: './',
  display: isIosUserAgent(userAgent) ? 'browser' : 'standalone',
  background_color: '#0b0f17',
  theme_color: '#0b0f17',
  icons: [
    { src: './icons/icon-192.png', sizes: '192x192', type: 'image/png', purpose: 'any' },
    { src: './icons/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'any' },
    {
      src: './icons/icon-192-maskable.png',
      sizes: '192x192',
      type: 'image/png',
      purpose: 'maskable',
    },
    {
      src: './icons/icon-512-maskable.png',
      sizes: '512x512',
      type: 'image/png',
      purpose: 'maskable',
    },
  ],
})

export default defineEventHandler((event) => {
  const userAgent = getHeader(event, 'user-agent')
  setHeader(event, 'content-type', 'application/manifest+json; charset=utf-8')
  setHeader(event, 'vary', 'User-Agent')
  setHeader(event, 'cache-control', 'public, max-age=3600')
  return JSON.stringify(buildSsrWebManifest(userAgent))
})
