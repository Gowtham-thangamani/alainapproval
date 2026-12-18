"""HTML components shared by every page.

Convention: hero(), trust_strip() and cta_band() return complete <section> elements;
the other blocks (service_cards, process_steps, faq, related_services, consult_form,
section_intro) return inner fragments that pages wrap with section().
All text arguments are authored content and are inserted as HTML; use esc() for
anything that originates from data.
"""
from __future__ import annotations

import html
import json
import re
from dataclasses import dataclass, field

from . import site

FONTS_HREF = ("https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700"
              "&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap")

ARROW = "arrow-right"


@dataclass
class Page:
    path: str
    title: str
    description: str
    active: str = ""
    root: str = ""
    canonical: str | None = None
    og_image: str = "al-ain-architecture"
    og_type: str = "website"
    schema: list = field(default_factory=list)
    body_class: str = ""
    noindex: bool = False
    extra_head: str = ""
    extra_body: str = ""

    @property
    def url(self) -> str:
        if self.path == "index.html":
            return f"{site.SITE_URL}/"
        return f"{site.SITE_URL}/{self.path}"


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48]


# ---------------------------------------------------------------- primitives

def icon(p: Page, name: str, size: int = 24, cls: str = "") -> str:
    classes = f"icon icon-{name}" + (f" {cls}" if cls else "")
    return (f'<svg class="{classes}" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
            f'<use href="{p.root}images/icons/sprite.svg#{name}"/></svg>')


_SOCIAL_PATHS = {
    "linkedin": '<use href="{root}images/icons/sprite.svg#linkedin"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor" stroke="none"/>',
    "facebook": '<path d="M15 3h-3a4 4 0 0 0-4 4v3H5v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "x": '<path d="M4 4l16 16M20 4L4 20"/>',
    "youtube": '<path d="M22.5 6.4a2.8 2.8 0 0 0-1.9-2C18.9 4 12 4 12 4s-6.9 0-8.6.5a2.8 2.8 0 0 0-1.9 2A29 29 0 0 0 1 11.8a29 29 0 0 0 .5 5.3 2.8 2.8 0 0 0 1.9 1.9c1.7.5 8.6.5 8.6.5s6.9 0 8.6-.5a2.8 2.8 0 0 0 1.9-1.9 29 29 0 0 0 .5-5.3 29 29 0 0 0-.5-5.4z"/><path d="M9.8 15 15.5 11.8 9.8 8.5z" fill="currentColor"/>',
}


def social_icon(p: Page, name: str, size: int = 20) -> str:
    inner = _SOCIAL_PATHS[name].format(root=p.root)
    return (f'<svg class="icon icon-{name}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{inner}</svg>')


def illustration(p: Page, name: str, alt: str = "", cls: str = "") -> str:
    classes = "illustration" + (f" {cls}" if cls else "")
    return (f'<img class="{classes}" src="{p.root}images/illustrations/{name}.svg" alt="{esc(alt)}" '
            f'width="320" height="160" loading="lazy">')


def photo(p: Page, name: str, alt: str, sizes: str = "(min-width:1024px) 55vw, 100vw", eager: bool = False,
          cls: str = "", w: int = 1600, h: int = 900) -> str:
    base = f"{p.root}images/photos/{name}"
    loading = ' fetchpriority="high"' if eager else ' loading="lazy"'
    classes = f' class="{cls}"' if cls else ""
    return (f'<img{classes} src="{base}-1600.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w" '
            f'sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}"{loading}>')


def eyebrow(text: str, light: bool = False) -> str:
    cls = "eyebrow eyebrow--light" if light else "eyebrow"
    return f'<p class="{cls}">{text}</p>'


def headline(line1: str, line2: str | None = None, tag: str = "h2", cls: str = "") -> str:
    classes = "headline" + (f" {cls}" if cls else "")
    inner = line1 + (f' <span class="accent">{line2}</span>' if line2 else "")
    return f"<{tag} class=\"{classes}\">{inner}</{tag}>"


def button(label: str, href: str, style: str = "primary", arrow: bool = True, attrs: str = "", p: Page | None = None) -> str:
    arrow_svg = ""
    if arrow:
        name = "arrow-up-right" if style == "link" else ARROW
        root = p.root if p else ""
        arrow_svg = (f'<svg class="icon icon-{name}" width="18" height="18" aria-hidden="true" focusable="false">'
                     f'<use href="{root}images/icons/sprite.svg#{name}"/></svg>')
    extra = f" {attrs}" if attrs else ""
    return f'<a class="btn btn-{style}" href="{esc(href)}"{extra}><span>{label}</span>{arrow_svg}</a>'


def section(inner: str, tone: str = "ivory", cls: str = "", id: str | None = None) -> str:
    classes = f"section tone-{tone}" + (f" {cls}" if cls else "")
    idattr = f' id="{id}"' if id else ""
    return f'<section class="{classes}"{idattr}><div class="container">{inner}</div></section>'


def section_intro(eyebrow_text: str, headline_html: str, text: str | None = None, link=None, p: Page | None = None) -> str:
    body = eyebrow(eyebrow_text) + headline_html + (f'<p class="section-text">{text}</p>' if text else "")
    link_html = ""
    if link:
        label, href = link
        link_html = f'<div class="section-head__link">{button(label, href, "link", p=p)}</div>'
    return f'<div class="section-head"><div class="section-head__text">{body}</div>{link_html}</div>'


# ---------------------------------------------------------------- blocks

def hero(p: Page, eyebrow_text: str, headline_html: str, lead: str, buttons, photo_name: str, photo_alt: str,
         fact_card=None, breadcrumb=None, meta=None, cls: str = "") -> str:
    crumb = ""
    if breadcrumb:
        crumb = '<nav class="breadcrumb" aria-label="Breadcrumb"><ol>' + "".join(
            f'<li><a href="{esc(h)}">{n}</a></li>' if h else f'<li aria-current="page">{n}</li>' for n, h in breadcrumb
        ) + "</ol></nav>"
    btns = "".join(button(l, h, s, p=p) for l, h, s in buttons)
    fact = ""
    if fact_card:
        ic, t1, t2 = fact_card
        fact = (f'<div class="fact-card">{icon(p, ic, 40)}<div><strong>{t1}</strong><span>{t2}</span></div></div>')
    meta_html = f'<div class="hero__meta">{meta}</div>' if meta else ""
    eb = eyebrow(eyebrow_text) if eyebrow_text else ""
    classes = "hero" + (f" {cls}" if cls else "")
    base = f"{p.root}images/photos/{photo_name}"
    p.extra_head += (f'<link rel="preload" as="image" href="{base}-1600.webp" imagesrcset="{base}-800.webp 800w, {base}-1600.webp 1600w" '
                     f'imagesizes="(min-width:1024px) 55vw, 100vw" fetchpriority="high">')
    return (f'<section class="{classes}" id="hero"><div class="container hero__grid">'
            f'<div class="hero__content">{crumb}{eb}{headline_html}<p class="lead">{lead}</p>'
            f'<div class="hero__actions">{btns}</div>{meta_html}</div>'
            f'<div class="hero__media">{photo(p, photo_name, photo_alt, eager=True)}{fact}</div>'
            f'</div></section>')


def trust_strip(p: Page) -> str:
    items = [("team", "One dedicated team"), ("documents", "Clear documentation"), ("route", "End-to-end coordination")]
    lis = "".join(f'<li>{icon(p, ic, 36)}<span>{t}</span></li>' for ic, t in items)
    return f'<section class="trust-strip" id="trust" aria-label="Why clients work with us"><div class="container"><ul>{lis}</ul></div></section>'


def service_cards(p: Page, items, cols: int = 3, variant: str = "illustrated", alt_fmt: str = "") -> str:
    cards = []
    for it in items:
        if isinstance(it, str):
            it = site.service(it)
        raw = it.get("href") or ""
        href = p.root + raw if raw and not raw.startswith(("http", "#")) else raw
        cat = f' data-category="{it["category"]}"' if it.get("category") else ""
        title, blurb = it["title"], it.get("blurb", "")
        if variant == "illustrated":
            cards.append(
                f'<a class="card card-illustrated" href="{esc(href)}"{cat}>{illustration(p, it["illustration"], alt_fmt.format(title=title) if alt_fmt else "")}'
                f'<div class="card__row"><h3>{title}</h3>{icon(p, ARROW, 20)}</div><p>{blurb}</p></a>')
        elif variant == "compact":
            cards.append(
                f'<a class="card card-compact" href="{esc(href)}"{cat}>{illustration(p, it["illustration"])}'
                f'<div class="card__body"><h3>{title}</h3><p>{blurb}</p></div>{icon(p, ARROW, 20, "card__arrow")}</a>')
        elif variant == "icon":
            link = it.get("href")
            tag_open = f'<a class="card card-icon" href="{esc(href)}"{cat}>' if link else f'<div class="card card-icon"{cat}>'
            tag_close = "</a>" if link else "</div>"
            arrow = icon(p, ARROW, 20, "card__arrow") if link else ""
            cards.append(f'{tag_open}{icon(p, it["icon"], 44)}<h3>{title}</h3><p>{blurb}</p>{arrow}{tag_close}')
        else:
            raise ValueError(variant)
    return f'<div class="cards cards--{cols} cards--{variant}">{"".join(cards)}</div>'


def process_steps(p: Page, headline_html: str, steps, variant: str = "row", eyebrow_text: str = "Our process",
                  intro: str | None = None) -> str:
    lis = []
    for i, st in enumerate(steps, 1):
        lis.append(f'<li class="step"><span class="step-num">{i:02d}</span>{icon(p, st["icon"], 36, "step__icon")}'
                   f'<h3>{st["title"]}</h3><p>{st["text"]}</p></li>')
    head = eyebrow(eyebrow_text) + headline_html + (f'<p class="section-text">{intro}</p>' if intro else "")
    return (f'<div class="steps-wrap steps-wrap--{variant}"><div class="steps-head">{head}</div>'
            f'<ol class="steps steps-{variant}">{"".join(lis)}</ol></div>')


def faq(p: Page, items, headline_html: str, eyebrow_text: str = "Frequently asked questions", layout: str = "split",
        link=None, icon_style: str = "plus", numbered: bool = False, intro_extra: str = "") -> str:
    rows = []
    for i, (q, a) in enumerate(items, 1):
        qid = "faq-" + slugify(q)
        num = f'<span class="faq-num">{i}.</span>' if numbered else ""
        ic = "chevron-down" if icon_style == "chevron" else "plus"
        rows.append(
            f'<div class="faq-item"><h3 class="faq-q"><button type="button" aria-expanded="false" aria-controls="{qid}">'
            f'{num}<span>{q}</span>{icon(p, ic, 20)}</button></h3>'
            f'<div class="faq-a" id="{qid}" hidden><p>{a}</p></div></div>')
    link_html = ""
    if link:
        label, href = link
        link_html = f'<div class="faq-link">{button(label, href, "link", p=p)}</div>'
    head = (eyebrow(eyebrow_text) if eyebrow_text else "") + headline_html + intro_extra
    return (f'<div class="faq-layout faq-layout--{layout} faq-icons-{icon_style}">'
            f'<div class="faq-intro"><div class="faq-intro__text">{head}</div>{link_html}</div>'
            f'<div class="faq" data-accordion>{"".join(rows)}</div></div>')


def related_services(p: Page, slugs, headline_html: str = '<h2 class="headline">Related services.</h2>',
                     eyebrow_text: str = "Related services", variant: str = "illustrated", link: bool = True,
                     cols: int | None = None) -> str:
    lnk = ("View all services", f"{p.root}services.html") if link else None
    cols = cols or len(slugs)
    return section_intro(eyebrow_text, headline_html, link=lnk, p=p) + service_cards(p, slugs, cols=cols, variant=variant)


def cta_band(p: Page, eyebrow_text: str, headline_text: str, text: str, label: str, href: str,
             layout: str = "stack", button_style: str = "white") -> str:
    return (f'<section class="cta-band cta-band--{layout}" id="cta"><div class="container cta-band__inner">'
            f'<div class="cta-band__text">{eyebrow(eyebrow_text, light=True)}<h2>{headline_text}</h2><p>{text}</p></div>'
            f'<div class="cta-band__action">{button(label, href, button_style, p=p)}</div></div></section>')


_FIELD_LABELS = {
    "name": ("Full Name", "text", True), "company": ("Company Name", "text", False),
    "email": ("Email Address", "email", True), "phone": ("Phone Number", "tel", True),
}


def consult_form(p: Page, headline_html: str, intro: str, service: str, variant: str = "card",
                 fields=("name", "company", "email", "phone", "message"), button_label: str = "Send Request",
                 eyebrow_text: str = "Get started", id: str = "consult", photo_name: str | None = None) -> str:
    fid = slugify(service)
    inputs = []
    for f in fields:
        if f == "message":
            inputs.append(f'<div class="field field--full"><label for="{fid}-message">Project Details <abbr title="required">*</abbr></label>'
                          f'<textarea id="{fid}-message" name="message" rows="4" required></textarea></div>')
        elif f == "project_type":
            opts = "".join(f"<option>{o}</option>" for o in ("Commercial", "Residential", "Mixed-use", "Industrial", "Other"))
            inputs.append(f'<div class="field field--full"><label for="{fid}-ptype">Project Type <abbr title="required">*</abbr></label>'
                          f'<select id="{fid}-ptype" name="project_type" required><option value="">Select a project type</option>{opts}</select></div>')
        else:
            label, typ, req = _FIELD_LABELS[f]
            star = ' <abbr title="required">*</abbr>' if req else ""
            inputs.append(f'<div class="field"><label for="{fid}-{f}">{label}{star}</label>'
                          f'<input id="{fid}-{f}" type="{typ}" name="{f}" {"required" if req else ""} autocomplete="{ {"name":"name","company":"organization","email":"email","phone":"tel"}[f] }"></div>')
    subject = f"Consultation request: {service}"
    media = f'<div class="consult__media">{photo(p, photo_name, "", sizes="(min-width:1024px) 45vw, 100vw")}</div>' if photo_name else ""
    light = variant in ("red",)
    return (f'<div class="consult consult--{variant}" id="{id}">{media}<div class="consult__body">'
            f'{eyebrow(eyebrow_text, light=light)}{headline_html}<p class="consult__intro">{intro}</p>'
            f'<form class="form lead-form" data-lead-form action="{p.root}contact-handler.php" method="post" '
            f'enctype="multipart/form-data" novalidate>'
            f'<input type="hidden" name="service" value="{esc(service)}"><input type="hidden" name="subject" value="{esc(subject)}">'
            f'<div class="form-grid">{"".join(inputs)}</div>'
            f'<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>'
            f'<div class="alert" role="status" aria-live="polite" hidden></div>'
            f'<button class="btn btn-primary" type="submit"><span>{button_label}</span>{icon(p, ARROW, 18)}</button>'
            f'<p class="form-note">By submitting, you agree to our <a href="{p.root}privacy.html">Privacy Policy</a>.</p>'
            f'</form></div></div>')


# ---------------------------------------------------------------- chrome

def brand(p: Page, light: bool = False, size: int = 56) -> str:
    cls = "brand brand--light" if light else "brand"
    return (f'<a class="{cls}" href="{p.root}index.html">'
            f'<img src="{p.root}images/brand/mark.png" alt="Al Ain Approval logo" width="{size}" height="{size}">'
            f'<span class="brand__text"><span class="brand__name">AL AIN</span> <span class="brand__sub">APPROVAL</span>'
            f'<span class="visually-hidden"> – home</span></span></a>')


def header(p: Page) -> str:
    items = []
    for label, href in site.NAV:
        cur = ' aria-current="page"' if label == p.active else ""
        items.append(f'<li><a href="{p.root}{href}"{cur}>{label}</a></li>')
    return (
        f'<div class="topbar"><div class="container">{esc(site.TOPBAR)}</div></div>'
        f'<header class="site-header" data-header><div class="container site-header__inner">'
        f'{brand(p)}'
        f'<button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">'
        f'{icon(p, "menu", 26, "nav-toggle__open")}{icon(p, "close", 26, "nav-toggle__close")}</button>'
        f'<nav class="primary-nav" id="primary-nav" aria-label="Primary"><ul class="nav-list">{"".join(items)}</ul>'
        f'<div class="nav-tools"><span class="nav-divider" aria-hidden="true"></span>'
        f'<div class="lang-switch" aria-label="Language"><span class="is-active" lang="en">EN</span><span class="sep" aria-hidden="true">/</span>'
        f'<span lang="ar" aria-disabled="true" title="Arabic version coming soon">عربي</span></div>'
        f'{button("Get a Consultation", p.root + "contact.html", "primary", p=p)}</div></nav>'
        f'</div></header>')


def footer(p: Page) -> str:
    c = site.CONTACT
    quick = "".join(f'<li><a href="{p.root}{h}">{l}</a></li>' for l, h in site.NAV)
    svc = "".join(f'<li><a href="{p.root}{s["href"]}">{s["title"]}</a></li>'
                  for s in [site.service(x) for x in ("municipality", "civil-defense", "noc", "utilities", "environmental", "villa-design")])
    offices = "".join(
        f'<li><strong>{o["city"]}</strong><span>{", ".join(o["lines"][:2])}</span>'
        f'<a href="tel:{o["tel"]}">{o["phone"]}</a></li>' for o in site.OFFICES)
    offices += (f'<li><strong>USA</strong><span>{site.USA_OFFICE["name"]}, {site.USA_OFFICE["lines"][1]}</span>'
                f'<a href="{site.USA_OFFICE["url"]}" target="_blank" rel="noopener">Visit website</a></li>')
    socials = "".join(f'<li><a href="{s["url"]}" target="_blank" rel="noopener noreferrer" aria-label="{s["name"]}">'
                      f'{social_icon(p, s["icon"])}</a></li>' for s in site.SOCIALS)
    network = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in site.NETWORK)
    return (
        f'<footer class="site-footer"><div class="container">'
        f'<div class="footer-grid">'
        f'<div class="footer-brand">{brand(p, light=True, size=52)}<p>{esc(site.TAGLINE)}</p>'
        f'<ul class="social-list" aria-label="Follow us">{socials}</ul></div>'
        f'<div class="footer-col"><h2>Quick links</h2><ul>{quick}</ul></div>'
        f'<div class="footer-col"><h2>Our services</h2><ul>{svc}</ul></div>'
        f'<div class="footer-col footer-col--offices"><h2>Our offices</h2><ul class="office-list">{offices}</ul></div>'
        f'<div class="footer-col footer-col--contact"><h2>Contact</h2><ul class="contact-list">'
        f'<li>{icon(p, "mail", 18)}<a href="mailto:{c["email"]}">{c["email"]}</a></li>'
        f'<li>{icon(p, "phone", 18)}<a href="tel:{c["phone_tel"]}">{c["phone"]}</a></li>'
        f'<li>{icon(p, "mobile", 18)}<a href="https://wa.me/{c["whatsapp_digits"]}" target="_blank" rel="noopener">{c["mobile"]}</a></li>'
        f'<li>{icon(p, "clock", 18)}<span>{c["hours"]}</span></li>'
        f'<li>{icon(p, "location", 18)}<span>Al Ain &amp; Abu Dhabi, United Arab Emirates</span></li></ul></div>'
        f'</div>'
        f'<p class="footer-network"><span>Our network:</span> {network}</p>'
        f'<div class="footer-bottom"><p>© {site.COPYRIGHT_YEAR} {site.BRAND}. All rights reserved. '
        f'Powered by <a href="{site.PARENT["url"]}" target="_blank" rel="noopener">{site.PARENT["name"]}</a>.</p>'
        f'<ul><li><a href="{p.root}privacy.html">Privacy Policy</a></li><li><a href="{p.root}terms.html">Terms of Service</a></li>'
        f'<li><a href="{p.root}sitemap.html">Sitemap</a></li></ul></div>'
        f'</div></footer>')


def whatsapp_float(p: Page) -> str:
    return (f'<a class="whatsapp-float" href="https://wa.me/{site.CONTACT["whatsapp_digits"]}" target="_blank" '
            f'rel="noopener" aria-label="Chat with us on WhatsApp">{icon(p, "whatsapp", 28)}</a>')


def head(p: Page) -> str:
    canonical = p.canonical or p.url
    robots = "noindex,nofollow" if p.noindex else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
    og_image = f"{site.SITE_URL}/images/og/{p.og_image}.jpg"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in p.schema)
    r = p.root
    return (
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{esc(p.title)}</title><meta name="description" content="{esc(p.description)}">'
        f'<link rel="canonical" href="{canonical}"><meta name="robots" content="{robots}">'
        f'<meta name="theme-color" content="#B51E29">'
        f'<meta property="og:type" content="{p.og_type}"><meta property="og:url" content="{canonical}">'
        f'<meta property="og:title" content="{esc(p.title)}"><meta property="og:description" content="{esc(p.description)}">'
        f'<meta property="og:image" content="{og_image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
        f'<meta property="og:site_name" content="{site.BRAND_LONG}"><meta property="og:locale" content="en_AE">'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@alainapproval">'
        f'<meta name="twitter:title" content="{esc(p.title)}"><meta name="twitter:description" content="{esc(p.description)}">'
        f'<meta name="twitter:image" content="{og_image}">'
        f'<link rel="icon" type="image/png" sizes="32x32" href="{r}images/favicon/favicon-32.png">'
        f'<link rel="icon" type="image/png" sizes="16x16" href="{r}images/favicon/favicon-16.png">'
        f'<link rel="apple-touch-icon" href="{r}images/favicon/apple-touch-icon.png">'
        f'<link rel="manifest" href="{r}site.webmanifest">'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        f'<link rel="stylesheet" href="{FONTS_HREF}">'
        f'<link rel="stylesheet" href="{r}css/style.css">'
        f'<script src="{r}js/main.js" defer></script>'
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={site.GA_ID}"></script>'
        f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{site.GA_ID}');</script>"
        f'{ld}{p.extra_head}')


def document(p: Page, body_html: str) -> str:
    body_cls = f' class="{p.body_class}"' if p.body_class else ""
    return ("<!doctype html>\n"
            f'<html lang="en"><head>{head(p)}</head><body{body_cls}>'
            '<a class="skip-link" href="#main">Skip to content</a>'
            f'{header(p)}<main id="main">{body_html}</main>{footer(p)}{whatsapp_float(p)}{p.extra_body}'
            "</body></html>\n")
