#!/usr/bin/env python3
"""Generate multi-resolution web app icons from docs/assets/icon.jpeg.

Run from repo root:
    uv run --project cli python scripts/generate_icons.py
"""

from __future__ import annotations

from collections import deque
from pathlib import Path
from statistics import median
from PIL import Image, ImageDraw, ImageFilter

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ICON = REPO_ROOT / "docs" / "assets" / "icon.jpeg"
OUTPUT_DIR = REPO_ROOT / "ssr" / "public"
ICONS_DIR = OUTPUT_DIR / "icons"


def sample_navy_color(img: Image.Image, bbox: tuple[int, int, int, int]) -> tuple[int, int, int]:
    """Sample median navy RGB from the solid top-center border of the squircle."""
    minx, miny, maxx, _ = bbox
    cx = (minx + maxx) // 2
    px = img.load()
    rs, gs, bs = [], [], []
    for y in range(miny + 35, miny + 85):
        for x in range(cx - 40, cx + 40):
            r, g, b = px[x, y]
            rs.append(r)
            gs.append(g)
            bs.append(b)
    return (int(median(rs)), int(median(gs)), int(median(bs)))


def find_squircle_bbox(img: Image.Image) -> tuple[int, int, int, int]:
    """Find bounding box of non-white pixels (the centered dark navy squircle)."""
    w, h = img.size
    px = img.load()
    minx, miny, maxx, maxy = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r < 240 or g < 240 or b < 240:
                if x < minx:
                    minx = x
                if y < miny:
                    miny = y
                if x > maxx:
                    maxx = x
                if y > maxy:
                    maxy = y
    if maxx <= minx or maxy <= miny:
        raise ValueError("Could not locate non-white icon artwork in source image")
    return (minx, miny, maxx, maxy)


def build_clean_navy_square(img: Image.Image) -> tuple[Image.Image, tuple[int, int, int]]:
    """Crop the squircle to a square and replace exterior white corners with sampled navy."""
    bbox = find_squircle_bbox(img)
    navy = sample_navy_color(img, bbox)

    minx, miny, maxx, maxy = bbox
    bw = maxx - minx + 1
    bh = maxy - miny + 1
    side = max(bw, bh)
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0

    # Pad by 4px so all 4 outer corners are guaranteed to be in the exterior white region
    pad = 4
    left = max(0, int(round(cx - side / 2.0)) - pad)
    top = max(0, int(round(cy - side / 2.0)) - pad)
    right = min(img.width, left + side + 2 * pad)
    bottom = min(img.height, top + side + 2 * pad)

    crop = img.crop((left, top, right, bottom)).convert("RGB")
    cw, ch = crop.size
    px = crop.load()

    # BFS flood-fill from image edges to detect exterior white + JPEG anti-aliased edge pixels.
    # Stop when hitting pixels close to the dark navy squircle body.
    def is_exterior(r: int, g: int, b: int) -> bool:
        dist_navy = abs(r - navy[0]) + abs(g - navy[1]) + abs(b - navy[2])
        return dist_navy > 45

    mask = Image.new("L", (cw, ch), 0)
    mpx = mask.load()
    q: deque[tuple[int, int]] = deque()

    for x in range(cw):
        for y in (0, ch - 1):
            if is_exterior(*px[x, y]):
                mpx[x, y] = 255
                q.append((x, y))
    for y in range(ch):
        for x in (0, cw - 1):
            if mpx[x, y] == 0 and is_exterior(*px[x, y]):
                mpx[x, y] = 255
                q.append((x, y))

    while q:
        x, y = q.popleft()
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < cw and 0 <= ny < ch and mpx[nx, ny] == 0:
                if is_exterior(*px[nx, ny]):
                    mpx[nx, ny] = 255
                    q.append((nx, ny))

    # Dilate exterior mask slightly into the solid navy border to remove any JPEG ringing
    mask = mask.filter(ImageFilter.MaxFilter(size=9))

    navy_fill = Image.new("RGB", (cw, ch), navy)
    cleaned = Image.composite(navy_fill, crop, mask)

    # Trim the temporary padding back to an exact square
    trim_x = (cw - side) // 2
    trim_y = (ch - side) // 2
    square = cleaned.crop((trim_x, trim_y, trim_x + side, trim_y + side))
    return square, navy


def crop_inner_artwork(square: Image.Image, navy: tuple[int, int, int]) -> Image.Image:
    """Extract a tight centered square around the non-navy globe + V3 artwork."""
    w, h = square.size
    px = square.load()
    minx, miny, maxx, maxy = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if abs(r - navy[0]) + abs(g - navy[1]) + abs(b - navy[2]) > 40:
                if x < minx:
                    minx = x
                if y < miny:
                    miny = y
                if x > maxx:
                    maxx = x
                if y > maxy:
                    maxy = y
    if maxx <= minx or maxy <= miny:
        raise ValueError("Could not locate inner artwork inside navy square")

    aw = maxx - minx + 1
    ah = maxy - miny + 1
    side = max(aw, ah)
    canvas = Image.new("RGB", (side, side), navy)
    artwork = square.crop((minx, miny, maxx + 1, maxy + 1))
    canvas.paste(artwork, ((side - aw) // 2, (side - ah) // 2))
    return canvas


def render_padded_opaque(
    artwork: Image.Image, navy: tuple[int, int, int], size: int, scale: float
) -> Image.Image:
    """Place the tight artwork square centered at `scale` on an opaque navy canvas."""
    canvas = Image.new("RGB", (size, size), navy)
    inner = max(1, int(round(size * scale)))
    resized = artwork.resize((inner, inner), Image.Resampling.LANCZOS)
    offset = (size - inner) // 2
    canvas.paste(resized, (offset, offset))
    return canvas


def render_transparent_squircle(
    artwork: Image.Image,
    navy: tuple[int, int, int],
    size: int,
    scale: float = 0.84,
    corner_radius_ratio: float = 0.22,
) -> Image.Image:
    """Render a crisp rounded-squircle RGBA icon using a 4x supersampled alpha mask."""
    rgb = render_padded_opaque(artwork, navy, size, scale=scale).convert("RGBA")
    ss = 4
    hi = size * ss
    mask_hi = Image.new("L", (hi, hi), 0)
    draw = ImageDraw.Draw(mask_hi)
    radius = int(round(hi * corner_radius_ratio))
    draw.rounded_rectangle((0, 0, hi - 1, hi - 1), radius=radius, fill=255)
    mask = mask_hi.resize((size, size), Image.Resampling.LANCZOS)
    rgb.putalpha(mask)
    return rgb


def main() -> None:
    if not SOURCE_ICON.exists():
        raise FileNotFoundError(f"Source icon not found: {SOURCE_ICON}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ICONS_DIR.mkdir(parents=True, exist_ok=True)

    src = Image.open(SOURCE_ICON).convert("RGB")
    square, navy = build_clean_navy_square(src)
    artwork = crop_inner_artwork(square, navy)
    print(
        f"Sampled navy: #{navy[0]:02x}{navy[1]:02x}{navy[2]:02x}, "
        f"square: {square.size}, inner artwork: {artwork.size}"
    )

    # Transparent rounded-squircle favicons & standard "any" icons (84% artwork fill)
    fav16 = render_transparent_squircle(artwork, navy, 16, scale=0.84)
    fav32 = render_transparent_squircle(artwork, navy, 32, scale=0.84)
    icon192 = render_transparent_squircle(artwork, navy, 192, scale=0.84)
    icon512 = render_transparent_squircle(artwork, navy, 512, scale=0.84)

    fav16.save(OUTPUT_DIR / "favicon-16x16.png", format="PNG", optimize=True)
    fav32.save(OUTPUT_DIR / "favicon-32x32.png", format="PNG", optimize=True)
    # Multi-size favicon.ico (16x16 + 32x32)
    icon512.save(OUTPUT_DIR / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32)])
    icon192.save(ICONS_DIR / "icon-192.png", format="PNG", optimize=True)
    icon512.save(ICONS_DIR / "icon-512.png", format="PNG", optimize=True)

    # Opaque full-bleed iOS apple-touch-icon (180x180, no alpha, 82% artwork fill)
    apple180 = render_padded_opaque(artwork, navy, 180, scale=0.82)
    apple180.save(OUTPUT_DIR / "apple-touch-icon.png", format="PNG", optimize=True)

    # Opaque full-bleed Android maskable icons (61% artwork fill keeps 100% of V3 inside 80% safe circle)
    mask192 = render_padded_opaque(artwork, navy, 192, scale=0.61)
    mask512 = render_padded_opaque(artwork, navy, 512, scale=0.61)
    mask192.save(ICONS_DIR / "icon-192-maskable.png", format="PNG", optimize=True)
    mask512.save(ICONS_DIR / "icon-512-maskable.png", format="PNG", optimize=True)

    print("Generated icons in", OUTPUT_DIR)


if __name__ == "__main__":
    main()
