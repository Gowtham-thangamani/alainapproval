"""Parking Design — reference 11-parking-design."""
from ...components import eyebrow, headline, section, service_cards
from .common import deliverables, icon_list, process, service_faq, service_page

SLUG = "parking-design"
TITLE = "Parking Design Al Ain | Car Park Layout & Approvals"
DESCRIPTION = ("Professional parking design in Al Ain. Efficient car park layouts, parking provision compliance and authority "
               "approvals for developments.")

SCOPE = [
    {"icon": "search", "title": "Demand Assessment", "text": "Evaluate parking demand based on project type, scale and usage."},
    {"icon": "parking", "title": "Surface Parking Layouts", "text": "Design efficient and well-organised at-grade parking arrangements."},
    {"icon": "building", "title": "Basement & Multi-storey", "text": "Develop layouts for basement and multi-storey car parks where required."},
    {"icon": "route", "title": "Ramp & Access Design", "text": "Plan safe and efficient ramps, access and circulation."},
    {"icon": "accessibility", "title": "Accessibility Provisions", "text": "Include accessible parking bays and compliant layouts."},
    {"icon": "document-check", "title": "Authority Coordination", "text": "Liaise with relevant authorities to support a smooth approval process."},
]

DELIVERABLES = [
    {"icon": "planning", "title": "Site plan", "text": "Parking layout integrated with the overall site plan."},
    {"icon": "document", "title": "Assignment letter", "text": "Preparation and submission support for the required assignment letter."},
    {"icon": "calculator", "title": "Parking calculations", "text": "Calculation of required and proposed parking provision."},
    {"icon": "layers", "title": "Detailed drawings", "text": "Layout, circulation, ramp and accessible parking drawings as required."},
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project requirements and scope."},
    {"icon": "document", "title": "Design & documentation", "text": "Develop parking layouts and prepare required submissions."},
    {"icon": "send", "title": "Authority submission", "text": "Submit and follow up with relevant authorities."},
    {"icon": "check-circle", "title": "Approval coordination", "text": "Address queries and coordinate until approval."},
]

FAQ = [
    ("Which projects require a parking design?",
     "Any development that provides parking — residential, commercial, mixed-use, industrial or institutional — needs a "
     "compliant parking design covering surface, basement or multi-storey car parks, with bay and aisle geometry, "
     "circulation, ramps and accessibility to Abu Dhabi parking and transport standards."),
    ("What information is needed to start the parking design?",
     "A site plan and development layout, a consultant assignment letter with project details, and the development’s "
     "use and size so we can calculate the required parking provision."),
    ("Do you prepare both surface and basement parking layouts?",
     "Yes. We design surface, basement and multi-storey car parks, including ramp and access design, and balance "
     "capacity with safe, smooth circulation."),
    ("Are accessible parking bays included in the design?",
     "Yes. Accessible bays, routes and signage are incorporated in line with the applicable accessibility and parking "
     "standards."),
    ("Do you coordinate with the relevant authorities?",
     "Yes. We prepare the parking provision calculations and drawings for submission and coordinate with the relevant "
     "authorities through to final sign-off."),
]


def sections(p):
    out = [
        section(
            f'<div class="grid-2 grid-2--wide-right"><div id="overview">{eyebrow("Service overview")}'
            f'{headline("From planning<br>to approval.")}<p class="section-text">We develop parking designs that comply with relevant '
            'authority requirements, ensuring functional, efficient and well-integrated solutions for your project.</p></div>'
            f'<div id="scope">{icon_list(p, SCOPE, cols=3)}</div></div>', tone="white", id="overview-section"),
        deliverables(p, headline("What’s included?"), DELIVERABLES,
                     "We prepare the key documents and drawings required for parking design submissions.", tone="ivory"),
        process(p, headline("A clear path to approval."), STEPS, tone="white"),
    ]
    faq_block = service_faq(p, FAQ, headline("Common questions."), layout="stack", link=None, wrap=False)
    rel = (f'<div id="related">{eyebrow("Related services")}{headline("You may also be interested in.")}'
           f'<div style="margin-top:24px">{service_cards(p, ["municipality", "engineering-design", "environmental"], cols=1, variant="compact")}</div></div>')
    out.append(section(f'<div class="grid-2"><div id="faq">{faq_block}</div><div>{rel}</div></div>', tone="ivory", id="faq-related"))
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Parking Design", "Well-planned parking<br>for smoother approvals."),
        lead="Comprehensive parking design support to meet authority requirements in Al Ain and Abu Dhabi, from concept to approval.",
        hero_photo="parking-design", hero_alt="Aerial view of a landscaped, well-organised car park in the UAE",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION,
        cta=("Ready to discuss your parking design?", "Let’s move your project forward.",
             "Get expert guidance for authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation"),
    )]
