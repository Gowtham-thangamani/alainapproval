"""Villa Design — reference 13-villa-design."""
from ...components import eyebrow, headline, icon, illustration, section
from .common import contact_href, process, related, service_faq, service_page

SLUG = "villa-design"
TITLE = "Villa Design Al Ain | Architectural & Engineering Design"
DESCRIPTION = ("Professional villa design services in Al Ain. Architectural, structural and MEP design for private villas with "
               "full approval and permit support.")

SCOPE = [
    ("villa", "Architectural Concept", "Functional and aesthetic villa designs tailored to your lifestyle and site."),
    ("structural-evaluation", "Structural Engineering", "Safe and compliant structural design in line with authority standards."),
    ("building", "MEP Design", "Mechanical, electrical and plumbing designs coordinated for approval."),
    ("environmental", "Landscape Coordination", "Outdoor spaces and boundary design aligned with regulations."),
    ("urban-planning", "Permit Drawings", "Preparation of all required drawings and technical submissions."),
    ("noc", "Authority Follow-up", "Submission and coordination with relevant authorities until approval."),
]

NEEDS = [
    ("planning", "Plot / Site Plan", "Approved plot plan or survey plan."),
    ("document", "Title Deed", "Copy of the title deed for the property."),
    ("documents", "Client Brief", "Your requirements, preferences and key details for the villa design."),
    ("document-check", "Consultant Letter", "Authorisation letter from the consultant (as required by the authority)."),
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your vision, site and requirements."},
    {"icon": "document", "title": "Design & Documentation", "text": "Prepare coordinated architectural and engineering drawings."},
    {"icon": "send", "title": "Authority Submission", "text": "Submit and follow up with relevant authorities."},
    {"icon": "check-circle", "title": "Approval Coordination", "text": "Address feedback and coordinate until approval."},
]

FAQ = [
    ("What types of villa projects do you handle?",
     "Villa design covers the architectural concept, structural engineering and MEP services for a private residence, "
     "along with the drawings and documents required for permits. We work on new villas, extensions and major "
     "renovations, delivering all three disciplines in one fully coordinated design."),
    ("How long does the design and approval process take?",
     "It depends on the size of the villa, how quickly design decisions are made and the municipality’s review cycle. "
     "Coordinated drawings that meet the requirements first time keep the review short; we give you a realistic "
     "programme at the consultation."),
    ("Do you coordinate with the authority on our behalf?",
     "Yes. After developing your concept into coordinated design and construction drawings, we prepare and submit the "
     "documentation needed for municipality and authority approvals and follow up until the permit is obtained — a "
     "single point of contact for design and approval."),
]


def sections(p):
    scope_cards = "".join(
        f'<div class="card card-illustrated">{illustration(p, il)}<div class="card__row"><h3>{t}</h3>{icon(p, "arrow-right", 20)}</div><p>{d}</p></div>'
        for il, t, d in SCOPE)
    needs = "".join(f'<li>{icon(p, ic, 40)}<div><h3>{t}</h3><p>{d}</p></div></li>' for ic, t, d in NEEDS)
    out = [
        section(
            f'<div class="section-head"><div class="section-head__text">{eyebrow("Scope of work")}'
            f'{headline("End-to-end design support<br>for your villa <em>project</em>.")}</div>'
            '<p class="section-text section-head__aside">We prepare coordinated architectural and engineering designs that meet '
            'regulatory requirements and support a smooth approval process with relevant authorities in Al Ain and Abu Dhabi.</p></div>'
            f'<div class="cards cards--3" id="scope">{scope_cards}</div>', tone="white", id="scope-section"),
        section(
            f'<div class="section-head"><div class="section-head__text">{eyebrow("Requirements")}{headline("What you’ll need to get started.")}</div>'
            '<p class="section-text section-head__aside">We’ll guide you on the specific requirements based on your project and the relevant authority.</p></div>'
            f'<ul class="icon-list icon-list--4 icon-list--inline icon-list--loose" id="requirements">{needs}</ul>', tone="blush", id="requirements-section"),
        process(p, headline("A clear path from concept to approval."), STEPS, tone="white"),
        service_faq(p, FAQ, headline("Common questions about villa design."), layout="row", icon_style="chevron", tone="ivory"),
        related(p, ["municipality", "noc", "engineering-design"], headline_html=headline("You may also be interested in."), tone="white"),
    ]
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Villa Design", 'Designed for your life.<br><span class="accent inline">Prepared for approval.</span>'),
        lead="Complete architectural and engineering design support for villa projects in Al Ain and Abu Dhabi, with a clear path to authority approval.",
        hero_photo="villa-design", hero_alt="Modern two-storey limestone villa in Al Ain with timber screens and palms",
        buttons=[("Discuss Your Villa Project", contact_href(SLUG), "primary")],
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION,
        cta=("Ready to start your villa design?", "Let’s bring your vision to life.",
             "Get expert guidance for your villa design and authority approval in Al Ain and Abu Dhabi.", "Book a Consultation"),
    )]
