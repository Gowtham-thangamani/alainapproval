"""About page — reference 02-about."""
from .. import schema
from ..components import (Page, button, cta_band, eyebrow, headline, hero, icon, illustration, photo, process_steps,
                          section, section_intro)

TITLE = "About Al Ain Approval | Authority Approval Consultancy in Al Ain & Abu Dhabi"
DESCRIPTION = ("Al Ain Approval is an authority approval consultancy in Al Ain and Abu Dhabi, part of the DAS and Partners "
               "network. Local knowledge, clear direction and end-to-end support for permits, NOCs and engineering approvals.")

STORY = [
    "Al Ain Approval was founded to make the authority approval process simpler, clearer and more efficient for "
    "projects across Al Ain and Abu Dhabi. Part of the DAS and Partners Engineering Consultancy network, we combine "
    "deep local knowledge with practical engineering experience to support our clients from initial consultation "
    "through to final approval.",
    "What began as a consultancy focused on municipality permits has grown into a one-stop service covering Civil "
    "Defense, environmental, traffic, utilities, telecom and NOC approvals, together with the engineering design work "
    "that sits behind them. Whether you are a developer, contractor, consultant or homeowner, we handle the paperwork "
    "and the coordination so you can focus on your project.",
]

VALUES = [
    ("shield", "Integrity", "We provide honest advice and act in our clients’ best interests."),
    ("layers", "Expertise", "We bring deep local knowledge and practical experience."),
    ("document-check", "Transparency", "We keep our clients informed at every stage of the process."),
    ("team", "Client focus", "We tailor our support to each project’s unique needs and goals."),
]

STEPS = [
    {"icon": "chat", "title": "Initial consultation", "text": "We understand your project objectives, requirements and timelines."},
    {"icon": "document", "title": "Documentation support", "text": "We help compile and prepare the required drawings, reports and submissions."},
    {"icon": "send", "title": "Authority coordination", "text": "We liaise with relevant authorities and respond to requirements."},
    {"icon": "check-circle", "title": "Ongoing support", "text": "We keep you informed and coordinate next steps until your project moves forward."},
]


def build():
    p = Page(
        path="about.html", title=TITLE, description=DESCRIPTION, active="About", og_image="consultancy-team",
        schema=[schema.breadcrumbs([("Home", "index.html"), ("About", "about.html")]), schema.organization()],
        body_class="page-about",
    )
    body = [hero(
        p, "About us", headline("Local knowledge.", "Clear direction.", tag="h1"),
        "We are an authority approval consultancy specialising in Al Ain and Abu Dhabi, helping individuals, businesses "
        "and developers navigate permit, NOC and engineering approval processes with clarity and confidence.",
        [("Get a Consultation", "contact.html", "primary")],
        "consultancy-team", "Al Ain Approval consultants reviewing drawings together outdoors",
    )]

    story_text = "".join(f'<p class="section-text">{t}</p>' for t in STORY)
    mission = (
        f'<div class="card">{illustration(p, "municipality")}<h3>Our mission</h3>'
        '<p>To provide expert guidance and dependable support for authority approvals, helping our clients move their projects forward with confidence.</p></div>'
        f'<div class="card">{illustration(p, "building")}<h3>Our vision</h3>'
        '<p>To be a trusted partner for authority approvals in Al Ain and Abu Dhabi, known for our professionalism, local expertise and client-focused approach.</p></div>')
    body.append(section(
        f'<div class="grid-2 grid-2--wide-left"><div>{eyebrow("Our story")}'
        f'{headline("Built on local insight", "and practical experience.")}{story_text}</div>'
        f'<div class="mission-cards" data-reveal>{mission}</div></div>',
        tone="white", id="story"))

    values = "".join(f'<li>{icon(p, ic, 44)}<h3>{t}</h3><p>{d}</p></li>' for ic, t, d in VALUES)
    body.append(section(
        f'<div class="values"><div>{eyebrow("Our values")}{headline("Principles that guide<br>every project.")}</div>'
        f'<ul class="icon-list icon-list--4">{values}</ul></div>',
        tone="ivory", id="values"))

    body.append(section(
        f'<div class="grid-2 grid-2--center"><div class="bleed-left">'
        f'{photo(p, "planning-documents", "Consultants marking up a site plan beside a laptop", sizes="(min-width:1024px) 50vw, 100vw", cls="photo-rounded photo-rounded--right")}</div>'
        f'<div>{eyebrow("Our disciplines")}{headline("A collaborative approach<br>across all disciplines.")}'
        '<p class="section-text">We support a wide range of projects, working with owners, developers, consultants and '
        'contractors to coordinate requirements, prepare documentation and liaise with relevant authorities. Our '
        'multidisciplinary approach ensures a smoother, more coordinated approval journey from start to finish.</p>'
        f'<p style="margin-top:28px">{button("Our Services", "services.html", "outline", p=p)}</p></div></div>',
        tone="white", id="disciplines"))

    body.append(section(
        process_steps(p, headline("A clear path from consultation to approval."), STEPS, eyebrow_text="Our approach"),
        tone="ivory", id="approach"))

    body.append(cta_band(
        p, "Ready to get started?", "Let’s discuss your project.",
        "Get expert guidance on authority approvals in Al Ain and Abu Dhabi.", "Get a Consultation", "contact.html"))
    return [(p, "".join(body))]
