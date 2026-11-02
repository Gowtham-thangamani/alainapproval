"""Pipeline Design — reference 10-pipeline-design."""
from ...components import button, eyebrow, headline, illustration, section
from .common import (concept_card, contact_href, icon_list, overview, process, scope_grid, service_faq, service_page,
                     side_photo)

SLUG = "pipeline-design"
TITLE = "Pipeline Design Al Ain | Utility & Infrastructure Pipelines"
DESCRIPTION = ("Professional pipeline design in Al Ain. Hydraulic design, routing and authority approvals for water, sewerage "
               "and utility pipelines.")

SCOPE = [
    {"icon": "route", "title": "Network planning", "text": "Development of efficient pipeline networks based on project needs and authority standards."},
    {"icon": "chart", "title": "Hydraulic analysis", "text": "Flow, pressure and capacity analysis to ensure optimal and reliable performance."},
    {"icon": "location", "title": "Routing coordination", "text": "Coordination with existing utilities and infrastructure to define suitable routes."},
    {"icon": "layers", "title": "Engineering drawings", "text": "Preparation of detailed design drawings in line with authority requirements."},
    {"icon": "documents", "title": "Authority submissions", "text": "Compilation and submission of complete design packages to relevant authorities."},
]

NEEDS = [
    {"icon": "survey", "title": "Survey and base data", "text": "Topographic survey and relevant utility data for the project area."},
    {"icon": "clipboard", "title": "Project scope", "text": "Project details including land use, connection points and special requirements."},
    {"icon": "document", "title": "Additional information", "text": "Any available reports, standards or previous correspondence with authorities."},
]

STEPS = [
    {"icon": "chat", "title": "Consultation", "text": "Understand your project requirements and objectives."},
    {"icon": "document", "title": "Design development", "text": "Prepare design concept, analysis and drawings."},
    {"icon": "send", "title": "Authority submission", "text": "Coordinate and submit the required documentation."},
    {"icon": "check-circle", "title": "Follow up", "text": "Liaise with authorities and address comments until closure."},
]

FAQ = [
    ("What types of pipelines can you design?",
     "Pipeline design is the engineering of pipe systems that convey water, wastewater or other utilities. We design "
     "water, sewerage and utility pipelines, including hydraulic analysis, material and diameter selection, route "
     "planning, and the protection of crossings and existing services, all to approved Abu Dhabi codes and standards."),
    ("What information is required to start the design?",
     "A site survey with levels and utility records, a consultant assignment letter with project details, and the "
     "project scope including connection points. From these we develop hydraulic calculations, drawings and method "
     "statements."),
    ("Do you coordinate with relevant authorities?",
     "Yes. We prepare the submission to authority requirements, coordinate with existing utility owners on routing and "
     "crossings, and follow up with the authorities to final sign-off."),
    ("Can you support design changes or additional submissions?",
     "Yes. Where authority comments or site conditions require changes, we revise the hydraulic design, drawings and "
     "reports and manage the resubmission until the design is approved."),
]


def sections(p):
    out = [
        overview(p, "Service overview", headline("Complete pipeline design support."),
                 ["We provide end-to-end pipeline design services aligned with authority requirements, helping you move from "
                  "concept to submission with clarity and confidence. Our engineers select appropriate materials and diameters "
                  "and plan optimal routes that avoid clashes with existing utilities."],
                 aside_html=concept_card(p, "pipeline"), tone="white"),
        scope_grid(p, headline("What we cover."), SCOPE, cols=5, tone="ivory"),
        section(f'{eyebrow("Requirements")}{headline("What we need from you.")}'
                '<p class="section-text" style="margin-bottom:28px">To get started, we typically require the following:</p>'
                f'{icon_list(p, NEEDS, cols=3, inline=True)}', tone="white", id="requirements"),
        process(p, headline("A clear path to submission."), STEPS, tone="ivory", cls="steps-row--boxed"),
    ]
    faq_block = service_faq(p, FAQ, headline("Common questions."), layout="stack", link=None, eyebrow_text="Frequent questions", wrap=False)
    out.append(section(
        f'<div class="grid-2 grid-2--wide-left"><div id="faq">{faq_block}</div>'
        f'<div>{side_photo(p, "pipeline-infrastructure", "New utility pipeline being installed beside an Al Ain development")}</div></div>',
        tone="white", id="faq-section"))
    out.append(
        f'<section class="cta-band cta-band--related" id="related"><div class="container cta-band__inner">'
        f'<div class="cta-band__text">{eyebrow("Related services", light=True)}<h2>Need support with related approvals?</h2>'
        f'<p>Explore our other services to see how we can support your project.</p></div>'
        f'<div class="cta-band__action">{button("View All Services", "services.html", "white", p=p)}</div></div></section>')
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Pipeline Design", "From concept<br>to authority submission."),
        lead="Expert pipeline design support for water, wastewater and utility networks in Al Ain and Abu Dhabi.",
        hero_photo="pipeline-infrastructure", hero_alt="Large utility pipeline in a trench beside a modern Al Ain development",
        buttons=[("Discuss Your Project", contact_href(SLUG), "primary"), ("Get a Consultation", "contact.html", "outline")],
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION, cta=None,
    )]
