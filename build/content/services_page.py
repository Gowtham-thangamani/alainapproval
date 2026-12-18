"""Services directory — reference 03-services."""
import re

from .. import schema, site
from ..components import (Page, button, cta_band, esc, faq, headline, hero, icon, illustration, process_steps, section,
                          section_intro, service_cards)
from .authority_detail import DETAIL
from .guides import GUIDES

TITLE = "Al Ain Approval Services: Municipality, Civil Defence & NOC"
DESCRIPTION = ("Al Ain Municipality, Civil Defence, AADC, ITC and NOC approvals handled end to end by an approval consultant. "
               "Request a quote for your project.")

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project and requirements."},
    {"icon": "document", "title": "Document preparation", "text": "Compile and prepare the required documentation."},
    {"icon": "send", "title": "Authority submission", "text": "Submit and follow up with relevant authorities."},
    {"icon": "check-circle", "title": "Approval coordination", "text": "Coordinate responses and keep your project moving."},
]

FAQ = [
    ("Which authorities do you handle approvals with?",
     "We handle all major authority approvals in Al Ain and across the Abu Dhabi emirate, including Al Ain City "
     "Municipality permits, Civil Defence (fire safety) certificates, AADC electricity and water connections, IDAS "
     "infrastructure design approval, NOC services, and engineering design services such as villa, building, parking, "
     "district cooling and pipeline design."),
    ("Do you also provide engineering design services?",
     "Yes. Alongside authority approvals we deliver IDAS submissions, storm water, road, district cooling, pipeline and "
     "parking design, building entrance approvals, villa and building design, and structural evaluations — prepared to "
     "the standards the authorities expect, so design and approval move together."),
    ("How long does the approval process take?",
     "Timelines depend on the approval type, the authority and how complete the submission is. Simple NOCs are usually "
     "quicker than building permits or Civil Defence certificates, which pass through technical review. We give you a "
     "realistic estimate at the initial consultation and keep you updated at each stage."),
    ("Can you support both residential and commercial projects?",
     "Yes. We work on villas and residential buildings as well as commercial, industrial, mixed-use and infrastructure "
     "projects across Al Ain and the wider Abu Dhabi emirate, for owners, developers, consultants and contractors."),
]


def short_name(title: str) -> str:
    """'NOC Services' -> 'NOC', 'Construction & Demolition Permits' -> 'Construction & Demolition'.

    Used in the 'Our … services include:' heading so acronyms keep their case and the
    generic suffix is not repeated ("NOC services services")."""
    return re.sub(r"\s+(Approvals|Permits|Services)$", "", title.strip())


def authority_card(p: Page, s: dict) -> str:
    d = DETAIL[s["slug"]]
    paras = "".join(f"<p>{t}</p>" for t in d["paragraphs"])
    items = "".join(f"<li>{t}</li>" for t in d["includes"])
    did = f'{s["slug"]}-detail'
    return (
        f'<article class="card card-expandable" id="{s["slug"]}" data-category="authority">'
        f'{illustration(p, s["illustration"])}'
        f'<div class="card__body"><h3>{s["title"]}</h3><p>{s["blurb"]}</p>'
        f'<button class="card-toggle" type="button" aria-expanded="false" aria-controls="{did}" data-toggle>'
        f'<span>View details</span>{icon(p, "plus", 18)}</button></div>'
        f'<div class="card-detail" id="{did}" hidden>{paras}'
        f'<h4>Our {short_name(s["title"])} services include:</h4><ul>{items}</ul>'
        f'{button("Apply now", f"contact.html?service={s["slug"]}", "primary", p=p)}</div>'
        f'</article>')


def build():
    p = Page(
        path="services.html", title=TITLE, description=DESCRIPTION, active="Services", og_image="municipal-architecture",
        schema=[
            schema.breadcrumbs([("Home", "index.html"), ("Services", "services.html")]),
            schema.collection_page("Our Services", "services.html", DESCRIPTION),
            schema.item_list(site.ALL_SERVICES),
            schema.faq_schema(FAQ),
        ],
        body_class="page-services",
    )
    body = [hero(
        p, "Our services", headline("Authority approval services", "in Al Ain.", tag="h1"),
        "End-to-end support for government approvals, engineering design and infrastructure across Al Ain and Abu Dhabi.",
        [], "municipal-architecture", "Contemporary civic building in Al Ain with shaded arches and palm-lined entry",
    )]

    tabs = (
        '<div class="tabs tabs--stretch" data-tabs="#directory">'
        '<button class="tab is-active" type="button" data-filter="all">All services (21)</button>'
        '<button class="tab" type="button" data-filter="authority">Authority approvals (11)</button>'
        '<button class="tab" type="button" data-filter="engineering">Engineering design &amp; infrastructure (10)</button>'
        '</div>')
    body.append(section(tabs, tone="white", cls="section--tabs", id="filters"))

    body.append('<div id="directory">')
    cards = "".join(authority_card(p, s) for s in site.AUTHORITY_SERVICES)
    body.append(section(
        section_intro("Authority approval services", headline("Government approvals made simpler."),
                      "Expert support for all major authority approvals in Al Ain and Abu Dhabi.",
                      link=("View all services", "#engineering"), p=p)
        + f'<div class="cards cards--3 cards--expandable">{cards}</div>',
        tone="ivory", id="authority", cls="directory-section"))
    body[-1] = body[-1].replace('<section class="section tone-ivory directory-section" id="authority">',
                                '<section class="section tone-ivory directory-section" id="authority" data-filter-section="authority">')
    body.append(section(
        section_intro("Engineering &amp; infrastructure services", headline("From concept to approval."),
                      "Engineering design and infrastructure solutions aligned with authority requirements.",
                      link=("View all services", "#authority"), p=p)
        + service_cards(p, site.ENGINEERING_SERVICES, cols=5, variant="illustrated"),
        tone="white", id="engineering", cls="directory-section"))
    body[-1] = body[-1].replace('<section class="section tone-white directory-section" id="engineering">',
                                '<section class="section tone-white directory-section" id="engineering" data-filter-section="engineering">')
    body.append("</div>")

    guide_cards = [dict(title=g["crumb"], blurb=g["card"], icon="documents", href=g["path"]) for g in GUIDES]
    body.append(section(
        section_intro("Al Ain approval guides", headline("Dedicated guides for each Al Ain authority."),
                      "Read how each approval works in Al Ain, what to prepare and how we can help.", p=p)
        + service_cards(p, guide_cards, cols=4, variant="icon"),
        tone="ivory", id="guides"))

    body.append(section(process_steps(p, headline("A clear path to your next milestone."), STEPS), tone="ivory", id="process"))
    body.append(section(
        faq(p, FAQ, headline("Your questions, answered."), layout="split", link=("View all FAQs", "contact.html#faq")),
        tone="white", id="faq"))
    body.append(cta_band(
        p, "Ready to get started?", "Let’s move your project forward.",
        "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Get a Consultation", "contact.html"))
    return [(p, "".join(body))]
