"""IDAS Approval — reference 06-idas-approval."""
from ...components import eyebrow, headline, section
from .common import (consult, process, related, requirements, scope_grid, service_faq, service_page, side_photo)

SLUG = "idas-approval"
TITLE = "IDAS Approval Al Ain | Infrastructure Design Approval System"
DESCRIPTION = ("Professional IDAS (Infrastructure Design Approval System) approval services in Al Ain and Abu Dhabi. "
               "We prepare, submit and follow up infrastructure design approvals to final sign-off.")

SCOPE = [
    {"icon": "document", "title": "Design Submissions", "text": "Preparation and submission of infrastructure design packages as per IDAS requirements."},
    {"icon": "search", "title": "Drawing Reviews", "text": "Technical review and coordination of civil, road and utilities drawings for compliance."},
    {"icon": "building", "title": "Authority Coordination", "text": "Liaison with relevant authorities through the IDAS process."},
    {"icon": "chat", "title": "Comment Responses", "text": "Prepare and manage responses to authority comments."},
    {"icon": "chart", "title": "Technical Reports", "text": "Support with technical reports, calculations and supporting studies."},
    {"icon": "team", "title": "Follow-up & Coordination", "text": "End-to-end follow-up until approval, keeping your project on track."},
]

DOCS = [
    {"icon": "layers", "title": "Design Layouts", "text": "Civil, road, utilities and infrastructure drawings in required formats."},
    {"icon": "document", "title": "Consultant Letter", "text": "Authorised consultant letter and project details as per IDAS requirements."},
    {"icon": "documents", "title": "Studies & Reports", "text": "Relevant technical studies and supporting reports (e.g. traffic, drainage, utilities)."},
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project and IDAS requirements."},
    {"icon": "document", "title": "Document preparation", "text": "Compile and review designs and supporting documents."},
    {"icon": "send", "title": "Submission & coordination", "text": "Submit through IDAS and coordinate with authorities on comments."},
    {"icon": "check-circle", "title": "Follow-up to approval", "text": "Manage responses and keep your project moving to approval."},
]

FAQ = [
    ("What is IDAS approval and who needs it in Al Ain?",
     "IDAS (Infrastructure Design Approval System) approval is the formal endorsement of infrastructure designs such as "
     "roads, drainage and utilities, confirming compliance with Abu Dhabi's approved technical standards and design "
     "codes. It is required before proceeding with infrastructure construction anywhere in the Emirate, including Al "
     "Ain. Developers, contractors and consultants delivering infrastructure works all need IDAS approval."),
    ("How long does IDAS approval take in Al Ain?",
     "The timeline depends on the project's scale, the completeness of the submission and the number of authority "
     "review cycles. Designs that fully match IDAS technical criteria on first submission clear faster, as fewer "
     "technical comments are raised. Our engineers prepare drawings and reports to match the criteria exactly, reducing "
     "review cycles and avoiding delays."),
    ("What documents are required for an IDAS submission?",
     "A typical IDAS submission requires approved design drawings and layout plans, a consultant assignment letter with "
     "project details, and supporting technical reports, studies and method statements. We prepare and review all "
     "documentation for full technical compliance and coordinate directly with the relevant authorities until final "
     "approval is obtained."),
]


def sections(p):
    out = []
    out.append(section(
        f'<div class="overview" id="overview"><div>{eyebrow("What we do")}{headline("IDAS submissions handled end to end.")}'
        '<p class="section-text">Al Ain Approval provides professional IDAS (Infrastructure Design Approval System) services across '
        'Al Ain and Abu Dhabi. We manage the full IDAS journey on your behalf — preparing compliant submissions, coordinating with the '
        'relevant authorities, and following up until your project is officially approved.</p></div>'
        '<div><p class="section-text">IDAS approval is the formal endorsement of infrastructure designs — roads, drainage, utilities and '
        'related works — confirming compliance with Abu Dhabi’s approved technical standards and design codes. Our engineers prepare your '
        'drawings and supporting documents to match IDAS criteria exactly, reducing review cycles and avoiding delays caused by repeated '
        'technical comments.</p></div></div>',
        tone="white", id="overview-wrap").replace('id="overview-wrap"', 'id="overview-section"'))
    out.append(scope_grid(p, headline("Comprehensive support for IDAS approvals."), SCOPE, eyebrow_text="Scope of service",
                          cols=3, link=("Discuss Your Project", "#consult"), tone="ivory"))
    left = requirements(p, headline("Get your documents ready."), DOCS, variant="cards", eyebrow_text="Document requirements",
                        intro="We help prepare and review all required documents for a smooth submission.", wrap=False, cols=3)
    right = consult(p, "IDAS Approval", headline("Request a consultation.", tag="h2"),
                    "Talk to our team about your IDAS submission.")
    out.append(section(f'<div class="grid-2 grid-2--wide-left"><div id="requirements">{left}</div><div>{right}</div></div>',
                       tone="white", id="requirements-section"))
    out.append(process(p, headline("A clear path to IDAS approval."), STEPS, tone="ivory"))
    faq_block = service_faq(p, FAQ, headline("Common questions about IDAS approval."), layout="stack", wrap=False)
    out.append(section(
        f'<div class="grid-2 grid-2--wide-left"><div>{faq_block}</div>'
        f'<div>{side_photo(p, "infrastructure-road", "A wide, newly built road in Al Ain with street lighting and palms")}</div></div>',
        tone="white", id="faq"))
    out.append(related(p, ["road-design-and-traffic-diversions", "utilities", "traffic"],
                       headline_html=headline("Explore other infrastructure services."), variant="compact", tone="ivory"))
    return out


def build():
    return [service_page(
        SLUG, title_lines=("IDAS Approval", "Infrastructure design submissions, simplified."),
        lead="Expert support for IDAS submissions, drawing reviews and technical coordination with relevant authorities in Al Ain and Abu Dhabi.",
        hero_photo="infrastructure-road", hero_alt="Planned road with street lighting, palms and villas in Al Ain",
        buttons=[("Request a Consultation", "#consult", "primary")], sections=sections, faq_items=FAQ,
        title=TITLE, description=DESCRIPTION,
        cta=("Ready to move forward?", "Get expert support for your IDAS submission.",
             "Talk to our team about your project requirements in Al Ain and Abu Dhabi.", "Request a Consultation"),
        cta_layout="inline", cta_href="#consult",
    )]
