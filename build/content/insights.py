"""Insights listing (blog.html) — reference 04-insights."""
from .. import schema
from ..components import Page, cta_band, eyebrow, headline, hero, icon, illustration, section
from .articles import by_date, post_card

TITLE = "Insights | Al Ain Approval - Guidance on Authority Approvals in Al Ain & Abu Dhabi"
DESCRIPTION = ("Practical guidance on municipality, Civil Defense and environmental approvals, NOCs and permits in Al Ain and "
               "Abu Dhabi from Al Ain Approval.")

CATEGORIES = [("all", "All"), ("municipality", "Municipality"), ("civil-defense", "Civil Defense"),
              ("environmental", "Environmental"), ("guides", "Guides")]


def subscribe_box(p: Page) -> str:
    return (
        f'<div class="side-card" id="subscribe">{eyebrow("Stay updated")}{headline("Get the latest<br>insights.", tag="h2")}'
        '<p class="section-text" style="font-size:.92rem;margin:10px 0 18px">Practical guidance and updates on authority approvals in Al Ain and Abu Dhabi.</p>'
        '<form class="form" data-lead-form action="subscribe-handler.php" method="post" novalidate>'
        '<div class="form-grid"><div class="field"><label for="sub-email" class="visually-hidden">Your email address</label>'
        '<input id="sub-email" type="email" name="email" placeholder="Your email address" required autocomplete="email"></div></div>'
        '<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>'
        '<div class="alert" role="status" aria-live="polite" hidden></div>'
        f'<button class="btn btn-primary" type="submit"><span>Subscribe</span>{icon(p, "arrow-right", 18)}</button>'
        '<p class="form-note">We send occasional updates only.</p></form>'
        f'{illustration(p, "municipality")}</div>')


def build():
    articles = by_date()
    p = Page(
        path="blog.html", title=TITLE, description=DESCRIPTION, active="Insights", og_image="municipal-architecture",
        schema=[schema.breadcrumbs([("Home", "index.html"), ("Insights", "blog.html")]),
                schema.collection_page("Insights", "blog.html", DESCRIPTION),
                schema.item_list([{"title": a["headline_plain"], "href": a["path"]} for a in articles])],
        body_class="page-insights",
    )
    body = [hero(
        p, "Blog &amp; insights", headline("Insights that move", "projects forward.", tag="h1"),
        "Practical guidance on authority approvals, regulations and best practices in Al Ain and Abu Dhabi.",
        [], "municipal-architecture", "Civic limestone building in Al Ain with shaded arches and palms",
    )]
    chips = "".join(
        f'<button class="chip{" is-active" if slug == "all" else ""}" type="button" data-chip="{slug}" aria-pressed="{"true" if slug == "all" else "false"}">{label}</button>'
        for slug, label in CATEGORIES)
    search = (f'<div class="search-row"><label class="search-box">{icon(p, "search", 22)}'
              '<input type="search" data-search="#posts" placeholder="Search articles, topics or keywords…" aria-label="Search articles"></label>'
              f'<div class="chips" data-chips>{chips}</div></div>')
    featured = post_card(p, articles[0], featured=True) if articles else ""
    grid = "".join(post_card(p, a) for a in articles[1:])
    cats = "".join(
        f'<li><a href="#posts" data-category-link="{slug}"{" class=\"is-active\"" if slug == "all" else ""}>{label}{icon(p, "chevron-right", 18)}</a></li>'
        for slug, label in CATEGORIES if slug != "all")
    aside = (f'<div class="side-card"><h2>Categories</h2><ul class="side-list">{cats}</ul></div>{subscribe_box(p)}')
    body.append(section(
        search + f'<div class="insights-layout"><div id="posts">{featured}<div class="post-grid">{grid}</div>'
        '<p class="empty-state" data-empty hidden>No articles match your search yet. Try another keyword or browse all categories.</p></div>'
        f'<aside>{aside}</aside></div>', tone="ivory", id="insights"))
    body.append(cta_band(p, "Have a question?", "Let’s discuss your project.",
                         "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation",
                         "contact.html", layout="inline"))
    return [(p, "".join(body))]
