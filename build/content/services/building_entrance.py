"""Building Entrance Approval — reference 12-building-entrance."""
from ...components import eyebrow, headline, icon, section
from .common import (consult, contact_href, design_concept, icon_list, process, related, service_faq, service_page)

SLUG = "building-entrance-approval"
TITLE = "Building Entrance Approval Al Ain | Access Permit Services"
DESCRIPTION = ("Professional building entrance approval services in Al Ain. Entrance and access design, NOCs and authority "
               "approvals for safe, compliant building access.")

SCOPE = [
    {"icon": "entrance", "title": "Access design", "text": "Safe and functional building access solutions."},
    {"icon": "user", "title": "Pedestrian flow", "text": "Optimised movement and circulation."},
    {"icon": "parking", "title": "Vehicle access", "text": "Entry/exit layout and traffic considerations."},
    {"icon": "accessibility", "title": "Accessibility", "text": "Inclusive design in line with applicable standards."},
    {"icon": "planning", "title": "Drawing preparation", "text": "Preparation of entrance drawings and submissions."},
    {"icon": "document", "title": "NOC coordination", "text": "Liaison with relevant authorities for approvals."},
]

CHECKLIST = [
    ("planning", "Site plan", "Updated site plan showing building entrance, access and circulation."),
    ("layers", "Entrance drawings", "Architectural and relevant drawings of the building entrance."),
    ("document", "Project brief", "Outline of the project, access requirements and key design considerations."),
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project and entrance requirements."},
    {"icon": "document", "title": "Design preparation", "text": "Develop and compile the required drawings."},
    {"icon": "send", "title": "Authority submission", "text": "Submit and follow up with relevant authorities."},
    {"icon": "check-circle", "title": "Approval coordination", "text": "Respond to queries and keep your project moving."},
]

FAQ = [
    ("What drawings are required for a building entrance approval?",
     "A submission typically needs a site plan and road frontage details, a consultant assignment letter with project "
     "details, and entrance drawings, studies and method statements. We prepare these and follow up until approval and "
     "the necessary no-objection certificates are obtained."),
    ("Do I need to submit a separate application for the entrance?",
     "Yes. Because the entrance connects directly to the public road network, the authorities must confirm the access "
     "is safe and does not compromise traffic flow or sight lines. Building entrance approval is the authority "
     "endorsement of that access from the public road."),
    ("How is accessibility addressed in the approval process?",
     "The entrance design incorporates level or ramped access, clear widths, surfaces and signage in line with the "
     "applicable accessibility standards, and these provisions are shown on the submitted drawings."),
    ("Which authorities are involved in the entrance approval?",
     "The municipality and the transport authority, including any required ITC permits for the connection to the "
     "right of way. We coordinate with each of them and secure the related no-objection certificates."),
    ("Can existing building entrances be modified?",
     "Yes. Modifications to an existing entrance follow the same approval route. We assess the current arrangement, "
     "design the changes and manage the submission."),
    ("How long does the approval process take?",
     "It depends on the authority and the completeness of the submission. Preparing the geometry, sight lines and "
     "documents correctly first time keeps review cycles short; we give you a realistic estimate at the consultation."),
]


def sections(p):
    check = "".join(
        f'<li class="check-item">{icon(p, ic, 40)}<div><h3>{t}</h3><p>{d}</p></div></li>' for ic, t, d in CHECKLIST)
    out = [
        section(
            f'<div class="section-head"><div class="section-head__text">{eyebrow("Service scope")}'
            f'{headline("From concept to approval.", "We cover what matters.")}</div>'
            '<p class="section-text section-head__aside">End-to-end support for building entrance approvals, including design '
            'coordination, accessibility, traffic flow and NOC facilitation with relevant authorities.</p></div>'
            f'<div id="scope">{icon_list(p, SCOPE, cols=6)}</div>', tone="white", id="scope-section"),
        section(
            '<div class="grid-2 grid-2--wide-left">'
            + design_concept(p, "Design concept", headline("Functional.<br>Welcoming.<br>Compliant."),
                             "We develop entrance designs that balance aesthetics, accessibility and regulatory requirements — "
                             "creating safe, efficient and well-integrated building access points.", "building-entrance",
                             callouts=["Covered entrance", "Clear signage", "Accessible access", "Integrated landscaping"])
            + f'<div class="subtle-panel" id="requirements">{eyebrow("Submission checklist")}{headline("Get prepared for a<br>smoother process.")}'
            f'<ul class="icon-list icon-list--inline icon-list--loose" style="margin-top:24px">{check}</ul></div></div>',
            tone="ivory", id="concept"),
        process(p, headline("A clear path to your approval."), STEPS, tone="white"),
    ]
    faq_block = service_faq(p, FAQ, headline("Common questions."), layout="stack", link=None, eyebrow_text="Frequent questions", wrap=False)
    out.append(section(
        f'<div class="grid-2"><div id="faq">{faq_block}</div>'
        + consult(p, "Building Entrance Approval", headline("Discuss your<br>building entrance project.", tag="h2"),
                  "Share your project details and our team will get in touch to guide you through the approval process.",
                  variant="photo", fields=("name", "email", "phone", "project_type", "message"), button_label="Send Request",
                  eyebrow_text="Get a consultation", photo_name="building-entrance")
        + "</div>", tone="ivory", id="faq-consult"))
    out.append(related(p, ["municipality", "civil-defense", "noc", "utilities"],
                       headline_html=headline("Other services you may need."), tone="white"))
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Building Entrance", "Approval"),
        lead="Expert guidance for building entrance approvals in Al Ain and Abu Dhabi. We support the design and approval of "
             "building entrances, ensuring safe access, seamless pedestrian and vehicle flow, and compliance with authority requirements.",
        hero_photo="building-entrance", hero_alt="Contemporary commercial building entrance with a broad canopy and glass doors",
        buttons=[("Discuss Your Project", contact_href(SLUG), "primary"), ("Get a Consultation", "contact.html", "outline")],
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION, cta=None,
    )]
