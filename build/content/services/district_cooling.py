"""District Cooling Design — reference 09-district-cooling."""
from ...components import eyebrow, headline, icon, photo, section
from .common import consult, icon_list, process, related, requirements, service_faq, service_page

SLUG = "district-cooling-design"
TITLE = "District Cooling Design Al Ain | Chilled Water Networks"
DESCRIPTION = ("Professional district cooling design in Al Ain. Efficient chilled water network design, cooling load analysis "
               "and authority approvals for developments.")

SCOPE = [
    {"icon": "cooling", "title": "Cooling load analysis", "text": "Assessment of cooling demand based on project data and usage."},
    {"icon": "pipe", "title": "Chilled water networks", "text": "Route and configure chilled water distribution networks."},
    {"icon": "layers", "title": "Plant interface coordination", "text": "Coordinate with the district cooling plant and prepare design drawings for submissions."},
]

INFO = [
    {"icon": "document", "title": "Project brief and layouts", "text": "Master plan, building layouts and development details."},
    {"icon": "chart", "title": "Load data", "text": "Building load information and relevant technical data."},
]

STEPS = [
    {"icon": "document", "title": "Information review", "text": "Review project brief, layouts and load data."},
    {"icon": "search", "title": "Analysis", "text": "Carry out cooling load analysis and assess options."},
    {"icon": "target", "title": "Design development", "text": "Prepare network routing, plant interface coordination and design drawings."},
    {"icon": "send", "title": "Submission support", "text": "Finalise documentation and support authority submission."},
]

FAQ = [
    ("What information is required to start the design?",
     "We typically need the development master plan and building data, a consultant assignment letter with project "
     "details, and cooling load calculations with design reports. We then prepare the design and documentation for "
     "approval and coordinate with the relevant authorities through to sign-off."),
    ("Do you coordinate with the district cooling provider?",
     "Yes. We coordinate the plant interface with the district cooling provider and the utility and infrastructure "
     "authorities, so the network design, connection points and submissions are aligned from the outset."),
    ("What deliverables are included in the design?",
     "Cooling load analysis and demand assessment, chilled water distribution network design, central plant and pumping "
     "system design, energy-efficiency optimisation, and the drawings and technical reports required for authority "
     "approval."),
    ("Can you support revisions requested by authorities?",
     "Yes. We respond to technical comments, revise the drawings and reports as required and resubmit, following up "
     "with the authorities until the design is approved."),
    ("Is this service applicable to both new and existing developments?",
     "Yes. We design new chilled water networks for developments and also assess and extend existing systems where "
     "buildings are being added or connected to a central plant."),
]


def sections(p):
    left = (f'<div id="overview">{eyebrow("Service overview")}{headline("Efficient cooling", "in connected communities.")}'
            '<p class="section-text">We support the design of district cooling systems for new developments, ensuring compliance '
            'with relevant authority requirements and smooth coordination across stakeholders.</p>'
            f'<div id="scope" style="margin-top:36px">{eyebrow("Scope of work")}{icon_list(p, SCOPE, cols=3)}</div>'
            f'<div id="requirements" style="margin-top:36px">{requirements(p, "", INFO, variant="cards", eyebrow_text="Information required", wrap=False, cols=2)}</div></div>')
    right = (f'<div class="overview-aside"><div class="panel-soft">{icon(p, "document", 48)}<div><h3>Design concept</h3>'
             '<p>A coordinated and compliant design concept for district cooling systems.</p></div></div>'
             + consult(p, "District Cooling Design", headline("Get a Consultation", tag="h2"),
                       "Discuss your district cooling design requirements with our specialists.", variant="red",
                       button_label="Send Request", eyebrow_text="Get started") + "</div>")
    out = [section(f'<div class="grid-2 grid-2--wide-left"><div>{left}</div><div>{right}</div></div>', tone="white", id="overview-section")]
    out.append(process(p, headline("A clear path from data to design."), STEPS, tone="ivory"))
    faq_block = service_faq(p, FAQ, headline("Common questions."), layout="stack", link=None, wrap=False)
    out.append(section(
        f'<div class="grid-2 grid-2--center"><div class="bleed-left">'
        f'{photo(p, "district-cooling-plant", "Insulated chilled water pipes and valves at a district cooling plant", sizes="(min-width:1024px) 50vw, 100vw", cls="photo-rounded photo-rounded--right")}</div>'
        f'<div id="faq">{faq_block}</div></div>', tone="white", id="faq-section"))
    out.append(related(p, ["municipality", "civil-defense", "utilities", "environmental"],
                       headline_html=headline("You may also be interested in."), tone="ivory"))
    return out


def build():
    return [service_page(
        SLUG, title_lines=("District Cooling<br>Design", None),
        lead="Technical design support for district cooling systems in line with authority requirements in Al Ain and Abu Dhabi.",
        hero_photo="district-cooling-development", hero_alt="Residential development beside a canal served by district cooling",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION,
        cta=("Ready to discuss your project?", "Let’s move your project forward.",
             "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation"),
    )]
