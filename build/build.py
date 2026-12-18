"""Generate the static site.

    python build/build.py            # writes pages into the repo root, then checks them
    python build/build.py --out DIR  # writes elsewhere (assets are still read from the repo)
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from build import site  # noqa: E402
from build.check import check_site  # noqa: E402
from build.components import Page, document  # noqa: E402

# Content modules, each exposing build() -> list[tuple[Page, str]]. Filled in by later tasks.
PAGE_MODULES: list[str] = [
    "build.content.home",
    "build.content.about",
    "build.content.services_page",
    "build.content.contact",
    "build.content.services.idas",
    "build.content.services.storm_water",
    "build.content.services.road_design",
    "build.content.services.district_cooling",
    "build.content.services.pipeline",
    "build.content.services.parking",
    "build.content.services.building_entrance",
    "build.content.services.villa",
    "build.content.services.building",
    "build.content.services.structural",
    "build.content.guides",
    "build.content.articles",
    "build.content.insights",
    "build.content.legal",
    "build.content.sitemap_page",
    "build.content.admin_login",
]

# Link targets that later tasks create. A problem mentioning one of these is reported as PENDING
# (exit 0) instead of failing the build. Must be empty before release (Task 11/13 drain it).
TRANSITIONAL: set[str] = set()


def split_problems(problems: list[str]) -> tuple[list[str], list[str]]:
    pending = [pr for pr in problems if any(t in pr for t in TRANSITIONAL)]
    real = [pr for pr in problems if pr not in pending]
    return real, pending


def render_all(out_root: Path) -> list[Page]:
    pages: list[Page] = []
    for modname in PAGE_MODULES:
        mod = importlib.import_module(modname)
        for page, body in mod.build():
            target = out_root / page.path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(document(page, body), encoding="utf-8")
            pages.append(page)
    return pages


def write_sitemap(out_root: Path, pages: list[Page], today: str | None = None) -> None:
    today = today or dt.date.today().isoformat()
    urls = []
    for p in pages:
        if p.noindex or p.path.startswith("admin/"):
            continue
        urls.append(f"  <url>\n    <loc>{p.url}</loc>\n    <lastmod>{today}</lastmod>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    (out_root / "sitemap.xml").write_text(xml, encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(REPO))
    args = ap.parse_args(argv)
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    pages = render_all(out)
    write_sitemap(out, pages)
    real, pending = split_problems(check_site(out, [p.path for p in pages], asset_root=REPO))
    print(f"rendered {len(pages)} pages to {out}")
    for prob in pending:
        print("PENDING", prob)
    for prob in real:
        print("PROBLEM", prob)
    print(f"{len(real)} problems, {len(pending)} pending")
    return 1 if real else 0


if __name__ == "__main__":
    raise SystemExit(main())
