"""Building Design — reference 14-building-design."""
from ...components import eyebrow, headline, section, trust_strip
from .common import consult, icon_list, overview, process, related, scope_grid, service_faq, service_page

SLUG = "building-design"
TITLE = "Building Design Al Ain | Architectural & Structural Design"
DESCRIPTION = ("Professional building design services in Al Ain. Architectural, structural and MEP design for residential and "
               "commercial buildings with full approval support.")

SCOPE = [
    {"icon": "building", "title": "Architectural Design", "text": "Concept and detailed architectural drawings aligned with authority requirements."},
    {"icon": "structure", "title": "Structural Design", "text": "Structural design and drawings coordinated with the overall development."},
    {"icon": "cooling", "title": "MEP Design", "text": "Mechanical, electrical and plumbing design and coordinated drawings."},
    {"icon": "document-check", "title": "Permit Support", "text": "Preparation of drawings and documents for authority submission and coordination."},
]

NEEDS = [
    {"icon": "location", "title": "Site information", "text": "Location plan, plot details and relevant site data."},
    {"icon": "document", "title": "Development brief", "text": "Project requirements, scope and key design objectives."},
    {"icon": "documents", "title": "Consultant letter", "text": "Authorisation letter from the project consultant (as required)."},
]

STEPS = [
    {"icon": "lightbulb", "title": "Design concept", "text": "Develop the initial concept based on your requirements."},
    {"icon": "layers", "title": "Coordination", "text": "Coordinate architectural, structural and MEP drawings."},
    {"icon": "document", "title": "Documentation", "text": "Prepare the full set of drawings and supporting documents."},
    {"icon": "send", "title": "Submission", "text": "Submit to relevant authorities and coordinate for feedback."},
]

FAQ = [
    ("What types of buildings can you support?",
     "From residential blocks to commercial and mixed-use developments. Building design integrates architecture, "
     "structural engineering and MEP services into a coordinated, buildable design covering concept and detailed "
     "design, code compliance, and the drawings and documents required for building permits."),
    ("Do you handle both design and submission?",
     "Yes. We prepare and submit the documentation for municipality and authority approvals and follow up until the "
     "permit is obtained, so design and approval are managed by one team."),
    ("What documents are required to start?",
     "Approval typically requires plot details, a site plan and title deed, a consultant assignment letter and project "
     "brief, and the architectural, structural and MEP drawings as the design develops."),
    ("Will the drawings be coordinated with MEP and structural?",
     "Yes. Our multidisciplinary team coordinates all disciplines together to produce efficient, compliant designs and "
     "resolve clashes before construction, which reduces site issues and rework and keeps the project on programme."),
]


def sections(p):
    out = [
        trust_strip(p),
        overview(p, "Service overview", headline("Design concept to<br>permit-ready drawings."),
                 ["We support building design development with coordinated architectural, structural and MEP drawings, "
                  "aligned with relevant authority requirements, to facilitate the approval process in Al Ain and Abu Dhabi."],
                 aside_illustration="building", tone="ivory"),
        scope_grid(p, "", SCOPE, cols=4, eyebrow_text="Scope of service", tone="white"),
        section(
            f'<div class="grid-2"><div class="subtle-panel" id="requirements">{eyebrow("What you need to provide")}'
            f'{icon_list(p, NEEDS, cols=1, inline=True, loose=True)}</div>'
            + consult(p, "Building Design", headline("Discuss your building design project.", tag="h2"),
                      "Share a few details and our team will get back to you to discuss your requirements.",
                      variant="blush", button_label="Send Request", eyebrow_text="Get a consultation") + "</div>",
            tone="ivory", id="requirements-section"),
        process(p, headline("A clear path from concept to submission."), STEPS, tone="white"),
        service_faq(p, FAQ, headline("Common questions<br>about building design."), layout="split", link=None, tone="ivory"),
        related(p, ["municipality", "noc", "utilities"], headline_html=headline("Explore other<br>services."), variant="compact", tone="white"),
    ]
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Building<br>Design", None),
        lead="Architectural, structural and MEP design support with coordinated drawings and permit submission assistance in Al Ain and Abu Dhabi.",
        hero_photo="building-design", hero_alt="Modern five-storey mixed-use building with limestone cladding and bronze screens",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION, cta=None,
    )]
