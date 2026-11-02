# DRAFT COPY — owner review required (general guidance; no fees, durations or guarantees).
"""Article: Environmental impact assessment — planning your submission — reference 18."""
from .base import article_layout_b, register

META = register({
    "slug": "environmental-impact-assessment-guide",
    "title": "Environmental Impact Assessment: Planning Your Submission | Al Ain Approval",
    "description": "A practical guide to preparing an environmental impact assessment (EIA) submission for development projects in Al Ain and Abu Dhabi.",
    "headline_lines": ("Environmental<br>impact assessment:", "planning your submission."),
    "headline_plain": "Environmental impact assessment: planning your submission",
    "lead": "A practical guide to preparing an environmental impact assessment (EIA) submission for development projects in Al Ain and Abu Dhabi.",
    "excerpt": "What to expect from the environmental permitting process in Abu Dhabi emirate, from scoping and studies to submission and response.",
    "category": "Environmental", "category_slug": "environmental",
    "date": "2026-10-06", "read_minutes": 7,
    "hero_photo": "al-ain-architecture", "hero_alt": "Landscaped Al Ain development with palms and Jebel Hafeet behind",
    "card_photo": "courtyard-architecture", "card_alt": "Contemporary limestone courtyard with a perforated shade canopy",
})

SECTIONS = [
    {
        "id": "project-scope", "toc": "Project scope", "eyebrow": "Project scope", "headline": "Define the project and its context.",
        "illustration": "building",
        "body": (
            "<p>Environmental permitting in Abu Dhabi emirate, including Al Ain, is administered by the Environment Agency – Abu "
            "Dhabi (EAD). Whether a project needs a full environmental impact assessment or a lighter form of review depends "
            "on its type, scale and location, so the first step is a clear project description: the site, the proposed "
            "activities, the construction method, the operational phase and the surrounding environment.</p>"
            "<p>This description frames the environmental studies and identifies what needs to be assessed. Sensitive "
            "receptors nearby, such as residential areas, protected habitats, groundwater or heritage sites, will shape the "
            "scope of work the authority expects.</p>"
        ),
    },
    {
        "id": "environmental-studies", "toc": "Environmental studies", "eyebrow": "Environmental studies",
        "headline": "Assess potential environmental impacts.", "illustration": "environmental",
        "body": (
            "<p>Environmental studies typically cover air quality, noise, water resources, soil and groundwater, biodiversity, "
            "land use, traffic and waste management. Baseline information is collected for the site, the likely impacts of "
            "construction and operation are assessed, and mitigation measures are proposed to avoid, reduce or manage them.</p>"
            "<p>The scope and depth of the studies depend on the nature and size of the project and its surroundings. The "
            "assessment is prepared by an environmental consultant registered with the authority, and the findings are "
            "brought together in the EIA report along with a construction environmental management plan where required.</p>"
        ),
    },
    {
        "id": "document-coordination", "toc": "Document coordination", "eyebrow": "Document coordination",
        "headline": "Prepare and coordinate the submission.", "illustration": "noc",
        "body": (
            "<p>The EIA report and supporting documents should be prepared in line with the authority’s requirements and "
            "templates, and submitted through its electronic permitting system. Coordinating with the relevant stakeholders, "
            "the master developer, the municipality, utility providers and, where relevant, the community, helps ensure a "
            "clear and complete submission and reduces the need for further information requests.</p>"
            "<p>Consistency matters: the project description, drawings and studies should all describe the same scheme. "
            "Changes to the design during the assessment should be reflected before submission.</p>"
        ),
    },
    {
        "id": "next-steps", "toc": "Next steps", "eyebrow": "Next steps", "headline": "Submit and respond.",
        "illustration": "urban-planning",
        "body": (
            "<p>Once submitted, the authority reviews the assessment and may request clarifications or additional "
            "information. Timely and well-organised responses keep your project moving forward. When the environmental "
            "permit is issued it will carry conditions, often including monitoring and reporting during construction and "
            "operation, that need to be built into the project plan.</p>"
            "<p>Your consultant can manage the responses, the conditions and any later amendments, so the environmental "
            "approval stays aligned with the rest of your project approvals.</p>"
        ),
    },
]

CHECKLIST = [
    "Project description and location",
    "Proposed activities and scale",
    "Key environmental aspects to assess",
    "Available baseline information",
    "Required studies and methodology",
    "Supporting documentation",
    "Stakeholder coordination plan",
    "Submission and review process",
    "Potential information gaps",
]


def build():
    return [article_layout_b(
        META, SECTIONS, "Consultant discussion checklist", CHECKLIST,
        cta_text="Get expert guidance for your project in Al Ain and Abu Dhabi.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="environmental",
    )]
