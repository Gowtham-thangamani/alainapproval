# General guidance; no fees, sizes or timelines beyond what the sources state, no promises. Facts from Khaleej Times on Al Ain's
# 30 new community parks and courts (17 Dec 2026, via MENAFN), the DMT minor works permit release (29 Aug 2025), the Abu Dhabi
# Media Office note on UPPC private housing changes (27 Nov 2026) and the DMT fencing and facade fines under Law No. 2 of 2012
# (Khaleej Times, 22 Mar 2025).
"""Article: padel court permit for villas and farmhouses in Al Ain - which approvals apply, the minor works route, lighting and fines."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-padel-court-permit-guide",
    "title": "Padel Court Permit Al Ain: Villa Guide | Al Ain Approval",
    "description": "Padel court permit in Al Ain: when a villa or farm court needs approval, the DMT minor works route, lighting, fencing fines and the steps to follow.",
    "headline_lines": ("Padel court permit in Al Ain:", "what villa owners need first."),
    "headline_plain": "Padel court permit in Al Ain: what villa and farm owners need before they build a private court",
    "lead": "Al Ain has just opened 30 new community parks with dozens of sports courts, and padel is everywhere. If you want a court at home, here is how a padel court permit works for an Al Ain villa or farm.",
    "excerpt": "Padel court permit in Al Ain explained: when a private court at a villa or farm needs approval, how the DMT minor works route fits, and what to check on lighting, fencing and neighbours.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-23", "read_minutes": 11,
    "hero_photo": "al-ain-padel-court-permit",
    "hero_alt": "Padel court permit Al Ain - outdoor padel court with glass walls, steel mesh fencing, floodlight poles and a blue playing surface",
    "card_photo": "al-ain-padel-court-permit",
    "card_alt": "Outdoor padel court with glass walls and floodlights representing a padel court permit in Al Ain",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do you need a padel court permit in Al Ain?", "illustration": "villa",
        "body": (
            "<p><strong>Short answer:</strong> In most cases, yes. A padel court is a concrete slab, a steel frame, glass "
            "walls, mesh fencing and usually floodlights. Those are building works. In Abu Dhabi emirate, including Al Ain, "
            "the Department of Municipalities and Transport (DMT) runs a fast route for minor works at villas and farmhouses. "
            "Confirm with Al Ain City Municipality whether your court fits it before you build.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>Treat a home padel court as construction, not furniture. Get approval before the slab is poured.</li>"
            "<li>DMT's minor works route covers items such as concrete and metal structures, shade structures and fences at "
            "villas and farmhouses.</li>"
            "<li>Whether a full court fits that route, or needs a wider building permit, is for the municipality to confirm.</li>"
            "<li>Floodlights add electrical work, and may need the power supply to be checked.</li>"
            "<li>Fencing or enclosing a property without a permit has been fined under Law No. 2 of 2012.</li>"
            "<li>Think about neighbours: light, noise and the view of a tall glass box over the boundary wall.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "Why it matters now", "eyebrow": "In the news",
        "headline": "Why are padel courts in focus in Al Ain?", "illustration": "urban-planning",
        "body": (
            "<p>On 17 December 2026, Khaleej Times reported that Al Ain City Municipality had opened 30 new community parks "
            "across 14 residential areas. Together they add 420,855 square metres of green space, 56 children's play areas "
            "and 36 sports courts for tennis, padel, basketball and beach sports. Hili has the most new parks, followed by "
            "Al Bateen and Al Foah.</p>"
            "<table><thead><tr>" + TH + "Item</th>" + TH + "Reported figure</th></tr></thead><tbody>"
            "<tr><td>New community parks</td><td>30</td></tr>"
            "<tr><td>Residential areas served</td><td>14</td></tr>"
            "<tr><td>Green space added</td><td>420,855 sq m</td></tr>"
            "<tr><td>Children's play areas</td><td>56</td></tr>"
            "<tr><td>Sports courts, including padel</td><td>36</td></tr>"
            "</tbody></table>"
            "<p>The same report noted that the city already had 279 parks, including 55 public parks and 224 "
            "pocket parks. Public courts close to home are good news for players. They also show how popular padel has "
            "become. Many families now want a court of their own, at the villa or on the farm.</p>"
            "<p>That is where approvals come in. A public court in a park is built by the municipality. A private court on "
            "your plot is your responsibility, and it has to be approved like any other structure.</p>"
        ),
    },
    {
        "id": "what-is-built", "toc": "What a court involves", "eyebrow": "The works",
        "headline": "What does building a padel court actually involve?", "illustration": "building",
        "body": (
            "<p>A padel court looks simple, but it combines several trades. Each one is a reason the authority will want to "
            "see drawings.</p>"
            "<table><thead><tr>" + TH + "Part</th>" + TH + "What it is</th>" + TH + "Why it matters</th></tr></thead><tbody>"
            "<tr><td>Base</td><td>A level concrete slab</td><td>Ground, drainage and levels</td></tr>"
            "<tr><td>Frame</td><td>Steel posts and beams</td><td>Wind load and fixings</td></tr>"
            "<tr><td>Walls</td><td>Glass panels and steel mesh</td><td>Safety glass and height</td></tr>"
            "<tr><td>Surface</td><td>Artificial turf or similar</td><td>Usually no approval issue</td></tr>"
            "<tr><td>Lighting</td><td>Floodlights on poles</td><td>Electrical load and glare</td></tr>"
            "<tr><td>Roof (optional)</td><td>A canopy over the court</td><td>A larger structure to approve</td></tr>"
            "</tbody></table>"
            "<p>A full-size court also takes a lot of space. Before you buy one, ask the supplier for the exact footprint, "
            "including the clear space players need around it, and check it against your plot. On many villa plots the court "
            "will not fit without pushing into setbacks or the garden you need for other uses.</p>"
        ),
    },
    {
        "id": "minor-works", "toc": "The minor works route", "eyebrow": "The rules",
        "headline": "Does the DMT minor works permit cover a padel court?", "illustration": "municipality",
        "body": (
            "<p>In August 2025, DMT announced a simpler permit process for minor construction work on residential villas, "
            "farmhouses, holiday homes and homes across Abu Dhabi emirate. Under it, contractors can secure approvals for "
            "minor works directly. The works it listed were:</p>"
            "<ul>"
            "<li>concrete and metal structures;</li>"
            "<li>extensions of up to 25 square metres;</li>"
            "<li>non-structural changes to a building's interior or exterior;</li>"
            "<li>routine upkeep and interior finishing;</li>"
            "<li>swimming pools, canopies and shade structures; and</li>"
            "<li>installing or modifying fences.</li>"
            "</ul>"
            "<p>A padel court is made of several of these items: a concrete base, a metal frame and fencing. The release did "
            "not name sports courts, so do not assume. Ask Al Ain City Municipality, through your contractor or consultant, "
            "whether your court can go through the minor works route or needs a fuller building permit. A court with a roof, "
            "a large canopy or a change to the main house is more likely to need the fuller route. Our "
            "<a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> explains that process.</p>"
            "<p>DMT is also updating its private housing rules. On 27 November 2026, the Abu Dhabi Media Office said the "
            "Urban Planning and Permits Centre had eased several villa regulations, including licensing for enclosed swimming "
            "pools and lightweight family gathering tents. Rules for outdoor features are changing, so check the current "
            "position when you apply.</p>"
        ),
    },
    {
        "id": "process", "toc": "How to get the permit", "eyebrow": "Step by step",
        "headline": "How do you get a padel court permit in Al Ain?", "illustration": "noc",
        "body": (
            "<p>Service names and document lists change, so confirm the current route with Al Ain City Municipality or on "
            "TAMM before you apply. The steps below are the order we recommend.</p>"
            "<ol>"
            "<li><strong>Check the plot.</strong> Find the site plan and the plot's setbacks and coverage limits. On a farm, "
            "check the farm's permitted uses first.</li>"
            "<li><strong>Check who else must agree.</strong> In a gated community, the master developer's rules may apply "
            "on top of the municipality's.</li>"
            "<li><strong>Choose the supplier and the location.</strong> Get the court's footprint, height and lighting layout "
            "in writing.</li>"
            "<li><strong>Prepare drawings.</strong> A site plan showing the court, distances to boundaries, the slab, the "
            "frame and fixings, and the lighting.</li>"
            "<li><strong>Use a licensed contractor.</strong> Under the minor works route, the contractor applies. For a fuller "
            "permit, a licensed consultant prepares and submits the application.</li>"
            "<li><strong>Plan the power.</strong> Floodlights add load. Our <a href=\"../aadc-noc-al-ain.html\">AADC NOC "
            "guide</a> explains when Al Ain Distribution Company needs to be involved.</li>"
            "<li><strong>Build to the approval.</strong> Keep the permit on site and do not change the size or position "
            "without telling the authority.</li>"
            "<li><strong>Close out.</strong> Keep the approval, drawings and supplier certificates with your property "
            "papers.</li>"
            "</ol>"
            "<p>If the court is part of a bigger project, such as an annex or a new garden layout, apply for everything "
            "together. Our <a href=\"../villa-permit-al-ain.html\">villa permit page</a> covers the wider route.</p>"
        ),
    },
    {
        "id": "lighting", "toc": "Lighting and neighbours", "eyebrow": "Good neighbours",
        "headline": "What about floodlights, noise and neighbours?", "illustration": "electricity-water",
        "body": (
            "<p>Most people play padel in the evening, after the heat of the day. That means lights, and that means "
            "neighbours.</p>"
            "<ul>"
            "<li><strong>Glare.</strong> Point floodlights down and into the court. Ask the supplier for fittings that limit "
            "light spill over the boundary.</li>"
            "<li><strong>Noise.</strong> The ball hitting glass is loud. Place the court away from the neighbour's bedrooms "
            "where you can.</li>"
            "<li><strong>Height.</strong> Glass walls and mesh rise above most boundary walls. A court tight against the "
            "boundary can block light and views next door.</li>"
            "<li><strong>Wiring.</strong> All outdoor electrical work should be done by a licensed electrical contractor, "
            "with proper earthing and protection for wet conditions.</li>"
            "</ul>"
            "<p>None of these points is a published rule we can quote. They are simply the issues that most often lead to "
            "complaints, and complaints lead to inspections. A short conversation with the neighbours before you build costs "
            "nothing.</p>"
        ),
    },
    {
        "id": "commercial", "toc": "Compounds and paid courts", "eyebrow": "Beyond the villa",
        "headline": "What if the court is for a compound or a paying club?", "illustration": "building-entrance",
        "body": (
            "<p>This guide is about a private court for a family. Two other cases come up often in Al Ain, and both are "
            "bigger steps.</p>"
            "<p><strong>A court shared by a residential compound.</strong> A court for all the residents of a compound is "
            "a communal facility. The compound owner, not one tenant, should apply. Expect the authority to look at access, "
            "parking, lighting and how the court fits the compound's approved layout.</p>"
            "<p><strong>A court rented out by the hour.</strong> Charging people to play turns the court into a business. "
            "That needs a trade licence for the activity, as well as the building approvals for the court and any changing "
            "rooms, toilets or seating. A public sports facility may also bring fire and life safety requirements that a "
            "private garden court does not. Our <a href=\"trade-license-renewal-guide-2026.html\">trade licence guide</a> "
            "covers the licence side.</p>"
            "<p>If you are unsure which case you are in, describe the plan to the municipality in writing and ask which "
            "approvals apply. It is far cheaper than rebuilding later.</p>"
        ),
    },
    {
        "id": "fines", "toc": "Fines", "eyebrow": "Penalties",
        "headline": "What happens if you build a court without approval?", "illustration": "civil-defense",
        "body": (
            "<p>We found no fine published specifically for private sports courts. But the parts of a court fall under rules "
            "that DMT enforces. In March 2025, Khaleej Times reported DMT fines under Law No. 2 of 2012 on the appearance of "
            "public spaces:</p>"
            "<table><thead><tr>" + TH + "Violation</th>" + TH + "Reported fines</th></tr></thead><tbody>"
            "<tr><td>Fencing, enclosing or covering a property without a permit</td><td>Dh3,000, then Dh5,000, then Dh10,000</td></tr>"
            "<tr><td>Changes or additions to building facades without a licence</td><td>Dh1,000, then Dh2,000, then Dh4,000</td></tr>"
            "</tbody></table>"
            "<p>A fine is not the only risk. Unapproved works can be ordered removed. They can also cause problems when you "
            "sell the villa, renew a tenancy or apply for a later permit, because the site no longer matches the approved "
            "drawings.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "villa",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>A villa in Al Muwaiji.</strong> The family wants an open-air court in the side garden. The plot has "
            "room, but the court would sit close to the neighbour's wall. The contractor moves it further from the wall, aims the "
            "floodlights inward and asks the municipality whether the minor works route applies before ordering the glass.</p>"
            "<p><strong>A farm outside the city.</strong> The owner wants a court and a shaded seating area. The farm's "
            "permitted uses are checked first. The court, the shade structure and the lighting are submitted together, with "
            "one electrical design for all of them.</p>"
            "<p><strong>A covered court.</strong> Another owner wants a roof over the court for summer play. A roof turns a "
            "court into a much larger structure. The consultant treats it as a building permit application with structural "
            "design, not a minor works request.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Buying the court first.</strong> Check the plot and the approval route before you pay a deposit.</li>"
            "<li><strong>Calling it temporary.</strong> A court bolted to a concrete slab is a permanent structure.</li>"
            "<li><strong>Ignoring setbacks.</strong> A court that crosses a setback line can be refused or ordered removed.</li>"
            "<li><strong>Forgetting the power.</strong> Floodlights on an old villa supply can trip circuits or overload "
            "cables.</li>"
            "<li><strong>Adding a roof later.</strong> A canopy added after approval is a new structure and needs its own "
            "check.</li>"
            "<li><strong>Using an unlicensed installer.</strong> Under the minor works route, it is the licensed contractor "
            "who applies.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should owners, tenants and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Villa and farm owners</strong> should treat the court like any other structure: plot check, drawings, "
            "approval, then build. Our <a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality "
            "approval</a> page explains the wider process.</p>"
            "<p><strong>Tenants</strong> should not build a court on a rented villa without the landlord's written consent. "
            "The landlord owns the plot and carries the permit risk.</p>"
            "<p><strong>Court suppliers and contractors</strong> should ask for the approval before they deliver glass. If "
            "you apply under the minor works route, keep the drawings and the approval on file.</p>"
            "<p><strong>Consultants</strong> should check the slab, the frame's fixings and the lighting load, and show the "
            "court on a measured site plan. Our <a href=\"../villa-design.html\">villa design</a> team works this way. The "
            "<a href=\"abu-dhabi-circular-9-2026-al-ain-construction.html\">Circular No. 9 guide</a> explains the reporting "
            "duties now shared by consultants and contractors on larger works.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>A court, a canopy and new lighting are easier to approve when they are designed together. Our parent firm, "
            "<a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; Partners Engineering Consultancy "
            "in Abu Dhabi</a>, provides architectural, structural and MEP design, authority submissions and site supervision. It has "
            "delivered more than 2,500 projects in over 15 countries. For help with choosing a consultant, see "
            "<a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">Das And Partners: engineering consultants in "
            "Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Site plan, setbacks and coverage limits checked",
    "Master developer or farm rules checked",
    "Court footprint, height and lighting layout from the supplier",
    "Drawings of slab, frame, fixings and lighting",
    "Approval route confirmed: minor works or building permit",
    "Licensed contractor (and consultant if needed) appointed",
    "Power supply checked for floodlights",
    "Neighbours told; lights aimed into the court",
    "Approval issued before the slab is poured",
]

FAQ = [
    ("Do I need a permit for a padel court at my villa in Al Ain?",
     "In most cases, yes. A court combines a concrete slab, a steel frame, fencing and lighting, which are building works. "
     "Confirm the route with Al Ain City Municipality or TAMM before you build."),
    ("Can a padel court go through the DMT minor works permit?",
     "Possibly. DMT's minor works route covers items such as concrete and metal structures, shade structures and fences at "
     "villas and farmhouses. It does not name sports courts, so ask the municipality whether your court qualifies."),
    ("Who applies for a minor works permit in Abu Dhabi?",
     "Under the process DMT announced in August 2025, contractors can secure approvals for minor works directly. For larger "
     "works, a licensed consultant prepares and submits a building permit application."),
    ("Can I build a padel court on my farm in Al Ain?",
     "Farmhouses are included in DMT's minor works process, but a farm's permitted uses come first. Check what the farm may "
     "be used for, then apply for the court, any shade and the lighting together."),
    ("What is the fine for fencing a property without a permit in Abu Dhabi?",
     "Khaleej Times reported DMT fines under Law No. 2 of 2012 of Dh3,000 for a first offence, Dh5,000 for a second and "
     "Dh10,000 for later offences for fencing, enclosing or covering properties without a permit."),
    ("Can a tenant build a padel court at a rented villa?",
     "Only with the landlord's written consent, and the approval should be in the owner's name. The landlord owns the plot "
     "and carries the risk of unapproved works."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.dmt.gov.ae/en/Media-Centre/News/DMT-Unveils-Streamlined-Permit-Process-for-Minor-Works" rel="noopener" target="_blank">'
    'Department of Municipalities and Transport: streamlined permit process for minor works (29 August 2025)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/infrastructure/urban-planning-and-permits-centre-advances-family-centred-urban-planning-through-15-initiatives-and-projects/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Urban Planning and Permits Centre advances family-centred urban planning (27 November 2026)</a></li>'
    '<li><a href="https://menafn.com/1112134488/Al-Ain-Opens-30-New-Neighbourhood-Parks-With-Padel-Courts-Play-Areas" rel="noopener" target="_blank">'
    'Khaleej Times via MENAFN: Al Ain opens 30 new neighbourhood parks with padel courts and play areas (17 December 2026)</a></li>'
    '<li><a href="https://www.khaleejtimes.com/uae/abu-dhabi-building-modifications-fine" rel="noopener" target="_blank">'
    'Khaleej Times: fines for unlicensed building facade changes and unpermitted fencing (22 March 2025)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm the current rules with Al Ain City Municipality or '
    'TAMM before you build a court.</p>'
    '<p><em>Last updated: 23 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Padel court permit checklist", CHECKLIST,
        cta_text="Talk to our team about permits for courts, shade structures and garden works at your Al Ain villa or farm.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="villa",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Padel court permit:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
