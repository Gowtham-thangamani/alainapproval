"""Shared layout for the dedicated Al Ain guide pages: hero, short answer, question-style sections, FAQ, links."""
from ... import schema, site
from ...components import Page, button, cta_band, faq, headline, hero, icon, section, service_cards
from ..articles.base import cta_card

GUIDES: list[dict] = []
LAST_UPDATED = "18 December 2026"
DISCLAIMER = ("This page is general guidance based on our experience with authority approvals in Al Ain and Abu Dhabi. "
              "Requirements, systems and fees are set by the authorities and change from time to time, so confirm current "
              'requirements with the relevant authority or <a href="contact.html">contact our team</a> about your project.')


def register(g: dict) -> dict:
    g.setdefault("path", f"{g['slug']}.html")
    if not any(x["slug"] == g["slug"] for x in GUIDES):
        GUIDES.append(g)
    return g


def _by_slug(slug: str) -> dict:
    return next(x for x in GUIDES if x["slug"] == slug)


def guide_page(g: dict):
    path = g["path"]
    p = Page(path=path, title=g["title"], description=g["description"], active="Services", og_image=g["photo"],
             schema=[
                 schema.breadcrumbs([("Home", "index.html"), ("Services", "services.html"), (g["crumb"], path)]),
                 schema.service_schema(g["service_name"], g["description"], path),
                 schema.faq_schema(g["faq"]),
             ],
             body_class="page-service page-guide")
    crumbs = [("Home", "index.html"), ("Services", "services.html"), (g["crumb"], None)]
    body = [hero(p, "Al Ain approvals", headline(g["h1"][0], g["h1"][1], tag="h1"), g["lead"],
                 [("Discuss Your Project", g["contact"], "primary")], g["photo"], g["alt"], breadcrumb=crumbs)]

    short = (f'<div class="callout"><h4>Short answer</h4><p>{g["short"]}</p></div>')
    secs = []
    for s in g["sections"]:
        secs.append(f'<section id="{s["id"]}"><h2>{s["h2"]}</h2>{s["html"]}</section>')
    toc = "".join(f'<li><b>{i:02d}</b><a href="#{s["id"]}">{s["toc"]}</a></li>' for i, s in enumerate(g["sections"], 1))
    toc += f'<li><b>{len(g["sections"]) + 1:02d}</b><a href="#faq">Common questions</a></li>'
    others = "".join(f'<li><a href="{x["path"]}">{x["crumb"]}</a>{icon(p, "arrow-right", 18)}</li>'
                     for x in GUIDES if x["slug"] != g["slug"])
    aside = (f'<div class="toc" id="toc"><div class="side-card"><h2>On this page</h2><ol>{toc}</ol></div>'
             f'{cta_card(p, None, headline("Let’s discuss<br>your project.", tag="h2"), g["cta_text"], illustration_name=g["cta_illustration"])}'
             f'<div class="side-card" style="margin-top:20px"><h3>Other Al Ain approval guides</h3>'
             f'<ul class="related-mini">{others}</ul></div></div>')
    meta_line = (f'<p class="author-note">By the Al Ain Approval team, DAS and Partners Engineering Consultancy. '
                 f'Last updated: {LAST_UPDATED}.</p>')
    body.append(section(
        f'<div class="article-layout"><div class="article-body">{short}{"".join(secs)}'
        f'<p class="author-note">{DISCLAIMER}</p>{meta_line}</div><aside>{aside}</aside></div>',
        tone="white", id="article"))
    body.append(section(
        faq(p, g["faq"], headline("Common questions:<br>" + g["faq_headline"], tag="h2")), tone="ivory", id="faq"))
    cards = [dict(title=_by_slug(r)["crumb"], blurb=_by_slug(r)["card"], icon="documents", href=_by_slug(r)["path"])
             for r in g["related"]]
    body.append(section(
        f'<div class="section-head"><div class="section-head__text"><p class="eyebrow">Related guides</p>'
        f'{headline("More Al Ain approval guides.")}</div>'
        f'<div class="section-head__link">{button("All services", "services.html", "link", p=p)}</div></div>'
        + service_cards(p, cards, cols=3, variant="icon"), tone="white", id="related"))
    body.append(cta_band(p, "Ready to get started?", "Let’s move your project forward.",
                         "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.",
                         "Book a Consultation", g["contact"]))
    return p, "".join(body)
