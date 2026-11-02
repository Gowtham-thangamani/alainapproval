"""Existing article re-skinned: UAE trade licence renewal guide (body text carried over from the previous site)."""
import re
from pathlib import Path

from .base import article_layout_a, register

BODY = Path(__file__).with_name("trade-license-body.html").read_text(encoding="utf-8")

META = register({
    "slug": "trade-license-renewal-guide-2026",
    "title": "Complete Guide to UAE Trade License Renewal in 2026 | Al Ain Approval",
    "description": "UAE trade licence renewal in 2026: a step-by-step guide with required documents, fees and practical tips from Al Ain Approval.",
    "headline_lines": ("Complete guide to UAE", "trade licence renewal in 2026."),
    "headline_plain": "Complete guide to UAE trade licence renewal in 2026",
    "lead": "Everything you need to know about renewing a trade licence in the UAE: timing, documents, the step-by-step process, fees and the issues that most often cause delays.",
    "excerpt": "Timing, documents, fees and the common issues that delay UAE trade licence renewals, explained step by step.",
    "category": "Guides", "category_slug": "guides",
    "date": "2026-01-10", "modified": "2026-11-02", "read_minutes": 6,
    "hero_photo": "planning-documents", "hero_alt": "Consultants reviewing documents and plans on a desk",
    "card_photo": "planning-documents", "card_alt": "Consultants reviewing documents and plans on a desk",
})

EYEBROWS = {
    "why-renewal": "Why it matters", "when-to-renew": "Timing", "requirements": "Documents", "process": "Step by step",
    "fees": "Fees", "common-issues": "Common issues", "tips": "Tips", "conclusion": "Summary",
}


def split_sections(body: str):
    parts = re.split(r'(<h2 id="([^"]+)">(.*?)</h2>)', body)
    intro = parts[0].strip()
    sections = []
    for i in range(1, len(parts), 4):
        sid, title, content = parts[i + 1], parts[i + 2], parts[i + 3]
        sections.append({"id": sid, "toc": title, "eyebrow": EYEBROWS.get(sid, title), "headline": title, "body": content.strip()})
    return intro, sections


def build():
    intro, sections = split_sections(BODY)
    return [article_layout_a(META, sections,
                             cta_text="Get expert guidance on your trade licence renewal and the approvals that depend on it in Al Ain and Abu Dhabi.",
                             intro_html=f'<div class="article-intro">{intro}</div>')]
