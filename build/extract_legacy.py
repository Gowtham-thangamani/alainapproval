"""One-off: pull reusable text out of the pre-redesign pages (from git history) into content fragments.

    python build/extract_legacy.py

Writes build/content/articles/trade-license-body.html, build/content/legal/privacy.html,
build/content/legal/terms.html and build/content/legal/terms-agreement.html.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REF = "main"


def legacy(path: str) -> str:
    return subprocess.run(["git", "show", f"{REF}:{path}"], cwd=REPO, capture_output=True, check=True).stdout.decode("utf-8", "ignore")


def balanced_block(html: str, open_tag: str) -> str:
    """Return the inner HTML of the first element whose start tag is open_tag, counting nested <div>s."""
    start = html.index(open_tag) + len(open_tag)
    depth, i = 1, start
    token = re.compile(r"<div\b|</div>")
    while depth:
        m = token.search(html, i)
        if not m:
            raise ValueError("unbalanced block")
        depth += 1 if m.group(0) == "<div" else -1
        i = m.end()
    return html[start:m.start()]


def strip_icons(html: str) -> str:
    html = re.sub(r"<i\b[^>]*>\s*</i>\s*", "", html)
    return re.sub(r"\n{3,}", "\n\n", html)


def tidy(html: str) -> str:
    lines = [ln.rstrip() for ln in html.strip().splitlines()]
    indent = min((len(ln) - len(ln.lstrip()) for ln in lines if ln.strip()), default=0)
    return "\n".join(ln[indent:] if ln.strip() else "" for ln in lines) + "\n"


def extract_article() -> str:
    html = legacy("blog/trade-license-renewal-guide-2026.html")
    body = re.search(r'<article class="blog-main-content">(.*?)<div class="post-tags">', html, re.S).group(1)
    body = re.sub(r'<img[^>]*class="featured-image"[^>]*>\s*', "", body)
    body = re.sub(r'<div class="cta-box">.*?</div>\s*', "", body, flags=re.S)
    body = body.replace('<div class="highlight-box">', '<div data-keep="callout">')
    body = re.sub(r'<div class="step-number">[^<]*</div>\s*', "", body)
    body = re.sub(r'\s+class="[^"]*"', "", body)          # drop legacy classes…
    body = body.replace('<div data-keep="callout">', '<div class="callout">')  # …except the callout
    body = body.replace('href="../services.html#trade-license"', 'href="../contact.html"')  # anchor never existed
    body = strip_icons(body)
    return tidy(body)


def extract_legal(page: str) -> tuple[str, str]:
    html = legacy(page)
    main = balanced_block(html, '<div class="legal-main">')
    agreement = ""
    m = re.search(r'<section class="agreement-notice">(.*?)</section>', main, re.S)
    if m:
        agreement = tidy(strip_icons(m.group(1)))
        main = main[:m.start()] + main[m.end():]
    main = strip_icons(main)
    main = re.sub(r'\s+class="[^"]*"', "", main)
    return tidy(main), agreement


def main() -> None:
    (REPO / "build/content/articles").mkdir(parents=True, exist_ok=True)
    (REPO / "build/content/legal").mkdir(parents=True, exist_ok=True)
    (REPO / "build/content/articles/trade-license-body.html").write_text(extract_article(), encoding="utf-8")
    privacy, _ = extract_legal("privacy.html")
    terms, agreement = extract_legal("terms.html")
    (REPO / "build/content/legal/privacy.html").write_text(privacy, encoding="utf-8")
    (REPO / "build/content/legal/terms.html").write_text(terms, encoding="utf-8")
    (REPO / "build/content/legal/terms-agreement.html").write_text(agreement, encoding="utf-8")
    for name in ("articles/trade-license-body.html", "legal/privacy.html", "legal/terms.html", "legal/terms-agreement.html"):
        p = REPO / "build/content" / name
        print(f"{name}: {len(p.read_text(encoding='utf-8'))} chars, sections={p.read_text(encoding='utf-8').count('<section ')}")


if __name__ == "__main__":
    main()
