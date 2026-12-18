# General guidance; no fees, durations or guarantees. Facts from the Abu Dhabi Media Office report of 10 Nov 2026, the UPPC
# LIVEX 2026 release (via Zawya) and the Al Ain City Municipality pages on the DMT website.
"""Article: Al Ain Urban Plan 2040 - what the plan and the City Centre Plan mean for owners and developers."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-urban-plan-2040-guide",
    "title": "Al Ain Urban Plan 2040: Owner's Guide | Al Ain Approval",
    "description": "Al Ain Urban Plan 2040 explained: where the plan stands, the City Centre Plan, and what owners and developers should do before they apply for approvals.",
    "headline_lines": ("Al Ain Urban Plan 2040:", "what it means for your project."),
    "headline_plain": "Al Ain Urban Plan 2040: what the plan and the City Centre Plan mean for owners and developers",
    "lead": "Al Ain's long-term urban plan is more than half prepared, and a draft City Centre Plan has been reviewed at the highest local level. Here is where it stands and how to prepare your project.",
    "excerpt": "Al Ain Urban Plan 2040: where the plan stands, what the draft City Centre Plan covers, and what owners, developers and consultants should do now.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-18", "read_minutes": 12,
    "hero_photo": "al-ain-urban-plan-2040", "hero_alt": "Al Ain Urban Plan 2040 - date palm oasis beneath rocky hills",
    "card_photo": "al-ain-urban-plan-2040", "card_alt": "Date palm oasis representing the Al Ain Urban Plan 2040",
})

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "What is the Al Ain Urban Plan 2040?", "illustration": "urban-planning",
        "body": (
            "<p><strong>The Al Ain Urban Plan 2040</strong> is the long-term spatial plan being prepared for the Al Ain Region by "
            "the Urban Planning and Permits Centre (UPPC) at the Department of Municipalities and Transport (DMT) with Al Ain City "
            "Municipality. On 10 November 2026, Sheikh Hazza bin Zayed Al Nahyan, the Ruler's Representative in the Al Ain Region, "
            "reviewed its progress, including a draft Al Ain City Centre Plan. The plan is still in preparation, so existing "
            "approval rules apply today.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>The plan sets proposed directions for Al Ain's growth to 2040, built on a public survey and technical analysis.</li>"
            "<li>A draft Al Ain City Centre Plan was presented in November 2026.</li>"
            "<li>The UPPC says the material shows emerging directions. It is not a final masterplan or a list of approved projects.</li>"
            "<li>Current planning, permit and design requirements continue to apply to every project.</li>"
            "<li>Owners and developers can prepare now by checking site information and keeping designs flexible.</li>"
            "</ul>"
        ),
    },
    {
        "id": "review", "toc": "The 10 November review", "eyebrow": "Latest news",
        "headline": "What happened at the 10 November 2026 review?", "illustration": "municipality",
        "body": (
            "<p>According to the Abu Dhabi Media Office, Sheikh Hazza bin Zayed Al Nahyan met a delegation from Al Ain City "
            "Municipality and the UPPC. Sheikh Mohammed bin Hamdan bin Zayed Al Nahyan, Undersecretary of the Ruler's "
            "Representative Court in the Al Ain Region, attended, along with Rashed Musabbeh Al Manei, Director-General of Al Ain "
            "City Municipality, and Abdulla Mohamed Al Blooshi, Director-General of the UPPC.</p>"
            "<p>The delegation presented:</p>"
            "<ul>"
            "<li>the key outcomes of the plan and proposed directions for future urban growth;</li>"
            "<li>the draft <strong>Al Ain City Centre Plan</strong>, with its planning and design visions, development projects "
            "and initiatives;</li>"
            "<li>the results of coordination among the relevant entities, with their proposals and recommendations;</li>"
            "<li>the findings of the Al Ain Urban Plan survey and community participation indicators, which show residents' "
            "aspirations and priorities.</li>"
            "</ul>"
            "<p>The report also says the meeting covered the remaining stages, a proposed timeline and the priorities and "
            "decisions needed to advance the plan. It did not publish dates, figures or project names for the City Centre Plan. "
            "Treat any specific date or project you hear about elsewhere as unconfirmed until the authorities publish it.</p>"
        ),
    },
    {
        "id": "status", "toc": "Where the plan stands", "eyebrow": "Status",
        "headline": "How far has the Al Ain Urban Plan 2040 progressed?", "illustration": "building",
        "body": (
            "<p>At LIVEX 2026, the UPPC presented the emerging spatial direction for Al Ain to 2040. It said the plan is in its "
            "second preparation stage and is <strong>58 per cent complete</strong>.</p>"
            "<p>The evidence base is wide:</p>"
            "<ul>"
            "<li>a public survey with <strong>5,346 responses</strong> to 40 questions, in Arabic and English;</li>"
            "<li>a review of more than one million geolocated public digital expressions;</li>"
            "<li>technical analysis, stakeholder input and government priorities.</li>"
            "</ul>"
            "<p>The UPPC stresses that the survey does not represent the whole population and does not decide planning outcomes "
            "on its own. Among respondents, 48.5 per cent valued Al Ain's peaceful environment most, 40.9 per cent wanted more "
            "parks and green spaces and 36 per cent wanted more employment opportunities.</p>"
            "<p>The UPPC also noted that the LIVEX content reflects emerging directions and progress to date. It is not a "
            "final masterplan and not an announcement of approved projects. That matters for anyone planning to buy, design or "
            "build.</p>"
        ),
    },
    {
        "id": "outcomes", "toc": "Five outcomes", "eyebrow": "Direction",
        "headline": "What are the five long-term outcomes?", "illustration": "urban-planning",
        "body": (
            "<p>The UPPC groups the plan's aims under five outcomes. Each points to the kind of projects that are likely to be "
            "welcomed.</p>"
            "<ol>"
            "<li><strong>Prosperous and Authentic.</strong> Economic opportunity, while preserving cultural and natural "
            "identity.</li>"
            "<li><strong>Healthy and Liveable Communities.</strong> Neighbourhoods, facilities, public spaces and services.</li>"
            "<li><strong>Sustainable and Resilient.</strong> Care for oases, water, agriculture and ecosystems, and resilience "
            "to environmental and climate pressures.</li>"
            "<li><strong>Accessible and Connected Mobility.</strong> Access to jobs, services and recreation, with regional "
            "connections.</li>"
            "<li><strong>Agile Governance and Implementation.</strong> Clear responsibilities, coordination, monitoring and "
            "delivery.</li>"
            "</ol>"
            "<p>For a private project, the message is practical. Designs that respect the oasis and local identity, provide "
            "good public space and shade, handle water carefully and connect well to streets and paths are aligned with the "
            "stated direction. Designs that ignore context may meet more questions as the plan matures.</p>"
        ),
    },
    {
        "id": "city-centre", "toc": "City Centre Plan", "eyebrow": "City Centre",
        "headline": "What does the Al Ain City Centre Plan involve?", "illustration": "villa",
        "body": (
            "<p>The UPPC describes the Al Ain City Centre Masterplan as a way to revitalise the urban core. The reported ideas "
            "include:</p>"
            "<ul>"
            "<li><strong>green, heritage and natural corridors</strong> linking Al Ain Oasis, Al Jahili Fort, Al Ain Museum "
            "and the Grand Mosque;</li>"
            "<li><strong>shaded pedestrian routes</strong>;</li>"
            "<li><strong>urban farming</strong>;</li>"
            "<li><strong>active cultural realms</strong>, meaning public places for events and everyday life.</li>"
            "</ul>"
            "<p>The UPPC said a preliminary masterplan was targeted for completion by November 2026. The 10 November review "
            "covered a draft City Centre Plan. No boundary map, project list or timetable has been published in the reports we "
            "reviewed.</p>"
            "<p>If your property is in or near the city centre, the safest assumption is that the plan may influence "
            "pedestrian links, public realm, shade, greenery and the treatment of heritage and oasis edges. Whether it affects "
            "your plot, and how, can only be confirmed by the authorities.</p>"
        ),
    },
    {
        "id": "policies-projects", "toc": "From plan to projects", "eyebrow": "Delivery",
        "headline": "How will the plan turn into projects?", "illustration": "noc",
        "body": (
            "<p>The UPPC says the plan uses a <strong>Policies, Initiatives and Projects (PIPs)</strong> model. It gives a "
            "structured path from long-term direction to delivery and clarifies the roles of government entities, "
            "municipalities, developers and other partners.</p>"
            "<p>In plain terms, a plan of this kind usually works in three layers. Policies set rules and priorities. "
            "Initiatives are programmes that carry the policies forward. Projects are the buildings, streets and public spaces "
            "that are actually built. Private developers can expect to meet the policies when they design, and may be asked to "
            "contribute to initiatives and projects through the usual approval process.</p>"
            "<p>Nothing in the published material says that private owners must change existing approved buildings. It also "
            "does not set any new approval step. Check the current position with Al Ain City Municipality before you assume "
            "either way.</p>"
        ),
    },
    {
        "id": "binding", "toc": "Does it change approvals?", "eyebrow": "What applies now",
        "headline": "Does the plan change what I need to get approved today?", "illustration": "noc",
        "body": (
            "<p>Not at present. The plan is still being prepared and the authorities have described the material as emerging "
            "direction. Until formal rules or guidance are issued, your project is judged under the planning, building permit, "
            "Civil Defence, utility and design requirements that already apply.</p>"
            "<p>That said, plans of this kind often shape later guidance and the way reviewers discuss a design. A project that "
            "already reflects the stated outcomes is easier to defend. Our guides to "
            "<a href=\"emirate-dna-al-ain-architecture-guide.html\">Emirate DNA in Al Ain</a> and "
            "<a href=\"abu-dhabi-circular-9-2026-al-ain-construction.html\">Abu Dhabi Circular No. 9 of 2026</a> show two other "
            "recent changes that affect Al Ain projects, one on design identity and one on construction documentation.</p>"
        ),
    },
    {
        "id": "prepare", "toc": "How to prepare", "eyebrow": "How to prepare",
        "headline": "What should owners and developers do now?", "illustration": "urban-planning",
        "body": (
            "<p>You cannot apply to the plan, but you can prepare your project to be ready for it. We recommend these steps.</p>"
            "<ol>"
            "<li><strong>Get the official site information.</strong> Al Ain City Municipality lists a service to request a "
            "site plan with detailed land and real estate plans, and a service to request a building permit once notification "
            "approval is received. Start from the site plan.</li>"
            "<li><strong>Ask the municipality about the plan.</strong> Ask whether the plan or the City Centre Plan affects your "
            "plot, and record the answer in writing.</li>"
            "<li><strong>Check heritage and ground conditions early.</strong> The municipality's geophysical study process asks "
            "owners or project consultants to provide a clearance letter from the Heritage Authority confirming the site is "
            "free of archaeological or heritage remains. Ask your consultant whether this applies to your site.</li>"
            "<li><strong>Design for the context.</strong> Respect the oasis edge, local materials, shade and pedestrian routes, "
            "and keep frontages and entrances friendly to people on foot.</li>"
            "<li><strong>Keep the design flexible.</strong> Avoid details that would be costly to change if a pedestrian link, "
            "setback or public space is later required nearby.</li>"
            "<li><strong>Appoint a consultant who knows Al Ain.</strong> Local experience helps with the municipality, heritage "
            "and utility steps.</li>"
            "<li><strong>Watch for official publications.</strong> Follow the Abu Dhabi Media Office, the UPPC and DMT for the "
            "next stages.</li>"
            "</ol>"
            "<p>Our <a href=\"../building-design.html\">building design</a> and <a href=\"../villa-design.html\">villa design</a> "
            "teams can prepare concepts and submissions that respond to the Al Ain context.</p>"
        ),
    },
    {
        "id": "roles", "toc": "Who is affected", "eyebrow": "Project teams",
        "headline": "What does it mean for owners, developers, consultants and contractors?", "illustration": "building",
        "body": (
            "<p><strong>Owners.</strong> If you are about to buy land in Al Ain, ask what the plan may mean for the plot "
            "before you commit. A site near the oasis, a heritage landmark or the city centre deserves extra checks.</p>"
            "<p><strong>Developers.</strong> Large schemes should show how they support the five outcomes: public space, "
            "shade, mobility links, water care and local identity. Early talks with the municipality can save redesign. See "
            "our <a href=\"complete-guide-municipality-approvals.html\">guide to municipality approvals</a> for the standard route.</p>"
            "<p><strong>Consultants.</strong> Expect more questions on context, heritage and public realm. A short design "
            "statement that explains how the scheme responds to its setting is worth including in every submission.</p>"
            "<p><strong>Contractors.</strong> Plan for site conditions that come with older urban areas: heritage sensitivity, "
            "narrow access and shared services. Keep records, because phase documentation duties under Circular No. 9 of 2026 "
            "also apply.</p>"
        ),
    },
    {
        "id": "worked-example", "toc": "Worked example", "eyebrow": "Worked example",
        "headline": "How might a city-centre project prepare?", "illustration": "villa",
        "body": (
            "<p>Consider an owner who wants to redevelop a small commercial building near the heart of Al Ain. This is an "
            "illustration, not advice for a specific plot.</p>"
            "<p>The consultant begins with the site plan from the municipality and asks, in writing, whether the draft City "
            "Centre Plan affects the plot. They also check whether a Heritage Authority clearance letter is needed. While "
            "waiting for answers, they test two layouts. One keeps a covered, shaded passage along the street frontage. The "
            "other sets the building back slightly to leave room for planting.</p>"
            "<p>When the municipality replies, the design is adjusted to the answer. The submission includes a short design "
            "statement that explains the shade, planting and pedestrian access. Because the options were tested early, the "
            "owner avoids a late redesign. The standard building permit route then proceeds as usual.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Mistakes to avoid", "eyebrow": "Common mistakes",
        "headline": "What are the common mistakes to avoid?", "illustration": "structural-evaluation",
        "body": (
            "<ol>"
            "<li><strong>Treating the draft as final.</strong> The UPPC says the material is not a final masterplan.</li>"
            "<li><strong>Ignoring it altogether.</strong> A plan that is 58 per cent complete will shape guidance later.</li>"
            "<li><strong>Relying on rumours.</strong> Maps and project lists circulating informally are not official.</li>"
            "<li><strong>Skipping the heritage check.</strong> Surprises about heritage remains are costly once work starts.</li>"
            "<li><strong>Over-designing for an unconfirmed future.</strong> Keep the design flexible rather than guessing.</li>"
            "<li><strong>Forgetting existing rules.</strong> Planning, permit, Civil Defence and utility approvals still apply "
            "in full.</li>"
            "</ol>"
        ),
    },
]

CHECKLIST = [
    "Official site plan for the plot",
    "Written reply on plan or City Centre impact",
    "Heritage clearance check",
    "Ground and site conditions reviewed",
    "Context-led design and shade strategy",
    "Pedestrian links and frontage considered",
    "Short design statement for submission",
    "Official sources monitored for updates",
]

FAQ = [
    ("What is the Al Ain Urban Plan 2040?",
     "It is the long-term spatial plan for the Al Ain Region being prepared by the Urban Planning and Permits Centre at the "
     "Department of Municipalities and Transport with Al Ain City Municipality. It sets proposed directions for growth to 2040."),
    ("How complete is the plan?",
     "At LIVEX 2026, the UPPC said the plan was in its second preparation stage and 58 per cent complete."),
    ("What is the Al Ain City Centre Plan?",
     "It is a draft plan for the urban core, reviewed on 10 November 2026. Reported ideas include green, heritage and natural "
     "corridors linking Al Ain Oasis, Al Jahili Fort, Al Ain Museum and the Grand Mosque, shaded pedestrian routes and urban farming."),
    ("Is the Al Ain Urban Plan 2040 final?",
     "No. The UPPC says the material reflects emerging directions and progress to date. It is not a final masterplan and not "
     "an announcement of approved projects."),
    ("Does the plan change my building permit requirements?",
     "Not at present. The published material sets no new approval step. Existing planning, building permit, Civil Defence and "
     "utility requirements continue to apply, so confirm the current position with Al Ain City Municipality."),
    ("Do I need heritage clearance for a site in Al Ain?",
     "The municipality's geophysical study process asks owners or project consultants for a letter from the Heritage Authority "
     "confirming the site is free of archaeological or heritage remains. Ask your consultant whether it applies to your site."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/infrastructure/hazza-bin-zayed-reviews-progress-on-al-ain-urban-plan-2040/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Hazza bin Zayed reviews progress on Al Ain Urban Plan 2040 (10 November 2026)</a></li>'
    '<li><a href="https://www.zawya.com/en/press-release/events-conferences/al-ains-future-to-2040-takes-centre-stage-in-uppcs-participation-at-livex-2026-1465197" rel="noopener" target="_blank">'
    'Urban Planning and Permits Centre: Al Ain\'s future to 2040 takes centre stage at LIVEX 2026 (via Zawya)</a></li>'
    '<li><a href="https://www.dmt.gov.ae/en/aam" rel="noopener" target="_blank">'
    'Department of Municipalities and Transport: Al Ain City Municipality services</a></li>'
    '<li><a href="https://www.dmt.gov.ae/en/aam/Al-Ain-Geophysical-Study/Steps-for-Approval" rel="noopener" target="_blank">'
    'Al Ain City Municipality: Al Ain Geophysical Study, steps for approval</a></li>'
    '</ul><p><em>Last updated: 18 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Al Ain Urban Plan 2040 checklist", CHECKLIST,
        cta_text="Talk to our team about preparing your Al Ain project for approval.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Al Ain Urban Plan 2040:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
