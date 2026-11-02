"""Build-time site checker: broken links/anchors, image attributes, duplicate ids, h1 count,
JSON-LD validity and forbidden strings. Returns a list of "page: problem" strings."""
from __future__ import annotations

import json
import posixpath
from html.parser import HTMLParser
from pathlib import Path

FORBIDDEN = ("gcee", "lorem", "layout concept", "to be supplied", "pending review", "sign-in concept",
             "s3.amazonaws", "font-awesome")
SKIP_PREFIXES = ("http://", "https://", "//", "mailto:", "tel:", "javascript:", "data:", "sms:")


class _Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []  # (kind, url)
        self.ids: list[str] = []
        self.h1 = 0
        self.img_problems: list[str] = []
        self.ld: list[str] = []
        self._in_ld = False
        self._ld_buf: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a and a["id"]:
            self.ids.append(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag in ("a", "link") and a.get("href"):
            self.links.append(("href", a["href"]))
        if tag in ("img", "script", "source", "iframe") and a.get("src"):
            self.links.append(("src", a["src"]))
        if tag in ("img", "source") and a.get("srcset"):
            for part in a["srcset"].split(","):
                url = part.strip().split(" ")[0]
                if url:
                    self.links.append(("src", url))
        if tag == "use" and a.get("href"):
            self.links.append(("src", a["href"]))
        if tag == "img":
            if "alt" not in a:
                self.img_problems.append(f"img without alt: {a.get('src')}")
            if not a.get("width") or not a.get("height"):
                self.img_problems.append(f"img without width/height: {a.get('src')}")
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld = True
            self._ld_buf = []

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append("".join(self._ld_buf))

    def handle_data(self, data):
        if self._in_ld:
            self._ld_buf.append(data)


def _parse(path: Path) -> _Collector:
    c = _Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def check_site(out_root: Path, public_paths: list[str], asset_root: Path | None = None) -> list[str]:
    out_root = Path(out_root)
    problems: list[str] = []
    parsed: dict[str, _Collector] = {}

    def get(rel: str) -> _Collector | None:
        if rel in parsed:
            return parsed[rel]
        f = out_root / rel
        if not f.exists() and asset_root is not None:
            f = Path(asset_root) / rel
        if not f.exists() or f.suffix.lower() not in (".html", ".htm"):
            return None
        parsed[rel] = _parse(f)
        return parsed[rel]

    def exists(rel: str) -> bool:
        if (out_root / rel).exists():
            return True
        return asset_root is not None and (Path(asset_root) / rel).exists()

    for page in public_paths:
        col = get(page)
        if col is None:
            problems.append(f"{page}: file missing")
            continue
        page_dir = posixpath.dirname(page)
        raw = (out_root / page).read_text(encoding="utf-8").lower()

        if col.h1 != 1:
            problems.append(f"{page}: h1 count {col.h1}")
        seen = set()
        for i in col.ids:
            if i in seen:
                problems.append(f"{page}: duplicate id '{i}'")
            seen.add(i)
        for prob in col.img_problems:
            problems.append(f"{page}: {prob}")
        for block in col.ld:
            try:
                json.loads(block)
            except ValueError as e:
                problems.append(f"{page}: invalid JSON-LD ({e})")
        for word in FORBIDDEN:
            if word in raw:
                problems.append(f"{page}: forbidden string '{word}'")

        for kind, url in col.links:
            if url.startswith(SKIP_PREFIXES) or url == "#":
                continue
            path_part, _, frag = url.partition("#")
            path_part = path_part.split("?")[0]
            if not path_part:
                if frag and frag not in col.ids:
                    problems.append(f"{page}: missing anchor '#{frag}'")
                continue
            target = posixpath.normpath(posixpath.join(page_dir, path_part)) if page_dir else posixpath.normpath(path_part)
            if not exists(target):
                problems.append(f"{page}: unresolved {kind} '{url}'")
                continue
            if frag and target.endswith((".html", ".htm")):
                tcol = get(target)
                if tcol is not None and frag not in tcol.ids:
                    problems.append(f"{page}: missing anchor '{url}'")
    return problems
