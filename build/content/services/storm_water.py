"""Storm Water Network Design — reference 07-storm-water-network."""
from ...components import eyebrow, headline, section
from .common import band, icon_list, process, related, service_faq, service_page

SLUG = "storm-water-network-design"
TITLE = "Storm Water Network Design Al Ain | Drainage Engineering"
DESCRIPTION = ("Professional storm water network design in Al Ain. Efficient drainage network design, hydraulic studies and "
               "approvals to protect infrastructure from flooding.")

SCOPE = [
    {"icon": "survey", "title": "Catchment analysis", "text": "Assessing site conditions and runoff characteristics."},
    {"icon": "water", "title": "Hydraulic calculations", "text": "Flow analysis and system performance modelling."},
    {"icon": "pipe", "title": "Pipe sizing and design", "text": "Appropriate capacity and grading as per standards."},
    {"icon": "route", "title": "Route planning", "text": "Optimised network layout considering site constraints."},
    {"icon": "document", "title": "Drawings and authority coordination", "text": "Preparation of submission drawings and coordination with relevant authorities."},
]

INPUTS = [
    {"icon": "survey", "title": "Site survey and levels", "text": "Topographic survey with accurate levels."},
    {"icon": "layers", "title": "Catchment data", "text": "Area, existing drainage and runoff information."},
    {"icon": "planning", "title": "Layout plans", "text": "Architectural and master plan drawings."},
    {"icon": "document", "title": "Authority requirements", "text": "Relevant standards and submission guidelines."},
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project and site conditions."},
    {"icon": "document", "title": "Analysis and design", "text": "Carry out hydraulic studies and prepare design drawings."},
    {"icon": "send", "title": "Authority submission", "text": "Submit drawings and coordinate with relevant authorities."},
    {"icon": "check-circle", "title": "Approval support", "text": "Respond to queries and support the approval process."},
]

FAQ = [
    ("What is storm water network design and why is it needed in Al Ain?",
     "Storm water network design is the engineering of drainage systems that collect, convey and safely discharge "
     "rainfall runoff. It involves catchment analysis, hydraulic studies, pipe and channel sizing, and optimal route "
     "planning in line with Abu Dhabi building codes. Effective storm water management protects roads, buildings and "
     "infrastructure from flooding."),
    ("Do you carry out hydraulic studies as part of the design?",
     "Yes. Our engineers carry out detailed hydraulic studies and water flow analysis to size every component correctly "
     "and plan optimal network routes. This ensures the design performs reliably under peak rainfall while remaining "
     "cost-effective to construct and maintain."),
    ("Which authorities approve storm water drainage designs?",
     "Storm water network designs are submitted to authorities such as ITC and through IDAS, in compliance with approved "
     "technical standards and building codes. We prepare the drawings, hydraulic calculations and design reports and "
     "secure the required approvals. A site survey, levels and catchment data are typically needed to begin."),
]


def sections(p):
    return [
        section(
            f'<div class="overview" id="overview"><div>{eyebrow("Service overview")}'
            f'{headline("Resilient infrastructure<br>for safer communities.")}</div>'
            '<div><p class="section-text">We prepare storm water network designs and hydraulic studies that manage runoff, '
            'reduce flood risk and meet authority requirements. Our work covers analysis, design and coordination to ensure '
            'practical, buildable and compliant solutions.</p></div></div>', tone="white", id="overview-section"),
        band(p, "Scope of work", headline("From analysis<br>to approval."), icon_list(p, SCOPE, cols=5), id="scope", tone="ivory"),
        band(p, "Requirements", headline("Key inputs<br>for design."), icon_list(p, INPUTS, cols=4), id="requirements", tone="white"),
        process(p, headline("A clear path<br>to approval."), STEPS, variant="band", tone="blush"),
        service_faq(p, FAQ, '<h2 class="headline faq-title">Frequently asked questions</h2>', layout="stack",
                    link=("Have more questions? Get in touch", "contact.html"), icon_style="chevron", numbered=True,
                    eyebrow_text="", tone="white"),
        related(p, ["utilities", "engineering-design", "environmental"], headline_html='<h2 class="headline faq-title">Related services</h2>',
                eyebrow_text="", tone="ivory"),
    ]


def build():
    return [service_page(
        SLUG, title_lines=("Storm Water<br>Network Design", "Drainage engineering and hydraulic studies."),
        lead="Comprehensive storm water design solutions to manage surface water effectively and support authority approvals in Al Ain and Abu Dhabi.",
        hero_photo="storm-water-drainage", hero_alt="Landscaped Al Ain road with a linear storm water drainage channel along the kerb",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION, cta_layout="inline",
    )]
