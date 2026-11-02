"""Road Design & Traffic Diversions — reference 08-road-design."""
from ...components import eyebrow, headline, section, service_cards
from .common import (contact_href, overview, process, scope_grid, service_faq, service_page, side_photo, talk_panel)

SLUG = "road-design-and-traffic-diversions"
TITLE = "Road Design & Traffic Diversions Al Ain | Approved Plans"
DESCRIPTION = ("Professional road design and traffic diversion services in Al Ain. Temporary and permanent diversion planning, "
               "traffic studies and ITC-approved drawings.")

SCOPE = [
    {"icon": "route", "title": "Road Geometry", "text": "Design of road alignments, cross-sections and geometric elements."},
    {"icon": "target", "title": "Junction Layouts", "text": "Design and assessment of junctions and intersections."},
    {"icon": "chart", "title": "Traffic Studies", "text": "Traffic impact and circulation studies to support submissions."},
    {"icon": "hardhat", "title": "Temporary Diversions", "text": "Planning and design of temporary traffic diversions."},
    {"icon": "road", "title": "Road Markings", "text": "Design of signage and road markings as required for approvals."},
    {"icon": "document", "title": "Submission Drawings", "text": "Preparation of complete drawing sets and documentation."},
]

STEPS = [
    {"icon": "survey", "title": "Site Survey", "text": "Collect existing conditions and site information."},
    {"icon": "planning", "title": "Development Plan", "text": "Prepare road design, junction layouts and traffic studies."},
    {"icon": "chart", "title": "Traffic Information", "text": "Compile traffic data and supporting inputs."},
    {"icon": "search", "title": "Review Process", "text": "Coordinate drawings and reports for internal review."},
    {"icon": "send", "title": "Submission", "text": "Prepare and submit the final package to relevant authorities."},
]

FAQ = [
    ("What information is needed to start a road design submission?",
     "To submit, we typically need a site plan and existing road layout, a consultant assignment letter with project "
     "details, and a traffic management plan with drawings and method statements. We confirm the full list at the "
     "initial consultation."),
    ("Do you support temporary traffic diversions during construction?",
     "Yes. Temporary diversions are detours that keep traffic moving safely while construction is underway, whereas "
     "permanent diversions are the final road arrangement after works are complete. We prepare both, supported by "
     "traffic flow analysis and mobility studies, and produce approved drawings and technical reports."),
    ("Can you coordinate with relevant authorities on our behalf?",
     "Yes. Road design and traffic diversion works require ITC and IDAS approvals and any associated certificates. We "
     "prepare the submission, liaise with the authorities, respond to technical comments and follow up until the "
     "approvals and certificates are issued."),
]


def sections(p):
    out = [
        overview(p, "Service overview", headline("Safe, efficient roads.", "Designed for what’s next."),
                 ["We prepare road design and traffic diversion submissions to support your project through the authority "
                  "approval process. Our team coordinates design, studies and documentation to align with applicable "
                  "requirements in Al Ain and Abu Dhabi."], aside_illustration="road-design", tone="white"),
        scope_grid(p, "", SCOPE, cols=6, tone="ivory"),
    ]
    timeline = process(p, headline("From concept to submission."), STEPS, variant="timeline", wrap=False)
    right = (f'<div class="stack">{side_photo(p, "infrastructure-road", "Modern Al Ain road with street lighting and palm trees")}'
             f'{talk_panel(p, "Let’s talk", headline("Need support with a<br>road design submission?", tag="h2"), "Our team can guide you on the requirements, documentation and next steps for your project in Al Ain and Abu Dhabi.", "Book a Consultation", contact_href(SLUG))}</div>')
    out.append(section(f'<div class="grid-2 grid-2--wide-left"><div>{timeline}</div><div>{right}</div></div>', tone="white", id="process"))
    faq_block = service_faq(p, FAQ, headline("Common questions."), layout="stack", link=None, icon_style="chevron",
                            eyebrow_text="Frequent questions", wrap=False)
    rel = (f'<div id="related">{eyebrow("Related services")}{headline("You may also be interested in:")}'
           f'<div style="margin-top:24px">{service_cards(p, ["municipality", "utilities", "engineering-design"], cols=1, variant="compact")}</div></div>')
    out.append(section(f'<div class="grid-2 grid-2--wide-left"><div id="faq">{faq_block}</div><div>{rel}</div></div>', tone="ivory", id="faq-related"))
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Road Design &amp;<br>Traffic Diversions", None),
        lead="Expert support for road design submissions, traffic studies and temporary diversions, prepared to meet authority requirements in Al Ain and Abu Dhabi.",
        hero_photo="road-and-traffic", hero_alt="Aerial view of landscaped Al Ain roads and a roundabout",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION, cta=None,
    )]
