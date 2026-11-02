"""Toolkit shared by the ten engineering service pages (references 06–15).

Helpers return full <section> elements by default; pass wrap=False to get the inner fragment
for composing two-column layouts. Pages decide section order.
"""
from ... import schema, site
from ...components import (Page, button, consult_form, cta_band, eyebrow, faq, headline, hero, icon, illustration,
                           photo, process_steps, related_services, section, section_intro, service_cards)

DEFAULT_CTA = ("Ready to get started?", "Let’s move your project forward.",
               "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation")


def contact_href(slug: str) -> str:
    return f"contact.html?service={slug}"


def service_page(slug, *, title_lines, lead, hero_photo, hero_alt, sections, faq_items, buttons=None, og=None,
                 title=None, description=None, fact_card=None, cta=DEFAULT_CTA, cta_layout="stack", cta_href=None,
                 hero_eyebrow="Our services", body_class=""):
    s = site.service(slug)
    title = title or f"{s['title']} Al Ain | Al Ain Approval"
    description = description or s["blurb"]
    sch = [
        schema.breadcrumbs([("Home", "index.html"), ("Services", "services.html"), (s["title"], s["href"])]),
        schema.service_schema(s["title"], description, s["href"]),
    ]
    if faq_items:
        sch.append(schema.faq_schema(faq_items))
    p = Page(path=s["href"], title=title, description=description, active="Services", og_image=og or hero_photo,
             schema=sch, body_class=body_class or f"page-service page-{slug}")
    if buttons is None:
        buttons = [("Discuss Your Project", contact_href(slug), "primary")]
    line1, line2 = title_lines
    body = [hero(p, hero_eyebrow, headline(line1, line2, tag="h1"), lead, buttons, hero_photo, hero_alt, fact_card=fact_card)]
    body.extend(sections(p))
    if cta:
        eb, h2, text, label = cta
        body.append(cta_band(p, eb, h2, text, label, cta_href or contact_href(slug), layout=cta_layout))
    return p, "".join(body)


# ------------------------------------------------------------------ blocks

def overview(p, eyebrow_text, headline_html, paragraphs, aside_html="", aside_illustration=None, id="overview",
             tone="white", wrap=True, cls=""):
    text = "".join(f'<p class="section-text">{t}</p>' for t in paragraphs)
    aside = aside_html or (f'{illustration(p, aside_illustration, cls="illustration-xl")}' if aside_illustration else "")
    inner = (f'<div class="overview {cls}"><div>{eyebrow(eyebrow_text)}{headline_html}{text}</div>'
             f'<div class="overview-aside">{aside}</div></div>')
    return section(inner, tone=tone, id=id) if wrap else inner


def scope_grid(p, headline_html, items, eyebrow_text="Scope of work", cols=None, cards=True, intro=None, link=None,
               id="scope", tone="ivory", wrap=True, intro_right=None):
    cols = cols or len(items)
    head = section_intro(eyebrow_text, headline_html, intro, link=link, p=p)
    if intro_right:
        head = (f'<div class="section-head"><div class="section-head__text">{eyebrow(eyebrow_text)}{headline_html}</div>'
                f'<p class="section-text section-head__aside">{intro_right}</p></div>')
    if cards:
        grid = service_cards(p, [dict(title=i["title"], blurb=i["text"], icon=i["icon"], href=i.get("href")) for i in items],
                             cols=cols, variant="icon")
    else:
        lis = "".join(f'<li>{icon(p, i["icon"], 44)}<h3>{i["title"]}</h3><p>{i["text"]}</p></li>' for i in items)
        grid = f'<ul class="icon-list icon-list--{cols}">{lis}</ul>'
    inner = head + grid
    return section(inner, tone=tone, id=id) if wrap else inner


def requirements(p, headline_html, items, variant="icons", eyebrow_text="Requirements", intro=None, id="requirements",
                 tone="white", wrap=True, cols=None):
    cols = cols or len(items)
    head = eyebrow(eyebrow_text) + headline_html + (f'<p class="section-text">{intro}</p>' if intro else "")
    if variant == "icons":
        lis = "".join(f'<li>{icon(p, i["icon"], 44)}<h3>{i["title"]}</h3><p>{i["text"]}</p></li>' for i in items)
        body = f'<ul class="icon-list icon-list--{cols} icon-list--loose">{lis}</ul>'
        inner = f'<div class="req-head">{head}</div>{body}'
    elif variant == "inline":
        lis = "".join(f'<li>{icon(p, i["icon"], 40)}<div><h3>{i["title"]}</h3><p>{i["text"]}</p></div></li>' for i in items)
        inner = f'{head}<ul class="icon-list icon-list--inline icon-list--loose">{lis}</ul>'
    elif variant == "checklist":
        lis = "".join(f'<li>{icon(p, "check-circle", 22)}<span>{i}</span></li>' for i in items)
        inner = f'{head}<ul class="checklist">{lis}</ul>'
    elif variant == "cards":
        inner = head + service_cards(p, [dict(title=i["title"], blurb=i["text"], icon=i["icon"]) for i in items],
                                     cols=cols, variant="icon")
    else:
        raise ValueError(variant)
    return section(inner, tone=tone, id=id) if wrap else inner


def deliverables(p, headline_html, items, intro, eyebrow_text="Deliverables", id="deliverables", tone="ivory"):
    cards = "".join(
        f'<div class="card card-icon">{icon(p, i["icon"], 44)}<h3><span class="card-num">{n}.</span>{i["title"]}</h3><p>{i["text"]}</p></div>'
        for n, i in enumerate(items, 1))
    inner = (f'<div class="grid-2 grid-2--wide-right grid-2--center"><div>{eyebrow(eyebrow_text)}{headline_html}'
             f'<p class="section-text">{intro}</p></div>'
             f'<div class="cards cards--{len(items)} deliverable-cards">{cards}</div></div>')
    return section(inner, tone=tone, id=id)


def design_concept(p, eyebrow_text, headline_html, text, illustration_name, callouts=None, caption=None):
    labels = ""
    if callouts:
        labels = '<div class="callout-labels">' + "".join(f"<span>{c}</span>" for c in callouts) + "</div>"
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<div class="subtle-panel"><div class="grid-2 grid-2--center grid-2--tight"><div>{eyebrow(eyebrow_text)}'
            f'{headline_html}<p class="section-text">{text}</p></div>'
            f'<figure class="concept-callouts" style="margin:0">{illustration(p, illustration_name)}{labels}{cap}</figure></div></div>')


def concept_card(p, illustration_name, caption="Design concept"):
    return (f'<figure class="concept-panel" style="margin:0">{illustration(p, illustration_name)}'
            f'<figcaption>{caption}</figcaption></figure>')


def process(p, headline_html, steps, variant="row", eyebrow_text="Our process", intro=None, id="process", tone="ivory",
            wrap=True, cls=""):
    inner = process_steps(p, headline_html, steps, variant=variant, eyebrow_text=eyebrow_text, intro=intro)
    if cls:
        inner = inner.replace(f'<ol class="steps steps-{variant}">', f'<ol class="steps steps-{variant} {cls}">', 1)
    return section(inner, tone=tone, id=id) if wrap else inner


def service_faq(p, items, headline_html, layout="split", link=("View all FAQs", "contact.html#faq"), icon_style="plus",
                numbered=False, id="faq", tone="white", wrap=True, eyebrow_text="Frequently asked questions"):
    inner = faq(p, items, headline_html, eyebrow_text=eyebrow_text, layout=layout, link=link, icon_style=icon_style,
                numbered=numbered)
    return section(inner, tone=tone, id=id) if wrap else inner


def related(p, slugs, headline_html='<h2 class="headline">You may also be interested in.</h2>', variant="illustrated",
            id="related", tone="white", wrap=True, eyebrow_text="Related services", cols=None):
    inner = related_services(p, slugs, headline_html=headline_html, eyebrow_text=eyebrow_text, variant=variant, cols=cols)
    return section(inner, tone=tone, id=id) if wrap else inner


def two_col(left, right, tone="ivory", id=None, cls="grid-2", align_start=True):
    classes = cls + ("" if align_start else " grid-2--center")
    return section(f'<div class="{classes}"><div>{left}</div><div>{right}</div></div>', tone=tone, id=id)


def consult(p, service_title, headline_html, intro, variant="blush", fields=("name", "company", "email", "phone", "message"),
            button_label="Submit Request", eyebrow_text="Get started", photo_name=None):
    return consult_form(p, headline_html, intro, service_title, variant=variant, fields=fields, button_label=button_label,
                        eyebrow_text=eyebrow_text, photo_name=photo_name)


def band(p, eyebrow_text, headline_html, right_html, intro=None, id=None, tone="ivory", wrap=True):
    """Narrow title column on the left, content on the right (references 07 scope/requirements)."""
    head = eyebrow(eyebrow_text) + headline_html + (f'<p class="section-text">{intro}</p>' if intro else "")
    inner = f'<div class="side-band"><div class="side-band__head">{head}</div><div>{right_html}</div></div>'
    return section(inner, tone=tone, id=id) if wrap else inner


def icon_list(p, items, cols=None, loose=False, inline=False):
    cols = cols or len(items)
    cls = f"icon-list icon-list--{cols}" + (" icon-list--loose" if loose else "") + (" icon-list--inline" if inline else "")
    if inline:
        lis = "".join(f'<li>{icon(p, i["icon"], 40)}<div><h3>{i["title"]}</h3><p>{i["text"]}</p></div></li>' for i in items)
    else:
        lis = "".join(f'<li>{icon(p, i["icon"], 44)}<h3>{i["title"]}</h3><p>{i["text"]}</p></li>' for i in items)
    return f'<ul class="{cls}">{lis}</ul>'


def side_photo(p, name, alt):
    return photo(p, name, alt, sizes="(min-width:1024px) 45vw, 100vw", cls="photo-card")


def talk_panel(p, eyebrow_text, headline_html, text, label, href):
    return (f'<div class="subtle-panel">{eyebrow(eyebrow_text)}{headline_html}<p class="section-text">{text}</p>'
            f'<p style="margin-top:24px">{button(label, href, "primary", p=p)}</p></div>')
