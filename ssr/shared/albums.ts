import type { MediaDatabaseSnapshot } from './media-index'
import type { AlbumRecord, AlbumSummary, RawMediaRecord } from './types'

export type AlbumThumbnailUrlResolver = (hash: string, rec?: RawMediaRecord) => string

export const defaultAlbumThumbnailUrlResolver: AlbumThumbnailUrlResolver = (hash) =>
  `/api/media/${hash}?variant=thumbnail`

export const findAlbumIndexByName = (albums: AlbumRecord[], targetName: string): number => {
  const trimmed = targetName.trim()
  const exactIdx = albums.findIndex((a) => a.name === trimmed)
  if (exactIdx !== -1) return exactIdx
  const lower = trimmed.toLowerCase()
  return albums.findIndex((a) => a.name.trim().toLowerCase() === lower)
}

export const toAlbumSummary = (
  album: AlbumRecord,
  snapshot?: MediaDatabaseSnapshot | null,
  resolveThumbnailUrl: AlbumThumbnailUrlResolver = defaultAlbumThumbnailUrlResolver
): AlbumSummary => {
  const coverThumbnails: string[] = []
  for (const hash of album.hashes) {
    if (coverThumbnails.length >= 4) break
    let rec: RawMediaRecord | undefined
    if (snapshot) {
      rec = snapshot.recordsByHash[hash]
      if (!rec) continue
      if (rec.thumbnail_bucket_uri === null && rec.file_type !== 'IMAGE') continue
    }
    coverThumbnails.push(resolveThumbnailUrl(hash, rec))
  }
  return {
    name: album.name,
    totalFiles: album.hashes.length,
    coverThumbnails,
  }
}
