"""Human-readable sitemap — reference 21-sitemap."""
from .. import schema, site
from ..components import Page, cta_band, headline, hero, icon, illustration, photo, section
from .articles import by_date
from .guides import GUIDES

TITLE = "Sitemap | Al Ain Approval"
DESCRIPTION = "Every page on alainapproval.com: services, engineering design, insights, policies and contact details."


def link_list(p: Page, items) -> str:
    lis = "".join(f'<li><a href="{p.root}{href}">{label}{icon(p, "arrow-right", 18)}</a></li>' for label, href in items)
    return f'<ul class="link-list">{lis}</ul>'


def build():
    p = Page(path="sitemap.html", title=TITLE, description=DESCRIPTION, og_image="al-ain-architecture",
             schema=[schema.breadcrumbs([("Home", "index.html"), ("Sitemap", "sitemap.html")])], body_class="page-sitemap")
    main_pages = [(label, href) for label, href in site.NAV]
    authority = [(s["title"], s["href"]) for s in site.AUTHORITY_SERVICES]
    guides = [(g["crumb"], g["path"]) for g in GUIDES]
    engineering = [(s["title"], s["href"]) for s in site.ENGINEERING_SERVICES]
    resources = [(a["headline_plain"], a["path"]) for a in by_date()] + [("Privacy Policy", "privacy.html"), ("Terms of Service", "terms.html")]

    groups = (
        f'<div class="sitemap-group">{icon(p, "building", 44)}{headline("Main pages")}{link_list(p, main_pages)}</div>'
        f'<div class="sitemap-group">{illustration(p, "municipality")}{headline("Authority approvals")}{link_list(p, authority + guides)}</div>'
        f'<div class="sitemap-group">{illustration(p, "utilities")}{headline("Engineering &amp;<br>infrastructure")}{link_list(p, engineering)}</div>')
    bottom = (f'<div class="sitemap-bottom"><div class="sitemap-group">{icon(p, "documents", 44)}{headline("Resources")}{link_list(p, resources)}</div>'
              f'<div class="bleed-right">{photo(p, "courtyard-architecture", "Limestone courtyard with a perforated shade canopy and palms", sizes="(min-width:1024px) 60vw, 100vw")}</div></div>')
    body = [
        hero(p, "Sitemap", headline("Find your way.", tag="h1"),
             "Explore our website and discover our services, guides and resources for authority approvals in Al Ain and Abu Dhabi.",
             [], "al-ain-architecture", "Limestone architecture and a reflecting pool in Al Ain with Jebel Hafeet behind"),
        section(f'<div class="sitemap-grid">{groups}</div>{bottom}', tone="white", id="sitemap"),
        cta_band(p, "Ready to get started?", "Let’s move your project forward.",
                 "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation", "contact.html"),
    ]
    return [(p, "".join(body))]
