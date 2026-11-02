"""Home page — reference 01-home."""
from .. import schema, site
from ..components import (Page, cta_band, eyebrow, headline, hero, process_steps, section, section_intro,
                          service_cards, trust_strip)

TITLE = "Al Ain Approval Services | Municipality, Civil Defense & NOC Experts"
DESCRIPTION = ("Al Ain Approval Services by DAS and Partners Engineering Consultancy — expert Al Ain Municipality, "
               "Civil Defense, Environmental, Traffic & Utilities approvals. Expert NOC and permit support in Al Ain and Abu Dhabi.")


def _card(slug, title=None, blurb=None):
    s = dict(site.service(slug))
    if title:
        s["title"] = title
    if blurb:
        s["blurb"] = blurb
    return s


EXPERTISE = [
    _card("municipality", blurb="Support for building, land and development-related approvals."),
    _card("civil-defense", blurb="Assistance with civil defense requirements and submissions."),
    _card("noc", blurb="Facilitation of NOCs from relevant authorities and stakeholders."),
    _card("utilities", "Utilities Approvals", "Coordination for water, electricity and utility-related approvals."),
    _card("engineering-design"),
    _card("environmental", blurb="Guidance for environmental clearances and related submissions."),
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project and requirements."},
    {"icon": "document", "title": "Document preparation", "text": "Compile and prepare the required documentation."},
    {"icon": "send", "title": "Authority submission", "text": "Submit and follow up with relevant authorities."},
    {"icon": "check-circle", "title": "Approval coordination", "text": "Coordinate responses and keep your project moving."},
]


def build():
    p = Page(
        path="index.html", title=TITLE, description=DESCRIPTION, active="Home", og_image="al-ain-architecture",
        schema=[schema.organization(), schema.professional_service(), schema.website()],
        body_class="page-home",
    )
    body = []
    body.append(hero(
        p, "Authority approval specialists",
        headline("Your project.<br>Our expertise.", "Approvals simplified.", tag="h1"),
        "Expert guidance for permits, NOCs and engineering approvals in Al Ain and Abu Dhabi.",
        [("Discuss Your Project", "contact.html", "primary"), ("Explore Services", "services.html", "outline")],
        "al-ain-architecture", "Modern limestone architecture and a landscaped pool in Al Ain, with Jebel Hafeet behind",
        fact_card=("document", "From application to approval", "Clarity at every step"),
    ))
    body.append(trust_strip(p))
    body.append(section(
        section_intro("Our expertise", headline("The right approvals.", "A smoother way forward."),
                      link=("View all services", "services.html"), p=p)
        + '<div data-reveal>' + service_cards(p, EXPERTISE, cols=3, variant="illustrated") + "</div>",
        tone="white", id="expertise"))
    body.append(section(
        process_steps(p, headline("A clear path to your next milestone."), STEPS, variant="row"),
        tone="ivory", id="process"))
    clients = "".join(f"<li>{c}</li>" for c in site.CLIENTS)
    body.append(section(
        f'<div class="clients">{eyebrow("Our client base").replace("eyebrow", "eyebrow eyebrow--center", 1)}'
        f'<p class="clients__lead">Trusted by leading organisations across the UAE through the DAS and Partners network.</p>'
        f"<ul>{clients}</ul></div>",
        tone="white", cls="section--tight", id="clients"))
    body.append(cta_band(
        p, "Ready to get started?", "Let’s move your project forward.",
        "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation", "contact.html"))
    return [(p, "".join(body))]
