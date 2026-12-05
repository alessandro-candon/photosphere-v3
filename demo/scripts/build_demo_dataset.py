#!/usr/bin/env python3
"""Auto-discover media from resources/ and build optimized static demo assets & JSON databases."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from PIL import ExifTags, Image, ImageOps

try:
    import pillow_heif  # type: ignore[import-not-found]

    pillow_heif.register_heif_opener()
    HEIF_SUPPORTED = True
except Exception:
    HEIF_SUPPORTED = False

REPO_ROOT = Path(__file__).resolve().parents[2]
RESOURCES_IMAGES = REPO_ROOT / "resources" / "original_images"
RESOURCES_VIDEOS = REPO_ROOT / "resources" / "original_videos"
OVERRIDES_PATH = Path(__file__).resolve().parent / "metadata_overrides.json"
DEMO_PUBLIC = REPO_ROOT / "demo" / "public"
DATA_DIR = DEMO_PUBLIC / "demo-data"
SOURCES_DIR = DEMO_PUBLIC / "demo-media" / "sources"
THUMBS_DIR = DEMO_PUBLIC / "demo-media" / "thumbnails"

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic"}
VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".webm"}
BASE32 = "0123456789bcdefghjkmnpqrstuvwxyz"

DEMO_LOCATIONS = [
    {"placeId": "rome", "displayName": "Rome, Italy", "lat": 41.9028, "lng": 12.4964},
    {"placeId": "florence", "displayName": "Florence, Italy", "lat": 43.7696, "lng": 11.2558},
    {"placeId": "paris", "displayName": "Paris, France", "lat": 48.8566, "lng": 2.3522},
    {"placeId": "dubrovnik", "displayName": "Dubrovnik, Croatia", "lat": 42.6407, "lng": 18.1077},
    {"placeId": "barcelona", "displayName": "Barcelona, Spain", "lat": 41.3874, "lng": 2.1686},
    {"placeId": "lisbon", "displayName": "Lisbon, Portugal", "lat": 38.7223, "lng": -9.1393},
    {"placeId": "zurich", "displayName": "Zurich, Switzerland", "lat": 47.3769, "lng": 8.5417},
    {"placeId": "reykjavik", "displayName": "Reykjavik, Iceland", "lat": 64.1466, "lng": -21.9426},
    {"placeId": "tokyo", "displayName": "Tokyo, Japan", "lat": 35.6762, "lng": 139.6503},
    {"placeId": "kyoto", "displayName": "Kyoto, Japan", "lat": 35.0116, "lng": 135.7681},
    {"placeId": "new-york", "displayName": "New York, United States", "lat": 40.7128, "lng": -74.0060},
    {"placeId": "san-francisco", "displayName": "San Francisco, United States", "lat": 37.7749, "lng": -122.4194},
]

FALLBACK_DATES = [
    "2026-08-18T17:45:00Z",
    "2026-06-12T10:30:00Z",
    "2026-03-22T15:10:00Z",
    "2025-11-09T16:20:00Z",
    "2025-09-03T18:55:00Z",
    "2025-07-19T11:15:00Z",
    "2025-04-27T09:40:00Z",
    "2025-01-14T14:05:00Z",
    "2024-10-30T17:00:00Z",
    "2024-08-05T19:25:00Z",
    "2024-05-16T12:50:00Z",
    "2024-02-21T08:35:00Z",
    "2023-11-12T16:15:00Z",
    "2023-07-29T18:10:00Z",
    "2023-04-08T10:05:00Z",
    "2022-10-19T15:40:00Z",
    "2022-06-24T19:00:00Z",
    "2021-09-11T13:20:00Z",
    "2021-03-17T09:50:00Z",
    "2020-08-14T17:30:00Z",
]

THEMES = [
    {
        "labels_en": ["travel", "landscape", "golden hour", "photography"],
        "labels_it": ["viaggio", "paesaggio", "ora d'oro", "fotografia"],
        "caption_en": "Scenic travel moment captured in warm natural light.",
        "caption_it": "Scatto di viaggio catturato con calda luce naturale.",
        "albums": ["Travel Highlights", "Nature & Light"],
    },
    {
        "labels_en": ["architecture", "city", "street", "travel"],
        "labels_it": ["architettura", "città", "strada", "viaggio"],
        "caption_en": "Urban geometry and architectural details along a city walk.",
        "caption_it": "Geometrie urbane e dettagli architettonici lungo una passeggiata in città.",
        "albums": ["Travel Highlights", "Urban & Architecture"],
    },
    {
        "labels_en": ["nature", "outdoors", "atmosphere", "photography"],
        "labels_it": ["natura", "all'aperto", "atmosfera", "fotografia"],
        "caption_en": "Quiet outdoor scene framed with rich color and depth.",
        "caption_it": "Scena all'aperto tranquilla incorniciata con colori ricchi e profondità.",
        "albums": ["Nature & Light"],
    },
    {
        "labels_en": ["portrait", "light", "editorial", "photography"],
        "labels_it": ["ritratto", "luce", "editoriale", "fotografia"],
        "caption_en": "Expressive composition highlighting texture and ambient light.",
        "caption_it": "Composizione espressiva che valorizza texture e luce ambientale.",
        "albums": ["Editorial & Portraits"],
    },
]

VIDEO_THEME = {
    "labels_en": ["video", "motion", "travel", "clip"],
    "labels_it": ["video", "movimento", "viaggio", "clip"],
    "caption_en": "High-resolution demo video clip included in the local gallery.",
    "caption_it": "Clip video demo ad alta risoluzione inclusa nella galleria locale.",
    "albums": ["Travel Highlights"],
}


def encode_geohash(lat: float, lng: float, precision: int = 6) -> str:
    min_lat, max_lat = -90.0, 90.0
    min_lng, max_lng = -180.0, 180.0
    is_even = True
    bit = 0
    ch = 0
    out: list[str] = []
    while len(out) < precision:
        if is_even:
            mid = (min_lng + max_lng) / 2.0
            if lng >= mid:
                ch = (ch << 1) | 1
                min_lng = mid
            else:
                ch = ch << 1
                max_lng = mid
        else:
            mid = (min_lat + max_lat) / 2.0
            if lat >= mid:
                ch = (ch << 1) | 1
                min_lat = mid
            else:
                ch = ch << 1
                max_lat = mid
        is_even = not is_even
        bit += 1
        if bit == 5:
            out.append(BASE32[ch])
            bit = 0
            ch = 0
    return "".join(out)


def sha1_file(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _dms_to_decimal(dms: Any, ref: str) -> float | None:
    try:
        degrees = float(dms[0])
        minutes = float(dms[1])
        seconds = float(dms[2])
        val = degrees + minutes / 60.0 + seconds / 3600.0
        if ref in ("S", "W"):
            val = -val
        return round(val, 6)
    except Exception:
        return None


def extract_exif_date_and_gps(img: Image.Image) -> tuple[str | None, float | None, float | None]:
    exif = img.getexif()
    if not exif:
        return None, None, None

    raw_dt = exif.get(36867) or exif.get(306)
    iso_date: str | None = None
    if isinstance(raw_dt, str):
        try:
            dt = datetime.strptime(raw_dt.strip(), "%Y:%m:%d %H:%M:%S").replace(tzinfo=timezone.utc)
            iso_date = dt.isoformat().replace("+00:00", "Z")
        except ValueError:
            iso_date = None

    lat: float | None = None
    lng: float | None = None
    try:
        gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
        if gps_ifd:
            lat = _dms_to_decimal(gps_ifd.get(2), str(gps_ifd.get(1, "N")))
            lng = _dms_to_decimal(gps_ifd.get(4), str(gps_ifd.get(3, "E")))
    except Exception:
        pass

    return iso_date, lat, lng


def extract_author_hint(filename: str) -> str | None:
    stem = Path(filename).stem
    match = re.match(r"^pexels-([a-zA-Z0-9_-]+?)-\d+(?:-\d+)?$", stem)
    if not match:
        return None
    raw = match.group(1)
    if raw.isdigit() or raw == "pexels-user":
        return None
    cleaned = re.sub(r"[-_]+", " ", raw).strip()
    return cleaned.title() if cleaned else None


def save_resized_webp(src: Path, dest: Path, max_dim: int, quality: int) -> None:
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)
        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGB")
        img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        img.save(dest, format="WEBP", quality=quality, method=6)


def save_video_thumbnail_webp(src: Path, dest: Path, max_dim: int, quality: int) -> bool:
    try:
        import av  # type: ignore[import-not-found]

        with av.open(str(src)) as container:
            video_stream = next((s for s in container.streams if s.type == "video"), None)
            if video_stream is None:
                return False
            frame_img: Image.Image | None = None
            for i, frame in enumerate(container.decode(video_stream)):
                frame_img = frame.to_image()
                if i >= 15:
                    break
            if frame_img is None:
                return False
            rotate_raw = video_stream.metadata.get("rotate")
            if rotate_raw in ("90", "180", "270"):
                frame_img = frame_img.rotate(-int(rotate_raw), expand=True)
            if frame_img.mode not in ("RGB", "RGBA"):
                frame_img = frame_img.convert("RGB")
            frame_img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
            frame_img.save(dest, format="WEBP", quality=quality, method=6)
            return True
    except Exception as exc:
        print(f"[warn] Could not extract video thumbnail for {src.name}: {exc}")
        return False


def main() -> None:
    overrides: dict[str, Any] = {}
    if OVERRIDES_PATH.exists():
        overrides = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))

    for d in (DATA_DIR, SOURCES_DIR, THUMBS_DIR):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)

    discovered: list[tuple[Path, str]] = []
    if RESOURCES_IMAGES.exists():
        for p in sorted(RESOURCES_IMAGES.iterdir()):
            if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                if p.suffix.lower() == ".heic" and not HEIF_SUPPORTED:
                    print(f"[skip] HEIC not supported in current Python env: {p.name}")
                    continue
                discovered.append((p, "IMAGE"))

    if RESOURCES_VIDEOS.exists():
        for p in sorted(RESOURCES_VIDEOS.iterdir()):
            if p.is_file() and p.suffix.lower() in VIDEO_EXTS:
                discovered.append((p, "VIDEO"))

    label_en_to_idx: dict[str, int] = {}
    labels_en: dict[str, str] = {}
    labels_it: dict[str, str] = {}
    captions_en: dict[str, str] = {}
    captions_it: dict[str, str] = {}
    media_db: dict[str, Any] = {}
    manifest: dict[str, dict[str, str | None]] = {}
    album_map: dict[str, list[str]] = {}

    for idx, (src_path, kind) in enumerate(discovered):
        filename = src_path.name
        file_hash = sha1_file(src_path)
        override = overrides.get(filename, {})

        exif_date: str | None = None
        exif_lat: float | None = None
        exif_lng: float | None = None
        if kind == "IMAGE":
            with Image.open(src_path) as img:
                exif_date, exif_lat, exif_lng = extract_exif_date_and_gps(img)

        loc = DEMO_LOCATIONS[idx % len(DEMO_LOCATIONS)]
        created_at = override.get("created_at") or exif_date or FALLBACK_DATES[idx % len(FALLBACK_DATES)]
        dt = datetime.fromisoformat(created_at.replace("Z", "+00:00")).astimezone(timezone.utc)
        ts = int(dt.timestamp())

        # Slight deterministic jitter so points in the same city spread naturally on zoom
        jitter_lat = ((idx % 5) - 2) * 0.004
        jitter_lng = (((idx // 5) % 5) - 2) * 0.004
        lat = override.get("lat", exif_lat if exif_lat is not None else round(loc["lat"] + jitter_lat, 6))
        lng = override.get("lng", exif_lng if exif_lng is not None else round(loc["lng"] + jitter_lng, 6))
        geohash = encode_geohash(lat, lng, 6) if lat is not None and lng is not None else None

        theme = VIDEO_THEME if kind == "VIDEO" else THEMES[idx % len(THEMES)]
        item_labels_en = list(override.get("labels_en", theme["labels_en"]))
        item_labels_it = list(override.get("labels_it", theme["labels_it"]))
        city_name = loc["displayName"].split(",")[0].strip().lower()
        if city_name not in item_labels_en:
            item_labels_en.append(city_name)
            item_labels_it.append(city_name)

        author = extract_author_hint(filename)
        caption_en = override.get("caption_en") or (
            f"{theme['caption_en']} ({loc['displayName']}, photo by {author})."
            if author
            else f"{theme['caption_en']} ({loc['displayName']})."
        )
        caption_it = override.get("caption_it") or (
            f"{theme['caption_it']} ({loc['displayName']}, foto di {author})."
            if author
            else f"{theme['caption_it']} ({loc['displayName']})."
        )

        label_indexes: list[int] = []
        for l_en, l_it in zip(item_labels_en, item_labels_it):
            if l_en not in label_en_to_idx:
                l_idx = len(label_en_to_idx)
                label_en_to_idx[l_en] = l_idx
                labels_en[str(l_idx)] = l_en
                labels_it[str(l_idx)] = l_it
            label_indexes.append(label_en_to_idx[l_en])

        caption_idx = idx
        captions_en[str(caption_idx)] = caption_en
        captions_it[str(caption_idx)] = caption_it

        if kind == "IMAGE":
            source_rel = f"demo-media/sources/{file_hash}.webp"
            thumb_rel = f"demo-media/thumbnails/{file_hash}.webp"
            save_resized_webp(src_path, DEMO_PUBLIC / source_rel, max_dim=1600, quality=84)
            save_resized_webp(src_path, DEMO_PUBLIC / thumb_rel, max_dim=420, quality=78)
            manifest[file_hash] = {"source": source_rel, "thumbnail": thumb_rel}
            thumb_uri: str | None = f"gs://photosphere-demo/thumbnails/{file_hash}.webp"
        else:
            source_rel = f"demo-media/sources/{file_hash}{src_path.suffix.lower()}"
            shutil.copy2(src_path, DEMO_PUBLIC / source_rel)
            thumb_rel = f"demo-media/thumbnails/{file_hash}.webp"
            if save_video_thumbnail_webp(src_path, DEMO_PUBLIC / thumb_rel, max_dim=420, quality=78):
                manifest[file_hash] = {"source": source_rel, "thumbnail": thumb_rel}
                thumb_uri = f"gs://photosphere-demo/thumbnails/{file_hash}.webp"
            else:
                manifest[file_hash] = {"source": source_rel, "thumbnail": None}
                thumb_uri = None

        media_db[file_hash] = {
            "hash": file_hash,
            "average_hash": file_hash[:16],
            "source_bucket_uri": f"gs://photosphere-demo/media/{filename}",
            "thumbnail_bucket_uri": thumb_uri,
            "file_type": kind,
            "created_at": created_at,
            "created_at_timestamp": ts,
            "latitude": lat,
            "longitude": lng,
            "geohash": geohash,
            "label_indexes": label_indexes,
            "caption_index": caption_idx,
        }

        for album_name in override.get("albums", theme["albums"]):
            album_map.setdefault(album_name, []).append(file_hash)

    albums_payload = [{"name": name, "hashes": hashes} for name, hashes in album_map.items() if hashes]

    def write_json(name: str, payload: Any) -> None:
        (DATA_DIR / name).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    write_json("photosphere_database_cloud.json", media_db)
    write_json("en_photosphere_image_labelling_database_cloud.json", labels_en)
    write_json("it_photosphere_image_labelling_database_cloud.json", labels_it)
    write_json("en_photosphere_image_caption_database_cloud.json", captions_en)
    write_json("it_photosphere_image_caption_database_cloud.json", captions_it)
    write_json("photosphere_albums.json", albums_payload)
    write_json("photosphere_deleted.json", [])
    write_json("locations.json", DEMO_LOCATIONS)
    write_json("media_manifest.json", manifest)

    total_bytes = sum(p.stat().st_size for p in DEMO_PUBLIC.rglob("*") if p.is_file())
    print(
        f"Generated {len(media_db)} media records ({len(albums_payload)} albums) -> "
        f"{total_bytes / (1024 * 1024):.2f} MB in {DEMO_PUBLIC}"
    )


if __name__ == "__main__":
    main()
