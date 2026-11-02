"""Buildings Structural Evaluation — reference 15-structural-evaluation."""
from ...components import eyebrow, headline, section
from .common import overview, process, related, requirements, scope_grid, service_faq, service_page

SLUG = "buildings-structural-evaluation"
TITLE = "Buildings Structural Evaluation Al Ain | Structural Assessment"
DESCRIPTION = ("Professional buildings structural evaluation in Al Ain. Structural assessment, integrity inspection and certified "
               "engineering reports for existing buildings.")

SCOPE = [
    {"icon": "clipboard", "title": "Condition Survey", "text": "On-site inspection to assess the current structural condition."},
    {"icon": "planning", "title": "Drawing Review", "text": "Review of existing drawings and available structural information."},
    {"icon": "structure", "title": "Structural Analysis", "text": "Assessment of structural adequacy and load performance."},
    {"icon": "search", "title": "Load Assessment", "text": "Evaluation of imposed, dead and environmental loads as applicable."},
    {"icon": "layers", "title": "Defect Identification", "text": "Identification and documentation of structural defects and concerns."},
    {"icon": "document", "title": "Evaluation Report", "text": "Clear and detailed report with findings and recommendations."},
]

NEEDS = [
    "As-built drawings (if available)",
    "Building access for site inspection",
    "Scope letter outlining the purpose and required submissions",
    "Any previously issued reports or relevant documents",
]

STEPS = [
    {"icon": "hardhat", "title": "Inspect", "text": "Detailed site inspection and data collection."},
    {"icon": "search", "title": "Analyse", "text": "Technical analysis based on applicable standards and authority requirements."},
    {"icon": "document", "title": "Report", "text": "Preparation of a clear evaluation report with findings."},
    {"icon": "chat", "title": "Advise", "text": "Guidance on required actions and next steps for authority submission."},
]

FAQ = [
    ("What types of buildings can be evaluated?",
     "Residential, commercial, industrial and institutional buildings of any age. A structural evaluation is the "
     "engineering assessment of an existing building’s capacity and condition, covering site inspection, drawing review, "
     "material and condition assessment, structural analysis, and a report on integrity, defects and remedial measures."),
    ("Is a site visit always required?",
     "Yes. The condition survey on site is the basis of the assessment; it is combined with a review of the available "
     "drawings and structural analysis of the load-bearing elements."),
    ("Do you provide solutions if defects are found?",
     "Yes. The report identifies defects and capacity concerns and sets out remedial measures and recommendations to "
     "support decisions, modifications or approvals."),
    ("Can you coordinate with authorities on our behalf?",
     "Yes. Where the evaluation supports a renovation, change of use or permit application, we prepare the report to "
     "the authority’s requirements and coordinate the submission."),
    ("How long does the evaluation take?",
     "It depends on the size and complexity of the building and the information available. We agree the scope and "
     "programme at the consultation and keep you informed through inspection, analysis and reporting."),
    ("What will the evaluation report include?",
     "A certified structural evaluation report with the inspection findings, structural analysis, identified defects, "
     "load capacity and integrity assessment, and clear recommendations for remedial measures and next steps."),
]


def sections(p):
    out = [
        overview(p, "Service overview", headline("Expert structural evaluation", "for compliance and peace of mind."),
                 ["We assess existing and proposed buildings to ensure structural safety and compliance with relevant "
                  "authority requirements in Al Ain and Abu Dhabi. Our engineers provide clear, practical guidance to support "
                  "the issuance of permits, NOCs and related approvals."], aside_illustration="structural-evaluation", tone="white"),
        scope_grid(p, headline("A complete and practical evaluation."), SCOPE, cols=6, tone="ivory"),
        section(
            f'<div class="grid-2"><div id="requirements">{requirements(p, headline("What we need from you."), NEEDS, variant="checklist", intro="To start the structural evaluation, the following are typically required:", wrap=False)}</div>'
            f'<div id="process">{process(p, headline("A clear and structured approach."), STEPS, variant="compact", wrap=False)}</div></div>',
            tone="white", id="requirements-process"),
        service_faq(p, FAQ, headline("Your questions, answered."), layout="two-col", tone="ivory"),
        related(p, ["municipality", "utilities", "engineering-design"], headline_html=headline("Other services you may need."), tone="white"),
    ]
    return out


def build():
    return [service_page(
        SLUG, title_lines=("Buildings<br>Structural", "Evaluation."),
        lead="Comprehensive structural evaluation to support your authority approvals in Al Ain and Abu Dhabi.",
        hero_photo="structural-inspection", hero_alt="Engineer in a hard hat and safety vest reviewing drawings at a construction site",
        sections=sections, faq_items=FAQ, title=TITLE, description=DESCRIPTION,
        fact_card=("building", "Safe structures. Smoother approvals.", "Technical evaluation with authority alignment."),
        cta=("Ready to get started?", "Let’s discuss your structural evaluation.",
             "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation"),
    )]
