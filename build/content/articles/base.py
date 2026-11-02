"""Article registry and the two article layouts (references 16 and 17/18)."""
from __future__ import annotations

import datetime as dt

from ... import schema, site
from ...components import (Page, button, cta_band, esc, eyebrow, headline, hero, icon, illustration, photo, section)

ARTICLES: list[dict] = []

GUIDANCE_NOTE = ("This article is general guidance based on our experience with authority approvals in Al Ain and Abu Dhabi. "
                 "Requirements change and vary by project; confirm current requirements with the relevant authority or "
                 '<a href="../contact.html">contact our team</a> for advice on your specific case.')


def register(meta: dict) -> dict:
    meta.setdefault("path", f"blog/{meta['slug']}.html")
    meta.setdefault("card_photo", meta["hero_photo"])
    meta.setdefault("og", meta["hero_photo"])
    if not any(a["slug"] == meta["slug"] for a in ARTICLES):
        ARTICLES.append(meta)
    return meta


def by_date() -> list[dict]:
    return sorted(ARTICLES, key=lambda a: a["date"], reverse=True)


def date_label(iso: str) -> str:
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def article_page(meta: dict) -> Page:
    url = meta["path"]
    return Page(
        path=url, title=meta["title"], description=meta["description"], active="Insights", root="../",
        og_image=meta["og"], og_type="article",
        schema=[
            schema.breadcrumbs([("Home", "index.html"), ("Insights", "blog.html"), (meta["headline_plain"], url)]),
            schema.article_schema(meta["headline_plain"], meta["description"], url, f"images/og/{meta['og']}.jpg",
                                  meta["date"], meta.get("modified", meta["date"]), meta["category"]),
        ],
        body_class="page-article",
    )


def post_card(p: Page, meta: dict, featured: bool = False) -> str:
    href = p.root + meta["path"]
    img = photo(p, meta["card_photo"], meta["card_alt"], sizes="(min-width:1024px) 30vw, 100vw")
    cat = eyebrow(meta["category"])
    read = button("Read article", href, "link", p=p)
    if featured:
        return (f'<article class="post-featured" data-searchable="{esc(meta["headline_plain"] + " " + meta["excerpt"])}" '
                f'data-category="{meta["category_slug"]}">{img}<div class="post-featured__body">{cat}'
                f'<h2><a href="{href}">{meta["headline_plain"]}</a></h2><p>{meta["excerpt"]}</p>{read}</div></article>')
    return (f'<article class="post-card" data-searchable="{esc(meta["headline_plain"] + " " + meta["excerpt"])}" '
            f'data-category="{meta["category_slug"]}">{img}{cat}<h3><a href="{href}">{meta["headline_plain"]}</a></h3>'
            f'<p>{meta["excerpt"]}</p>{read}</article>')


def related_articles(p: Page, meta: dict, headline_html: str, link_label: str = "View all insights") -> str:
    others = [a for a in by_date() if a["slug"] != meta["slug"]][:3]
    cards = "".join(post_card(p, a) for a in others)
    return (f'<div class="section-head"><div class="section-head__text">{eyebrow("Related articles")}{headline_html}</div>'
            f'<div class="section-head__link">{button(link_label, p.root + "blog.html", "link", p=p)}</div></div>'
            f'<div class="post-grid">{cards}</div>')


def related_mini(p: Page, meta: dict) -> str:
    others = [a for a in by_date() if a["slug"] != meta["slug"]][:3]
    lis = "".join(
        f'<li>{photo(p, a["card_photo"], "", sizes="76px")}<a href="{p.root + a["path"]}">{a["headline_plain"]}</a>{icon(p, "arrow-right", 18)}</li>'
        for a in others)
    return (f'<div class="side-card"><h3>Related articles</h3><p class="text-muted" style="font-size:.9rem">Explore more insights on authority '
            f'approvals in Al Ain and Abu Dhabi.</p><ul class="related-mini">{lis}</ul></div>')


def cta_card(p: Page, meta: dict, headline_html: str, text: str, illustration_name: str = "municipality",
             eyebrow_text: str = "Have a project in mind?") -> str:
    return (f'<div class="cta-card">{eyebrow(eyebrow_text, light=True)}{headline_html}<p>{text}</p>'
            f'{button("Book a Consultation", p.root + "contact.html", "white", p=p)}{illustration(p, illustration_name)}</div>')


def guidance(p: Page) -> str:
    return f'<p class="author-note">{GUIDANCE_NOTE}</p>'


# ------------------------------------------------------------------ layout A (reference 16)

def article_layout_a(meta: dict, sections: list[dict], cta_text: str, intro_html: str = "") -> tuple[Page, str]:
    p = article_page(meta)
    crumbs = [("Insights", p.root + "blog.html"), (meta["category"], None)]
    body = [hero(p, "", headline(meta["headline_lines"][0], meta["headline_lines"][1], tag="h1"), meta["lead"], [],
                 meta["hero_photo"], meta["hero_alt"], breadcrumb=crumbs,
                 meta=f'<span class="eyebrow" style="margin:0">Article &nbsp;|&nbsp; Expert guidance</span>')]
    toc = "".join(f'<li><b>{i:02d}</b><a href="#{s["id"]}">{s["toc"]}</a></li>' for i, s in enumerate(sections, 1))
    main = [intro_html]
    for i, s in enumerate(sections, 1):
        cards = ""
        if s.get("cards"):
            cards = '<div class="cards cards--3" style="margin-top:28px">' + "".join(
                f'<div class="card card-illustrated">{illustration(p, il)}<h3>{t}</h3><p>{d}</p></div>' for il, t, d in s["cards"]) + "</div>"
        illus = f'<div class="article-section__art">{illustration(p, s["illustration"])}</div>' if s.get("illustration") else ""
        cls = "article-section--split" if illus else ""
        main.append(f'<section id="{s["id"]}" class="{cls}"><div><div class="article-num"><b>{i:02d}.</b> {s["eyebrow"]}</div>'
                    f'<h2>{s["headline"]}</h2>{s["body"]}{cards}</div>{illus}</section>')
    main.append(guidance(p))
    aside = (f'<div class="toc" id="toc"><div class="side-card"><h2>On this page</h2><ol>{toc}</ol></div>'
             f'{cta_card(p, meta, headline("Let’s discuss<br>your project.", tag="h2"), cta_text)}</div>')
    body.append(section(f'<div class="article-layout"><div class="article-body">{"".join(main)}</div><aside>{aside}</aside></div>',
                        tone="white", id="article"))
    body.append(section(related_articles(p, meta, headline("Related articles.")), tone="ivory", id="related"))
    return p, "".join(body)


# ------------------------------------------------------------------ layout B (references 17 and 18)

def article_layout_b(meta: dict, sections: list[dict], checklist_title: str, checklist: list[str], cta_text: str,
                     cta_eyebrow: str = "Get in touch", cta_band_text: tuple | None = None,
                     further_reading: bool = False, cta_illustration: str = "civil-defense") -> tuple[Page, str]:
    p = article_page(meta)
    meta_line = (f'<span>{icon(p, "calendar", 18)}{date_label(meta["date"])}</span>'
                 f'<span>{icon(p, "clock", 18)}{meta["read_minutes"]} min read</span>')
    body = [hero(p, "Insights", headline(meta["headline_lines"][0], meta["headline_lines"][1], tag="h1"), meta["lead"], [],
                 meta["hero_photo"], meta["hero_alt"], meta=meta_line)]
    toc = "".join(f'<a href="#{s["id"]}"><b>{i:02d}</b>{s["toc"]}</a>' for i, s in enumerate(sections, 1))
    main = [f'<nav class="toc-inline" id="toc" data-toc aria-label="Table of contents"><h2>Table of contents</h2>{toc}</nav>']
    for i, s in enumerate(sections, 1):
        main.append(f'<section id="{s["id"]}" class="article-section--split"><div><div class="article-num"><b>{i:02d}</b> | {s["eyebrow"]}</div>'
                    f'<h2>{s["headline"]}</h2>{s["body"]}</div>{illustration(p, s["illustration"])}</section>')
    main.append(guidance(p))
    checks = "".join(f"<li>{c}</li>" for c in checklist)
    aside = (f'{cta_card(p, meta, headline("Need guidance on<br>your project?", tag="h2"), cta_text, illustration_name=cta_illustration, eyebrow_text=cta_eyebrow)}'
             f'<div class="side-card" style="margin-top:20px"><h3>{checklist_title}</h3>'
             f'<ul class="checklist checklist--boxes">{checks}</ul></div><div style="margin-top:20px">{related_mini(p, meta)}</div>')
    body.append(section(f'<div class="article-layout"><div class="article-body">{"".join(main)}</div><aside>{aside}</aside></div>',
                        tone="white", id="article"))
    if further_reading:
        body.append(section(related_articles(p, meta, headline("Further reading."), link_label="View all articles"), tone="ivory", id="related"))
    if cta_band_text:
        eb, h2, text = cta_band_text
        body.append(cta_band(p, eb, h2, text, "Book a Consultation", p.root + "contact.html", layout="inline"))
    return p, "".join(body)
