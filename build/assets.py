"""One-off asset pipeline: reference pack -> optimised site images.

Usage (needs Pillow, e.g. from the scratchpad venv):
    python build/assets.py "<reference pack root>" .

Reads  <ref>/shared/{images,illustrations,icons,backgrounds,brand}
Writes <out>/images/{photos,og,illustrations,icons,backgrounds,brand,favicon}
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from PIL import Image, ImageChops

PHOTO_W, PHOTO_H = 1600, 900
SMALL_W, SMALL_H = 800, 450
OG_W, OG_H = 1200, 630
LOGO_W = 600
MARK_PX = 512
DARK_THRESHOLD = 70
ALPHA_THRESHOLD = 16  # ignore faint stray pixels when measuring artwork bounds
FAVICONS = (("favicon-16.png", 16), ("favicon-32.png", 32), ("apple-touch-icon.png", 180),
            ("icon-192.png", 192), ("icon-512.png", 512))


def center_crop(img: Image.Image, ratio: float) -> Image.Image:
    w, h = img.size
    if w / h > ratio:
        nw = round(h * ratio)
        left = (w - nw) // 2
        return img.crop((left, 0, left + nw, h))
    nh = round(w / ratio)
    top = (h - nh) // 2
    return img.crop((0, top, w, top + nh))


def convert_photo(src: Path, name: str, out: Path) -> None:
    img = Image.open(src).convert("RGB")
    img = center_crop(img, PHOTO_W / PHOTO_H)
    big = img.resize((PHOTO_W, PHOTO_H), Image.LANCZOS)
    small = img.resize((SMALL_W, SMALL_H), Image.LANCZOS)
    big.save(out / "photos" / f"{name}-1600.webp", "WEBP", quality=82, method=6)
    small.save(out / "photos" / f"{name}-800.webp", "WEBP", quality=82, method=6)


def og_crop(src: Path, name: str, out: Path) -> None:
    img = Image.open(src).convert("RGB")
    img = center_crop(img, OG_W / OG_H).resize((OG_W, OG_H), Image.LANCZOS)
    img.save(out / "og" / f"{name}.jpg", "JPEG", quality=85, optimize=True, progressive=True)


def trim_logo(src: Path) -> Image.Image:
    img = Image.open(src).convert("RGBA")
    alpha = img.getchannel("A").point(lambda v: 255 if v > ALPHA_THRESHOLD else 0)
    bbox = alpha.getbbox()
    if bbox is None:
        raise SystemExit("logo has no transparency; cannot trim")
    img = img.crop(bbox)
    pad = round(max(img.size) * 0.02)
    canvas = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    canvas.paste(img, (pad, pad))
    return canvas


def make_light_variant(img: Image.Image) -> Image.Image:
    """Near-black opaque pixels -> white, keeping the alpha channel untouched."""
    r, g, b, a = img.split()
    brightest = ImageChops.lighter(ImageChops.lighter(r, g), b)
    dark = brightest.point(lambda v: 255 if v < DARK_THRESHOLD else 0)
    visible = a.point(lambda v: 255 if v > 0 else 0)
    mask = ImageChops.multiply(dark, visible)
    bands = []
    for band in (r, g, b):
        band = band.copy()
        band.paste(255, mask=mask)
        bands.append(band)
    return Image.merge("RGBA", (*bands, a))


def crop_mark(img: Image.Image) -> Image.Image:
    """The house mark sits above the wordmark; split at the first empty row band below mid-height."""
    alpha = img.getchannel("A").point(lambda v: 255 if v > ALPHA_THRESHOLD else 0)
    w, h = img.size
    row_has_ink = [alpha.crop((0, y, w, y + 1)).getbbox() is not None for y in range(h)]
    split = None
    for y in range(int(h * 0.45), int(h * 0.85)):
        if not row_has_ink[y]:
            split = y
            break
    if split is None:
        raise SystemExit("could not find the gap between mark and wordmark")
    mark = img.crop((0, 0, w, split))
    bbox = mark.getchannel("A").point(lambda v: 255 if v > ALPHA_THRESHOLD else 0).getbbox()
    mark = mark.crop(bbox)
    side = max(mark.size)
    pad = round(side * 0.06)
    canvas = Image.new("RGBA", (side + 2 * pad, side + 2 * pad), (0, 0, 0, 0))
    canvas.paste(mark, ((canvas.width - mark.width) // 2, (canvas.height - mark.height) // 2))
    return canvas.resize((MARK_PX, MARK_PX), Image.LANCZOS)


def favicons(mark: Image.Image, out: Path) -> None:
    fav = out / "favicon"
    for fname, size in FAVICONS:
        mark.resize((size, size), Image.LANCZOS).save(fav / fname, "PNG", optimize=True)
    mark.resize((48, 48), Image.LANCZOS).save(fav / "favicon.ico", "ICO", sizes=[(16, 16), (32, 32), (48, 48)])


def copy_vectors(ref: Path, out: Path) -> None:
    for svg in (ref / "shared" / "illustrations").glob("*.svg"):
        shutil.copy2(svg, out / "illustrations" / svg.name)
    for svg in (ref / "shared" / "icons").glob("*.svg"):
        shutil.copy2(svg, out / "icons" / svg.name)
    bg = ref / "shared" / "backgrounds"
    for name in ("gold-arcs.svg", "hero-crimson-overlay.svg", "footer-background.svg"):
        shutil.copy2(bg / name, out / "backgrounds" / name)
    img = Image.open(bg / "footer-background.png").convert("RGB")
    ratio = img.width / img.height
    img.resize((1600, round(1600 / ratio)), Image.LANCZOS).save(
        out / "backgrounds" / "footer-background.webp", "WEBP", quality=80, method=6)


def main(ref_root: Path, out_root: Path) -> None:
    out = out_root / "images"
    for sub in ("photos", "og", "illustrations", "icons", "backgrounds", "brand", "favicon"):
        (out / sub).mkdir(parents=True, exist_ok=True)

    photos = sorted((ref_root / "shared" / "images").glob("*.png"))
    for src in photos:
        convert_photo(src, src.stem, out)
        og_crop(src, src.stem, out)
    print(f"photos: {len(photos)} x (1600w, 800w webp + og jpg)")

    logo = trim_logo(ref_root / "shared" / "brand" / "al-ain-approval-original.png")
    ratio = logo.width / logo.height
    logo_small = logo.resize((LOGO_W, round(LOGO_W / ratio)), Image.LANCZOS)
    logo_small.save(out / "brand" / "logo.png", "PNG", optimize=True)
    make_light_variant(logo_small).save(out / "brand" / "logo-light.png", "PNG", optimize=True)
    mark = crop_mark(logo)
    mark.save(out / "brand" / "mark.png", "PNG", optimize=True)
    favicons(mark, out)
    print(f"brand: logo {logo_small.size}, mark {mark.size}, favicons {len(FAVICONS)} + ico")

    copy_vectors(ref_root, out)
    print("vectors: illustrations, icons, backgrounds copied; footer-background.webp written")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(Path(sys.argv[1]), Path(sys.argv[2]))
