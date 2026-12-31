# General guidance; no fees, heights, distances or timelines beyond what the sources state, no promises. Facts from the
# GCAA Civil Aviation Regulations Part VIII Subpart 3 (Issue 03, applicable 8 Nov 2020: CAR 3.1, 3.60-3.67), the Abu Dhabi
# Media Office release on the renaming of Al Ain International Airport (11 Oct 2026), The National on the same (11 Oct 2026),
# Khaleej Times on Air Arabia Group's Tahnoun flights (6 Dec 2026) and Gulf News on New Year's Eve 2027 shows (18 Dec 2026).
"""Article: aviation NOC in Al Ain - building height clearance near Tahnoun International Airport, cranes, lights and lasers."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-aviation-noc-guide",
    "title": "Aviation NOC Al Ain: Building Height Guide | Al Ain Approval",
    "description": "Aviation NOC in Al Ain: when buildings, masts and cranes near Tahnoun International Airport need clearance, and GCAA rules for lasers and fireworks.",
    "headline_lines": ("Aviation NOC in Al Ain:", "height clearance near Tahnoun airport."),
    "headline_plain": "Aviation NOC in Al Ain: when buildings, cranes, lights and lasers near Tahnoun International Airport need clearance",
    "lead": "Al Ain's airport has a new name, new airlines and more flights. For anyone planning a tall building, a mast, a crane or a light show in the region, that makes airspace a planning matter. Here is who approves what, and how to plan for it.",
    "excerpt": "Aviation NOC in Al Ain explained: which structures and activities can affect airspace, who approves them in Abu Dhabi, cranes, lasers and fireworks, and the steps for owners and contractors.",
    "category": "Guides", "category_slug": "guides",
    "date": "2026-12-31", "read_minutes": 11,
    "hero_photo": "al-ain-aviation-noc",
    "hero_alt": "Aviation NOC Al Ain - a tower crane silhouetted at dusk as a passenger aircraft passes overhead on its approach",
    "card_photo": "al-ain-aviation-noc",
    "card_alt": "Tower crane and passing aircraft at dusk representing an aviation NOC for building height in Al Ain",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "When do you need an aviation NOC in Al Ain?", "illustration": "noc",
        "body": (
            "<p><strong>Short answer:</strong> You need an <strong>aviation NOC in Al Ain</strong> when a building, mast, "
            "crane or other structure could be a hazard to aircraft. The UAE General Civil Aviation Authority (GCAA) rules "
            "say that, in the Emirate of Abu Dhabi, approval of such structures rests with Abu Dhabi Airports Company (ADAC). "
            "Lasers, searchlights and fireworks need GCAA approval. Ask before design is fixed.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>Al Ain International Airport was renamed Tahnoun International Airport on 11 October 2026.</li>"
            "<li>Air Arabia Group started flights there on 2 December 2026, adding routes to Pakistan and Egypt.</li>"
            "<li>GCAA rules cover any structure that could be a hazard in airspace, not only towers.</li>"
            "<li>In Abu Dhabi, structure approvals are vested in ADAC, the operator known today as Abu Dhabi Airports.</li>"
            "<li>Lights, lasers and pyrotechnic shows go through the GCAA e-service \"Activities affecting airspace\".</li>"
            "<li>That e-service needs the application at least 5 working days before use. Sky lanterns are banned.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "Why now", "eyebrow": "In the news",
        "headline": "Why is airspace clearance in focus in Al Ain now?", "illustration": "municipality",
        "body": (
            "<p>Two pieces of news this autumn put Al Ain's airport back in the spotlight. On 11 October 2026, the Abu Dhabi "
            "Media Office announced that the UAE President had directed the renaming of Al Ain International Airport as "
            "Tahnoun International Airport, in honour of the late Sheikh Tahnoun bin Mohammed Al Nahyan. The new name took "
            "effect the same day.</p>"
            "<p>Then, on 2 December 2026, Air Arabia Group began flying from the airport. Khaleej Times reported on 6 "
            "December that Fly Jinnah runs four weekly flights to Islamabad and Lahore and Air Arabia Egypt runs two weekly "
            "flights to Cairo. The airport has served the region since 1994, handles more than 120,000 passengers a year and "
            "operates around the clock. Abu Dhabi Airports expects it to close 2026 with about 10% more passengers than in "
            "2025, and its chief executive spoke of growing the route network further.</p>"
            "<p>Tonight, the emirate also welcomes 2027 with large shows. Gulf News reported on 18 December that the Sheikh "
            "Zayed Festival at Al Wathba plans a 70-minute fireworks display and a 7,000-drone show. Shows like these sit "
            "under the same aviation rules as smaller events in Al Ain.</p>"
            "<p>More flights, a growing city and a busy events calendar all point the same way. If you plan to build tall, "
            "lift high or light up the sky in the region, aviation clearance belongs on your approvals list.</p>"
        ),
    },
    {
        "id": "rules", "toc": "The GCAA rules", "eyebrow": "The rules",
        "headline": "What do the GCAA rules say about structures and airspace?", "illustration": "noc",
        "body": (
            "<p>The rules sit in the GCAA's Civil Aviation Regulations (CARs), Part VIII, Subpart 3. The version published on "
            "the GCAA website is Issue 03, applicable since 8 November 2020. Section 6 of that subpart covers objects and "
            "activities affecting airspace.</p>"
            "<p>It sets rules for anyone in the UAE who plans to construct or alter a structure that could be a hazard in "
            "airspace, or to use an object or run an activity that could be one. Three points matter most for Al Ain:</p>"
            "<ul>"
            "<li><strong>Structures:</strong> a person proposing to construct or alter a structure must get approval in line "
            "with CAR Part IX, the aerodromes regulation.</li>"
            "<li><strong>Who approves in Abu Dhabi:</strong> in most emirates this is the local civil aviation authority. In "
            "the Emirate of Abu Dhabi, the regulation says responsibility is vested in Abu Dhabi Airports Company (ADAC). "
            "Al Ain is part of the emirate, so the same applies.</li>"
            "<li><strong>Lights, lasers and shows:</strong> these go to the GCAA itself, through its online \"Activities "
            "affecting airspace\" service, with the fee set by the GCAA Board.</li>"
            "</ul>"
            "<p>The regulation does not publish a single height or distance trigger for structures. Whether your project "
            "needs clearance depends on where it is and how high it reaches, so ask early rather than guess.</p>"
        ),
    },
    {
        "id": "who", "toc": "Who approves what", "eyebrow": "Who approves what",
        "headline": "Who approves which activities in Al Ain?", "illustration": "municipality",
        "body": (
            "<p>The table summarises the routes set out in CAR Part VIII, Subpart 3.</p>"
            "<table><thead><tr>" + TH + "Activity</th>" + TH + "Approval route</th></tr></thead><tbody>"
            "<tr><td>New or altered building, mast or other structure</td><td>Abu Dhabi Airports Company (ADAC), under CAR Part IX</td></tr>"
            "<tr><td>Structure discharging fast efflux (for example, a stack)</td><td>GCAA e-service, in the cases set out in CAR 3.63</td></tr>"
            "<tr><td>Lights such as sky trackers, and lasers</td><td>GCAA e-service \"Activities affecting airspace\"</td></tr>"
            "<tr><td>Pyrotechnic display firing projectiles</td><td>GCAA e-service \"Activities affecting airspace\"</td></tr>"
            "<tr><td>Sky lanterns</td><td>Not allowed anywhere in the UAE</td></tr>"
            "</tbody></table>"
            "<p>For efflux, the regulation is precise. GCAA approval is needed when a structure discharges efflux faster than "
            "4.3 metres per second through an aerodrome's obstacle limitation surface, or higher than 60 metres above ground "
            "level. Think of exhaust stacks, cooling towers and generator flues.</p>"
            "<p>The GCAA guidance also lists other objects and activities that can affect airspace. They include balloons, "
            "model aircraft, kites, rockets, pyrotechnic displays, lasers and searchlights, blasting, and parasailing. Aerial "
            "photography and survey are listed too, where special use airspace is needed.</p>"
        ),
    },
    {
        "id": "surfaces", "toc": "Obstacle surfaces", "eyebrow": "How height is judged",
        "headline": "What is an obstacle limitation surface?", "illustration": "urban-planning",
        "body": (
            "<p>Every certified aerodrome is protected by a set of imaginary surfaces in the sky around its runways. They are "
            "called obstacle limitation surfaces. They slope up and out from the runway, along the approach and take-off "
            "paths and around the airfield. Anything that would poke through them may be treated as an obstacle.</p>"
            "<p>The CAR uses this idea directly. Its efflux rule refers to discharge \"through an obstacle limitation surface "
            "of an aerodrome\". Building approvals under CAR Part IX use the same thinking.</p>"
            "<p>In practice, three things decide whether a structure is a concern:</p>"
            "<ul>"
            "<li><strong>Location:</strong> how close the plot is to the runway and its approach and departure paths.</li>"
            "<li><strong>Height:</strong> the highest point, including rooftop plant, antennas, lightning rods and parapets.</li>"
            "<li><strong>Ground level:</strong> a plot on higher ground starts closer to the surfaces than one on low ground.</li>"
            "</ul>"
            "<p>The exact shape of the surfaces depends on the runway and the procedures that the airport uses. We do not "
            "publish figures here. Ask Abu Dhabi Airports for the limits that apply to your plot.</p>"
        ),
    },
    {
        "id": "cranes", "toc": "Cranes", "eyebrow": "During construction",
        "headline": "Do tower cranes in Al Ain need aviation clearance?", "illustration": "structural-evaluation",
        "body": (
            "<p>Often, yes. A crane is a structure while it stands, and it is usually taller than the building it serves. "
            "A project can clear the permanent height and still need a separate check for the crane.</p>"
            "<p>Points to plan for:</p>"
            "<ul>"
            "<li><strong>Crane height:</strong> use the highest point of the crane, including the jib in its raised position.</li>"
            "<li><strong>Crane position:</strong> give the coordinates of each crane base, not only the plot.</li>"
            "<li><strong>Mobile cranes:</strong> a large mobile crane for a single heavy lift can reach above a tower crane.</li>"
            "<li><strong>Lighting and marking:</strong> expect conditions on obstacle lights or markings; ask what applies.</li>"
            "<li><strong>Changes:</strong> raising a crane later, or adding a second one, may need a fresh check.</li>"
            "</ul>"
            "<p>Treat crane clearance as part of the logistics plan, alongside traffic and road permits. Our "
            "<a href=\"../itc-traffic-approval-al-ain.html\">ITC traffic approval in Al Ain</a> page covers the road side "
            "of site logistics.</p>"
        ),
    },
    {
        "id": "projects", "toc": "Who should check", "eyebrow": "Who should check",
        "headline": "Which Al Ain projects should check for an aviation NOC?", "illustration": "building",
        "body": (
            "<p>Any project close to Tahnoun International Airport, or under its flight paths, should check. So should tall "
            "projects anywhere in the region. Common cases:</p>"
            "<table><thead><tr>" + TH + "Project type</th>" + TH + "Why it can matter</th></tr></thead><tbody>"
            "<tr><td>Mid-rise and high-rise buildings</td><td>Height plus rooftop plant and antennas</td></tr>"
            "<tr><td>Telecom masts and towers</td><td>Tall, thin and often on open land</td></tr>"
            "<tr><td>Factories and plant</td><td>Stacks and fast efflux</td></tr>"
            "<tr><td>Hotels, venues and resorts</td><td>Searchlights, lasers and fireworks at events</td></tr>"
            "<tr><td>Any site with large cranes</td><td>Temporary height above the finished building</td></tr>"
            "</tbody></table>"
            "<p>Low villas in established areas usually raise no aviation question. Even so, a villa owner who plans a tall "
            "antenna, a large tethered balloon for a party or fireworks should check the rules first.</p>"
            "<p>Al Ain is growing. Our <a href=\"al-ain-urban-plan-2040-guide.html\">Al Ain Urban Plan 2040 guide</a> explains "
            "where the city expects new homes and jobs, and some of that growth will sit near the airport and its roads.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Steps", "eyebrow": "Step by step",
        "headline": "How should an owner plan for aviation clearance?", "illustration": "noc",
        "body": (
            "<p>The order below is our recommendation, not an official procedure. Confirm the current route with Abu Dhabi "
            "Airports, the GCAA and Al Ain City Municipality.</p>"
            "<ol>"
            "<li><strong>Locate the plot.</strong> Note its distance and direction from the airport and its flight paths.</li>"
            "<li><strong>Get survey data.</strong> Use surveyed coordinates and ground levels, not map estimates.</li>"
            "<li><strong>Find the highest point.</strong> Include plant, antennas, lightning rods, signs and cranes.</li>"
            "<li><strong>Ask early.</strong> Ask Abu Dhabi Airports whether the plot sits under any limits.</li>"
            "<li><strong>Design to the answer.</strong> Fix heights, roof plant and stacks around any limit.</li>"
            "<li><strong>Apply for the structure approval.</strong> Follow Abu Dhabi Airports' current process.</li>"
            "<li><strong>Feed it into the permit.</strong> Keep the aviation letter with your building permit file.</li>"
            "<li><strong>Plan the cranes.</strong> Clear crane heights and positions before they go up.</li>"
            "<li><strong>Book event approvals.</strong> Apply to the GCAA for lights, lasers or fireworks in good time.</li>"
            "<li><strong>Keep records.</strong> File every approval, condition and change with the project.</li>"
            "</ol>"
            "<p>Our <a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> and "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a> page explain the "
            "permit route that external approvals like this one feed into.</p>"
        ),
    },
    {
        "id": "events", "toc": "Lights and fireworks", "eyebrow": "Events",
        "headline": "What approvals do lasers, searchlights and fireworks need?", "illustration": "civil-defense",
        "body": (
            "<p>Under CAR 3.63 to 3.67, three event activities need GCAA approval through the \"Activities affecting "
            "airspace\" e-service:</p>"
            "<ul>"
            "<li>operating a light, such as a sky tracker, or a laser;</li>"
            "<li>a pyrotechnic display that fires or launches any projectile; and</li>"
            "<li>using a weapon that fires or launches a projectile.</li>"
            "</ul>"
            "<p>The application is made on the GCAA website with the fee set by the GCAA Board. It must be submitted at least "
            "5 working days before the planned date. The rule allows an exception only for emergencies involving essential "
            "public services, public health or public safety.</p>"
            "<p>Sky lanterns are prohibited in the UAE. The regulation explains that they can be sucked into engines, land on "
            "airfields as debris and start fires.</p>"
            "<p>Aviation approval is only one part of an event. Fireworks, stages and temporary structures also need the "
            "event, municipal and civil defence approvals that apply. Our "
            "<a href=\"../adcd-approval-al-ain.html\">Abu Dhabi Civil Defence approval</a> page covers the fire safety side.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "municipality",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>A hotel near the airport road.</strong> The developer plans a mid-rise hotel with rooftop plant and a "
            "sign. Before concept design is fixed, the consultant asks Abu Dhabi Airports whether the plot sits under any "
            "height limit, then designs the roof, plant screens and sign to fit the answer.</p>"
            "<p><strong>A telecom mast on a farm.</strong> The operator wants a tall mast on open land. The team surveys "
            "the exact position and ground level, then applies for structure approval before ordering steel.</p>"
            "<p><strong>A factory with a stack.</strong> The process engineer checks the efflux speed and stack height "
            "against CAR 3.63. If either trigger is met, the GCAA application goes in alongside the building approvals.</p>"
            "<p><strong>A resort's New Year laser show.</strong> The organiser applies to the GCAA well over 5 working days "
            "ahead and books the civil defence and event approvals at the same time.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Measuring to the roof slab.</strong> Plant, antennas and lightning rods add height.</li>"
            "<li><strong>Forgetting the crane.</strong> The crane is usually the tallest thing on site.</li>"
            "<li><strong>Using map coordinates.</strong> Clearance work needs surveyed positions and levels.</li>"
            "<li><strong>Asking after design.</strong> A late height limit can mean losing floors.</li>"
            "<li><strong>Last-minute event approvals.</strong> The GCAA needs at least 5 working days.</li>"
            "<li><strong>Sky lanterns at a party.</strong> They are banned in the UAE.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should owners, designers and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Owners and developers</strong> should check aviation limits before buying land for a tall project, "
            "and treat any limit as part of the feasibility study.</p>"
            "<p><strong>Designers</strong> should fix the highest point of the building early and keep it under control as "
            "services, signs and antennas are added.</p>"
            "<p><strong>Contractors</strong> should include crane heights and positions in the logistics plan and get them "
            "cleared before erection. <strong>Event organisers</strong> should book GCAA approvals for lights, lasers and "
            "fireworks well before the date.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Tall buildings near an airport need careful massing, rooftop planning and a clear construction logistics "
            "plan. Our parent firm, <a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS "
            "&amp; Partners Engineering Consultancy in Abu Dhabi</a>, provides architectural, structural and MEP design, "
            "authority submissions and site supervision. It has delivered more than 2,500 projects in over 15 countries. "
            "For help with choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">"
            "Das And Partners: engineering consultants in Abu Dhabi</a>. Our own "
            "<a href=\"../building-design.html\">building design</a> page sets out what we cover in Al Ain.</p>"
        ),
    },
]

CHECKLIST = [
    "Plot located against the airport and its flight paths",
    "Surveyed coordinates and ground levels obtained",
    "Highest point fixed, including plant, antennas and signs",
    "Abu Dhabi Airports asked about height limits",
    "Design fitted to any limit",
    "Structure approval applied for",
    "Aviation letter kept with the permit file",
    "Crane heights and positions cleared",
    "GCAA approval booked for lights, lasers or fireworks",
    "Approvals and conditions filed",
]

FAQ = [
    ("Who issues an aviation NOC for buildings in Al Ain?",
     "Under the GCAA's CAR Part VIII, Subpart 3, approval of the construction or alteration of structures in the Emirate "
     "of Abu Dhabi, which includes Al Ain, is vested in Abu Dhabi Airports Company (ADAC). Confirm the current process with "
     "Abu Dhabi Airports."),
    ("Is there a fixed height that triggers aviation clearance?",
     "The GCAA regulation does not publish one height or distance trigger for structures. It depends on where the plot is "
     "relative to the airport's obstacle limitation surfaces and how high the structure reaches, so ask early."),
    ("Does a tower crane need aviation clearance?",
     "A crane is a structure while it stands and is often taller than the building. Near the airport or for tall projects, "
     "include crane heights and positions in your aviation enquiry and clear them before erection."),
    ("Do laser shows and fireworks in Al Ain need approval?",
     "Yes. Lights such as sky trackers, lasers and pyrotechnic displays that fire projectiles need GCAA approval through its "
     "\"Activities affecting airspace\" e-service, at least 5 working days before the date."),
    ("Are sky lanterns allowed in the UAE?",
     "No. CAR 3.66 prohibits sky lanterns in the UAE because they can be ingested by engines, land on airfields as debris "
     "and start fires."),
    ("What is the new name of Al Ain airport?",
     "Al Ain International Airport was renamed Tahnoun International Airport on 11 October 2026, on the direction of the "
     "UAE President. Its airport code remains AAN."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.gcaa.gov.ae/en/epublication/EPublications/Civil%20Aviation%20Regulations%20(CARs)/CAR%20VIII%20-%20AIR%20NAVIGATION%20SERVICES%20REGULATIONS/CAR-AAA%20-%20ACTIVITIES%20AFFECTING%20AIRSPACE%20-%20ISSUE%2003.pdf" rel="noopener" target="_blank">'
    'General Civil Aviation Authority: CAR Part VIII, Subpart 3, Issue 03, including Section 6 on objects and activities affecting airspace (applicable 8 November 2020)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/government-affairs/uae-president-directs-renaming-al-ain-international-airport-to-tahnoun-international-airport/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: UAE President directs renaming Al Ain International Airport to Tahnoun International Airport (11 October 2026)</a></li>'
    '<li><a href="https://www.thenationalnews.com/news/uae/2026/10/11/president-sheikh-mohamed-orders-renaming-of-al-ain-airport-to-tahnoun-international-airport/" rel="noopener" target="_blank">'
    'The National: Al Ain Airport renamed as Tahnoun International Airport (11 October 2026)</a></li>'
    '<li><a href="https://www.khaleejtimes.com/business/new-flights-from-al-ain-to-islamabad-lahore-and-cairo-take-off-from-tahnoun-airport" rel="noopener" target="_blank">'
    'Khaleej Times: New flights from Al Ain to Islamabad, Lahore and Cairo take off from Tahnoun airport (6 December 2026)</a></li>'
    '<li><a href="https://gulfnews.com/uae/dubai/new-years-eve-2027-in-uae-fireworks-drone-and-laser-shows-in-dubai-abu-dhabi-sharjah-and-ras-al-khaimah-1.500788415" rel="noopener" target="_blank">'
    'Gulf News: New Year\'s Eve 2027 in UAE: fireworks, drone and laser shows (updated 18 December 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm whether your plot, structure, crane or event '
    'needs aviation approval, and the current process, with Abu Dhabi Airports, the GCAA and Al Ain City Municipality '
    'before you design, build or book.</p>'
    '<p><em>Last updated: 31 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Aviation NOC checklist", CHECKLIST,
        cta_text="Talk to our team about designing, permitting and building tall projects near Tahnoun International Airport.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="building",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Aviation NOC:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
