# DRAFT COPY — owner review required (general guidance; no fees, durations or guarantees).
"""Article: Understanding civil defense fire safety requirements — reference 17."""
from .base import article_layout_b, register

META = register({
    "slug": "civil-defense-fire-safety-requirements",
    "title": "Understanding Civil Defense Fire Safety Requirements | Al Ain Approval",
    "description": "A practical overview of key fire safety requirements for Civil Defense approvals in Al Ain and Abu Dhabi, and how to prepare your project for a smoother submission process.",
    "headline_lines": ("Understanding<br>civil defense", "fire safety requirements."),
    "headline_plain": "Understanding civil defense fire safety requirements",
    "lead": "A practical overview of key fire safety requirements for Civil Defense approvals in Al Ain and Abu Dhabi, and how to prepare your project for a smoother submission process.",
    "excerpt": "An overview of civil defense requirements, documentation and the submission and inspection process for buildings in Al Ain and Abu Dhabi.",
    "category": "Civil Defense", "category_slug": "civil-defense",
    "date": "2026-10-13", "read_minutes": 6,
    "hero_photo": "fire-safety-system", "hero_alt": "Red fire sprinkler pipework and sprinkler head in a modern interior",
    "card_photo": "fire-safety-system", "card_alt": "Red fire sprinkler pipework and sprinkler head in a modern interior",
})

SECTIONS = [
    {
        "id": "overview", "toc": "Overview", "eyebrow": "Overview", "headline": "The role of Civil Defense in fire safety",
        "illustration": "civil-defense",
        "body": (
            "<p>In Abu Dhabi emirate, including Al Ain, fire and life safety in buildings is regulated by the Abu Dhabi Civil "
            "Defence Authority, applying the UAE Fire and Life Safety Code of Practice. Civil Defence approval is required at "
            "the design stage and again at completion, and it applies to new buildings, fit-outs, changes of use and "
            "significant modifications, whether residential, commercial, industrial or institutional.</p>"
            "<p>The requirements cover means of escape, fire compartmentation, fire detection and alarm systems, fire "
            "suppression such as sprinklers and hose reels, emergency lighting and signage, and the access the fire "
            "service needs around the building. Understanding these early supports a more efficient approval process and a "
            "safer built environment for occupants and the wider community.</p>"
        ),
    },
    {
        "id": "design-documentation", "toc": "Design documentation", "eyebrow": "Design documentation",
        "headline": "Preparing the right documentation", "illustration": "noc",
        "body": (
            "<p>A well-prepared design package demonstrates how your project complies with the applicable fire safety "
            "requirements. It typically includes the architectural drawings showing escape routes, travel distances and fire "
            "compartments, the MEP drawings for the fire alarm, sprinkler, extinguishing and emergency lighting systems, and "
            "the supporting calculations and system specifications.</p>"
            "<p>Submissions are made through the authority’s electronic services by a consultant or contractor registered "
            "with Civil Defence, and the systems themselves must use approved products. Preparing the package to the code "
            "and the authority’s drawing conventions reduces the number of comments raised during review.</p>"
        ),
    },
    {
        "id": "inspection-preparation", "toc": "Inspection preparation", "eyebrow": "Inspection preparation",
        "headline": "Getting ready for inspection", "illustration": "building",
        "body": (
            "<p>Before the final inspection, make sure the installed systems match the approved design and are fully "
            "functional: detectors and sounders tested, sprinkler and hose-reel systems commissioned, emergency lighting and "
            "exit signage working, fire doors closing correctly and escape routes clear. Test and commissioning certificates "
            "from the installers are normally required.</p>"
            "<p>Good coordination with the contractors and a clear understanding of what the inspector will check helps avoid "
            "a failed inspection and the delay of a re-inspection. The completion certificate issued after a successful "
            "inspection is a prerequisite for occupying the building.</p>"
        ),
    },
    {
        "id": "working-with-your-consultant", "toc": "Working with your consultant", "eyebrow": "Working with your consultant",
        "headline": "Expert support at every stage", "illustration": "municipality",
        "body": (
            "<p>An experienced approval consultant helps you interpret the requirements for your specific building, "
            "coordinates the design team, prepares the documentation to the authority’s standards and liaises with Civil "
            "Defence throughout submission, review and inspection. That lets you focus on delivering the project while the "
            "approval moves forward.</p>"
            "<p>If you are unsure whether your project needs Civil Defence approval, or which systems apply, a short "
            "consultation at the outset is the quickest way to find out.</p>"
        ),
    },
]

CHECKLIST = [
    "Review project scope and occupancy",
    "Prepare architectural and MEP drawings",
    "Include fire protection system layouts",
    "Provide supporting design calculations",
    "Ensure systems are installed as approved",
    "Coordinate pre-inspection readiness",
    "Liaise with authorities through a consultant",
]


def build():
    return [article_layout_b(
        META, SECTIONS, "Article checklist", CHECKLIST,
        cta_text="Speak with our team for expert support with Civil Defense approvals in Al Ain and Abu Dhabi.",
        cta_band_text=("Ready to discuss your project?", "Get expert guidance on Civil Defense approvals.",
                       "Our team is here to support you at every stage, from documentation to submission."),
        cta_illustration="civil-defense",
    )]
