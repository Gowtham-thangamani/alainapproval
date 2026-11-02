# DRAFT COPY — owner review required (general guidance; no fees, durations or guarantees).
"""Article: A practical guide to municipality approvals — reference 16."""
from .base import article_layout_a, register

META = register({
    "slug": "complete-guide-municipality-approvals",
    "title": "A Practical Guide to Municipality Approvals in Al Ain | Al Ain Approval",
    "description": "A clear, practical overview of how to prepare your project documents and work with a consultant to navigate municipality approvals in Al Ain and Abu Dhabi.",
    "headline_lines": ("A practical guide<br>to municipality", "approvals."),
    "headline_plain": "A practical guide to municipality approvals",
    "lead": "A clear, practical overview of how to prepare your project documents and work with a consultant to navigate municipality approvals in Al Ain and Abu Dhabi.",
    "excerpt": "Understand the key requirements, documentation and steps involved in obtaining municipality approvals for your project in Al Ain and Abu Dhabi.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-10-20", "read_minutes": 7,
    "hero_photo": "municipal-architecture", "hero_alt": "Contemporary civic building in Al Ain with shaded arches",
    "card_photo": "municipal-architecture", "card_alt": "Contemporary civic building in Al Ain with shaded arches",
})

SECTIONS = [
    {
        "id": "before-you-apply", "toc": "Before you apply", "eyebrow": "Before you apply",
        "headline": "Understand your project.",
        "body": (
            "<p>Municipality approval in Al Ain is managed by Al Ain City Municipality under the Department of Municipalities "
            "and Transport. Before anything is submitted, be clear about three things: the plot and its ownership, the intended "
            "use, and the scale of the works. A new villa, an extension, a change of use for a commercial unit and a demolition "
            "each follow a different route and call for different supporting approvals.</p>"
            "<p>Start by confirming the plot details on the title deed or site plan and checking the planning parameters that "
            "apply to it, such as permitted use, setbacks, height and plot coverage. These parameters shape the design, so "
            "finding out early avoids redesign later. A registered consultant can confirm them for you and identify which "
            "other clearances the municipality will expect to see, for example from Civil Defence, the utilities providers or "
            "the transport authority.</p>"
            "<p>Early preparation helps you move forward with clarity and confidence: you know what will be asked for, who "
            "needs to be involved and in what order the submissions should be made.</p>"
        ),
    },
    {
        "id": "preparing-your-submission", "toc": "Preparing your submission", "eyebrow": "Preparing your submission",
        "headline": "Get your documents ready.",
        "body": (
            "<p>A building permit submission typically includes the project details, the drawings and the supporting "
            "documents. Drawings are prepared and stamped by a consultant registered with the municipality and must follow the "
            "authority’s drawing standards and submission formats. Working with a consultant ensures your documents are well "
            "organised, meet authority requirements and are submitted through the correct channels.</p>"
            "<p>Check that the ownership documents, the consultant’s appointment letter and any existing approvals are current "
            "and consistent with each other. Inconsistencies between the title deed, the site plan and the drawings are one of "
            "the most common reasons for a submission to be returned.</p>"
        ),
        "cards": [
            ("building", "Project details", "Key information about your project, land and intended use."),
            ("urban-planning", "Drawings", "Architectural, structural and MEP drawings prepared in line with authority requirements."),
            ("noc", "Existing documents", "Title deed, site plans and any relevant approvals or NOCs related to your project."),
        ],
    },
    {
        "id": "coordinating-reviews", "toc": "Coordinating reviews", "eyebrow": "Coordinating reviews",
        "headline": "Work with your consultant.",
        "body": (
            "<p>Once submitted, the application is reviewed by the relevant municipality departments. Reviewers may raise "
            "technical comments on the drawings or ask for additional information or clearances from other authorities. "
            "This is a normal part of the process rather than a rejection.</p>"
            "<p>Your consultant liaises with the departments, responds to each comment, revises the drawings where needed and "
            "resubmits. Keeping the responses complete and well organised shortens the review cycle and keeps your project on "
            "track. Where other approvals are needed in parallel, such as a Civil Defence drawing approval or a utility "
            "connection NOC, the consultant sequences them so that the municipality has what it needs when it needs it.</p>"
        ),
    },
    {
        "id": "your-next-steps", "toc": "Your next steps", "eyebrow": "Your next steps",
        "headline": "Move your project forward.",
        "body": (
            "<p>When the permit is issued you can proceed to the next stage of your project. Construction normally has its own "
            "notifications and inspections, and a completion certificate is required before the building can be occupied. "
            "Keep copies of the permit, the approved drawings and any conditions attached to the approval, as later "
            "submissions will refer back to them.</p>"
            "<p>Your consultant continues to support you with follow-up submissions, modifications and the completion "
            "process, so you can stay focused on your overall project goals.</p>"
        ),
        "illustration": "municipality",
    },
]


def build():
    return [article_layout_a(META, SECTIONS,
                             cta_text="Get expert guidance on your municipality approvals in Al Ain and Abu Dhabi.")]
