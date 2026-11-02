"""Asset pipeline output checks (Task 1).

Runs against the committed images/ folder. Reads PNG / WebP / ICO headers with
struct so the test suite has no Pillow dependency.
"""
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IMG = ROOT / "images"

PHOTOS = [
    "al-ain-architecture", "consultancy-team", "planning-documents", "municipal-architecture",
    "abu-dhabi-skyline", "infrastructure-road", "storm-water-drainage", "road-and-traffic",
    "district-cooling-development", "district-cooling-plant", "pipeline-infrastructure",
    "parking-design", "building-entrance", "villa-design", "building-design",
    "structural-inspection", "fire-safety-system", "construction-site", "courtyard-architecture",
]

ILLUSTRATIONS = [
    "building-entrance", "building", "civil-defense", "construction-demolition", "district-cooling",
    "electricity-water", "environmental", "idas", "municipality", "noc", "parking", "pipeline",
    "road-design", "sewerage", "storm-water", "structural-evaluation", "telecom", "traffic-transport",
    "urban-planning", "utilities", "villa",
]


def png_size(path: Path):
    with path.open("rb") as f:
        head = f.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", f"{path} is not a PNG"
    return struct.unpack(">II", head[16:24])


def jpeg_size(path: Path):
    with path.open("rb") as f:
        data = f.read()
    assert data[:2] == b"\xff\xd8", f"{path} is not a JPEG"
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + seg_len
    raise AssertionError(f"no SOF marker in {path}")


def webp_size(path: Path):
    with path.open("rb") as f:
        data = f.read(40)
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP", f"{path} is not WebP"
    chunk = data[12:16]
    if chunk == b"VP8X":
        w = 1 + int.from_bytes(data[24:27], "little")
        h = 1 + int.from_bytes(data[27:30], "little")
        return w, h
    if chunk == b"VP8 ":
        w = int.from_bytes(data[26:28], "little") & 0x3FFF
        h = int.from_bytes(data[28:30], "little") & 0x3FFF
        return w, h
    if chunk == b"VP8L":
        b = data[21:25]
        w = 1 + (((b[1] & 0x3F) << 8) | b[0])
        h = 1 + (((b[3] & 0x0F) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
        return w, h
    raise AssertionError(f"unknown WebP chunk {chunk!r} in {path}")


class AssetsExist(unittest.TestCase):
    def test_photos_two_sizes(self):
        for name in PHOTOS:
            big = IMG / "photos" / f"{name}-1600.webp"
            small = IMG / "photos" / f"{name}-800.webp"
            self.assertTrue(big.exists(), big)
            self.assertTrue(small.exists(), small)
            self.assertEqual(webp_size(big)[0], 1600, big)
            self.assertEqual(webp_size(small)[0], 800, small)
            self.assertEqual(webp_size(big), (1600, 900), big)

    def test_og_crops(self):
        for name in PHOTOS:
            og = IMG / "og" / f"{name}.jpg"
            self.assertTrue(og.exists(), og)
            self.assertEqual(jpeg_size(og), (1200, 630), og)

    def test_brand(self):
        logo = IMG / "brand" / "logo.png"
        light = IMG / "brand" / "logo-light.png"
        mark = IMG / "brand" / "mark.png"
        for p in (logo, light, mark):
            self.assertTrue(p.exists(), p)
        w, h = png_size(logo)
        self.assertEqual(w, 600)
        self.assertTrue(0.5 < h / w < 2.0, "logo should be trimmed to the stacked artwork, roughly square")
        self.assertEqual(png_size(light), (w, h))
        mw, mh = png_size(mark)
        self.assertEqual(mw, mh, "mark must be square")
        self.assertEqual(mw, 512)
        fav = IMG / "favicon"
        for fname, size in (("favicon-32.png", 32), ("favicon-16.png", 16), ("apple-touch-icon.png", 180),
                            ("icon-192.png", 192), ("icon-512.png", 512)):
            self.assertEqual(png_size(fav / fname), (size, size), fname)
        ico = fav / "favicon.ico"
        self.assertTrue(ico.exists())
        self.assertEqual(ico.read_bytes()[:4], b"\x00\x00\x01\x00")

    def test_vectors(self):
        for name in ILLUSTRATIONS:
            self.assertTrue((IMG / "illustrations" / f"{name}.svg").exists(), name)
        sprite = (IMG / "icons" / "sprite.svg").read_text(encoding="utf-8")
        self.assertIn('id="municipality"', sprite)
        self.assertIn('id="whatsapp"', sprite)
        self.assertTrue((IMG / "icons" / "arrow-right.svg").exists())
        bg = IMG / "backgrounds"
        self.assertTrue((bg / "footer-background.webp").exists())
        self.assertEqual(webp_size(bg / "footer-background.webp")[0], 1600)
        self.assertFalse((bg / "footer-background.png").exists(), "WebP only; PNG fallback dropped")
        self.assertTrue((bg / "gold-arcs.svg").exists())
        self.assertTrue((bg / "hero-crimson-overlay.svg").exists())


if __name__ == "__main__":
    unittest.main()
