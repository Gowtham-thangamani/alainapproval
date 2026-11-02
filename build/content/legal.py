"""Privacy policy and terms of service — references 19 and 20. Text comes from build/content/legal/*.html
(carried over from the previous site via build/extract_legacy.py)."""
import re
from pathlib import Path

from .. import schema
from ..components import Page, cta_band, headline, hero, icon, section

HERE = Path(__file__).parent / "legal"

ICONS = {
    # privacy
    "introduction": "document", "information-collected": "user", "how-we-use": "target", "information-sharing": "team",
    "data-security": "lock", "cookies": "info", "your-rights": "check-circle", "third-party": "external-link",
    "children": "shield", "changes": "calendar", "contact-privacy": "mail",
    # terms
    "acceptance": "document-check", "services": "layers", "client-obligations": "team", "fees": "calculator",
    "process": "route", "timeline": "clock", "confidentiality": "lock", "liability": "shield", "cancellation": "close",
    "intellectual-property": "folder", "disputes": "globe", "termination": "minus", "changes-terms": "calendar",
    "contact-terms": "mail",
}

PAGES = {
    "privacy": dict(
        path="privacy.html", fragment="privacy.html", numbered=False,
        title="Privacy Policy | Al Ain Approval",
        description="How Al Ain Approval collects, uses and protects your information when you use our website or engage our services.",
        h1='<span class="accent">Privacy Policy</span>',
        lead="We are committed to protecting your privacy and handling your information responsibly.",
        cta=("Have a question?", "We’re here to help.",
             "Get in touch with our team for any questions about our services or how we handle your information.", "Contact Us"),
    ),
    "terms": dict(
        path="terms.html", fragment="terms.html", numbered=True,
        title="Terms of Service | Al Ain Approval",
        description="The terms that govern the scope of Al Ain Approval’s services, client responsibilities, fees, timelines and liability.",
        h1="Terms of Service",
        lead="These terms outline the scope of our services, engagement approach and key considerations when working with Al Ain Approval.",
        cta=("Have a question?", "Get in touch with our team.",
             "We’re here to provide clarity on our services and how we work.", "Book a Consultation"),
    ),
}


def parse_sections(fragment: str):
    out = []
    for m in re.finditer(r'<section id="([^"]+)">(.*?)</section>', fragment, re.S):
        sid, inner = m.group(1), m.group(2)
        h2 = re.search(r"<h2>(.*?)</h2>", inner, re.S)
        title = re.sub(r"^\s*\d+\.\s*", "", h2.group(1).strip())
        body = inner[h2.end():].strip()
        out.append({"id": sid, "title": title, "body": body})
    return out


def render(key: str):
    cfg = PAGES[key]
    p = Page(path=cfg["path"], title=cfg["title"], description=cfg["description"], og_image="al-ain-architecture",
             schema=[schema.breadcrumbs([("Home", "index.html"), (cfg["title"].split(" | ")[0], cfg["path"])])],
             body_class="page-legal")
    sections = parse_sections((HERE / cfg["fragment"]).read_text(encoding="utf-8"))
    nav = "".join(f'<a href="#{s["id"]}">{s["title"]}</a>' for s in sections)
    blocks = []
    for i, s in enumerate(sections, 1):
        num = f'<span class="legal-num">{i:02d}</span>' if cfg["numbered"] else ""
        blocks.append(f'<section id="{s["id"]}" class="legal-section">{icon(p, ICONS.get(s["id"], "document"), 48)}'
                      f'<div><h2>{num}{s["title"]}</h2>{s["body"]}</div></section>')
    extra = ""
    if key == "terms":
        agreement = (HERE / "terms-agreement.html").read_text(encoding="utf-8")
        extra = f'<div class="agreement-notice">{agreement}</div>'
    body = [
        hero(p, "Our policies", headline(cfg["h1"], tag="h1"), cfg["lead"], [], "al-ain-architecture",
             "Limestone architecture and a reflecting pool in Al Ain with Jebel Hafeet behind"),
        section(f'<div class="legal-layout"><aside><nav class="sticky-nav" data-toc aria-label="On this page"><h2>On this page</h2>{nav}</nav></aside>'
                f'<div class="legal-main">{"".join(blocks)}{extra}</div></div>', tone="white", id="policy"),
        cta_band(p, *cfg["cta"], "contact.html"),
    ]
    return p, "".join(body)


def build():
    return [render("privacy"), render("terms")]
