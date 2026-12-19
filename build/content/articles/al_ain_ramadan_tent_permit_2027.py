# General guidance; no fees beyond what the authority states, no durations beyond the authority's wording, no guarantees. Facts from the
# Al Ain City Municipality news item on the DMT website, the DMT Abu Dhabi tent guidance reported by Gulf News (16 Feb 2026) and Gulf Today
# (20 Jan 2026), and UAE astronomers' Ramadan 2027 forecast reported by Gulf News.
"""Article: Al Ain Ramadan tent permit 2027 - how owners and charities get a permit through TAMM."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-ramadan-tent-permit-2027-guide",
    "title": "Al Ain Ramadan Tent Permit 2027: Guide | Al Ain Approval",
    "description": "Al Ain Ramadan tent permit 2027: tent types, size limits, approvals and TAMM steps for villa owners and charities, with the mistakes to avoid.",
    "headline_lines": ("Al Ain Ramadan tent permit 2027:", "how to apply."),
    "headline_plain": "Al Ain Ramadan tent permit 2027: how villa owners and charities apply through TAMM",
    "lead": "Ramadan 2027 is expected to begin around 8 February. Here is how an Al Ain Ramadan tent permit works, what size and placement rules applied, and how to prepare early.",
    "excerpt": "Al Ain Ramadan tent permit 2027: the tent types, size and placement limits, the approvals involved and a step-by-step plan for villa owners and charities.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-19", "read_minutes": 11,
    "hero_photo": "al-ain-ramadan-tent-permit-2027",
    "hero_alt": "Al Ain Ramadan tent permit 2027 - inside a traditional Arabic tent with hanging lanterns and low seating",
    "card_photo": "al-ain-ramadan-tent-permit-2027",
    "card_alt": "Traditional Arabic tent representing an Al Ain Ramadan tent permit",
})

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do you need a permit for a Ramadan tent in Al Ain?", "illustration": "municipality",
        "body": (
            "<p><strong>Yes.</strong> Al Ain City Municipality, part of the Department of Municipalities and Transport (DMT), "
            "issues Ramadan tent permits through the TAMM platform. The municipality has described a temporary tent outside the "
            "plot boundary and a charitable tent installed by a company. Ramadan 2027 is expected to start around 8 February, so "
            "apply early and confirm the 2027 rules.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>Two permit types were described: a temporary tent outside a residential plot and a charitable tent.</li>"
            "<li>The municipality said all Ramadan tent services were free for all categories.</li>"
            "<li>A temporary tent outside the plot was limited to one tent per plot, 60 square metres and 4.5 metres in height.</li>"
            "<li>Cooking equipment, charcoal, loudspeakers and any selling or promotion were not allowed.</li>"
            "<li>Other bodies, such as Civil Defence and the distribution company, may need to approve depending on the location.</li>"
            "</ul>"
        ),
    },
    {
        "id": "timing", "toc": "Ramadan 2027 timing", "eyebrow": "Timing",
        "headline": "When does Ramadan 2027 start, and when should you apply?", "illustration": "urban-planning",
        "body": (
            "<p>UAE astronomers have said Ramadan 2027 is expected to begin on Monday, 8 February 2027, as reported by Gulf News. "
            "The crescent would be sought on the evening of 6 or 7 February, so the official start depends on moon sighting. Eid Al "
            "Fitr is expected on 9 or 10 March. These are astronomical forecasts, not announcements.</p>"
            "<p>We have not seen an announced opening date for 2027 tent applications. The last guidance we found for Abu Dhabi "
            "emirate was published in January and February 2026, ahead of Ramadan 2026. A sensible plan is to prepare in "
            "December and January, then apply as soon as the municipality opens the service.</p>"
            "<ul>"
            "<li><strong>December:</strong> decide whether you need a tent, who will install it and where it will stand.</li>"
            "<li><strong>January:</strong> check the municipality's announcement, collect any documents and sketch the location.</li>"
            "<li><strong>Before Ramadan:</strong> apply, wait for approval and arrange installation only after you have it.</li>"
            "</ul>"
            "<p>Availability is not the same every year. Abu Dhabi suspended Ramadan tent permits in 2021, so never assume a service "
            "will run unchanged.</p>"
        ),
    },
    {
        "id": "types", "toc": "Permit types", "eyebrow": "Permit types",
        "headline": "Which Ramadan tent permits does Al Ain City Municipality offer?", "illustration": "noc",
        "body": (
            "<p>According to the municipality's announcement on the DMT website, permits are issued through TAMM. The page was "
            "first published in March 2024 and shows a footer update in July 2026, so treat it as the latest published description "
            "and check for a 2027 update.</p>"
            "<table><thead><tr><th>Permit</th><th>Who it is for</th><th>What was said</th></tr></thead><tbody>"
            "<tr><td>Temporary Ramadan tent outside the residential plot</td><td>Plot owners</td><td>Available for immediate setup</td></tr>"
            "<tr><td>Charitable Ramadan tent</td><td>Charities and organisers, through tent installation companies</td>"
            "<td>Issued within one working day after site approval</td></tr>"
            "</tbody></table>"
            "<p>The municipality also stated that all Ramadan tent services were free for all categories. Installation, rental and "
            "decoration costs charged by a contractor are separate, so agree them in writing.</p>"
            "<p>If you are unsure which category fits, ask before you apply. A tent that serves the public, offers food to many "
            "people or sits on a plot other than a private residence is a different case from a family majlis tent.</p>"
        ),
    },
    {
        "id": "rules", "toc": "Size and placement rules", "eyebrow": "The rules",
        "headline": "What size and placement rules apply to a tent outside the plot?", "illustration": "building",
        "body": (
            "<p>The municipality listed specific conditions for a temporary tent outside the plot. The table also shows what the "
            "Abu Dhabi DMT guidance for 2026 added, so you can see where the details differ.</p>"
            "<table><thead><tr><th>Topic</th><th>Al Ain City Municipality</th><th>Abu Dhabi DMT guidance, 2026</th></tr></thead><tbody>"
            "<tr><td>Number of tents</td><td>One tent per plot</td><td>One tent per villa or house</td></tr>"
            "<tr><td>Maximum area</td><td>60 square metres</td><td>60 square metres</td></tr>"
            "<tr><td>Maximum height</td><td>4.5 metres</td><td>4.5 metres in one report and 5 metres in another</td></tr>"
            "<tr><td>Materials</td><td>Wool, traditional Arabic tents, tarpaulin</td><td>Wool, bayt al-sha&rsquo;r materials, tarpaulin or similar</td></tr>"
            "<tr><td>Location</td><td>Between the plot and the pavement, without affecting traffic, pedestrians or services</td>"
            "<td>In front of the owner's residence, between the plot boundary and the pavement; no excavation</td></tr>"
            "<tr><td>Utilities</td><td>Not stated</td><td>Not over manholes, fire hydrants or other visible service structures</td></tr>"
            "</tbody></table>"
            "<p>The two reports of the Abu Dhabi guidance disagree on the height limit. Use the Al Ain figure of 4.5 metres unless "
            "the municipality tells you otherwise, and confirm it when you apply.</p>"
            "<p>Practical tips: measure the space between your boundary wall and the pavement before you order a tent. A tent that "
            "fits on paper may not fit once you allow for trees, lamp posts and drainage covers.</p>"
        ),
    },
    {
        "id": "prohibited", "toc": "What is not allowed", "eyebrow": "Prohibitions",
        "headline": "What is not allowed inside or around a Ramadan tent?", "illustration": "civil-defense",
        "body": (
            "<p>The general requirements apply to all tent types. They matter because a breach can lead to the permit being "
            "withdrawn and the tent being removed.</p>"
            "<ul>"
            "<li><strong>No cooking equipment or charcoal</strong> inside the tent.</li>"
            "<li><strong>No selling, buying, renting or promotion</strong>, and no lectures or lessons, without the necessary approvals.</li>"
            "<li><strong>No loudspeakers</strong> inside or outside the tent.</li>"
            "<li><strong>No obstruction</strong> of traffic, pedestrian paths or other services.</li>"
            "<li><strong>Compliance with safety and security rules</strong> at all times.</li>"
            "</ul>"
            "<p>Where food is served, prepare it elsewhere and bring it in. Our guide to "
            "<a href=\"../adcd-approval-al-ain.html\">Civil Defence (ADCD) approval in Al Ain</a> explains the fire-safety "
            "thinking behind restrictions like the ban on charcoal.</p>"
        ),
    },
    {
        "id": "approvals", "toc": "Other approvals", "eyebrow": "Other approvals",
        "headline": "Which other approvals may be involved?", "illustration": "noc",
        "body": (
            "<p>The municipality said that, depending on the location, approvals may be needed from:</p>"
            "<ul>"
            "<li>the General Directorate of Civil Defence;</li>"
            "<li>Al Ain Distribution Company;</li>"
            "<li>the General Authority of Islamic Affairs and Endowments;</li>"
            "<li>the Traffic and Patrols Department; and</li>"
            "<li>the Integrated Transport Centre (ITC) of Abu Dhabi.</li>"
            "</ul>"
            "<p>A tent beside a quiet residential street may need few of these. A tent near a junction, a mosque, an overhead "
            "line or a busy road may need more. If you hire an installation company, ask which approvals it handles and get the "
            "answer in writing.</p>"
            "<p>For power and cable questions, see our guide to <a href=\"../aadc-noc-al-ain.html\">Al Ain Distribution Company NOCs</a>. "
            "For road and traffic questions, see <a href=\"../itc-traffic-approval-al-ain.html\">ITC and traffic approval in Al Ain</a>.</p>"
        ),
    },
    {
        "id": "steps", "toc": "How to apply", "eyebrow": "Step by step",
        "headline": "How do you apply for an Al Ain Ramadan tent permit, step by step?", "illustration": "urban-planning",
        "body": (
            "<p>This route is our recommended good practice, based on the municipality's description and the Abu Dhabi guidance. "
            "Confirm each step on TAMM, because procedures can change between years.</p>"
            "<ol>"
            "<li><strong>Check the announcement.</strong> Look for the 2027 Ramadan tent service on TAMM and the DMT website.</li>"
            "<li><strong>Choose the permit type.</strong> Decide between a temporary tent outside your plot and a charitable tent.</li>"
            "<li><strong>Measure the space.</strong> Sketch the plot boundary, pavement, trees, poles and covers. Keep within 60 square metres and 4.5 metres.</li>"
            "<li><strong>Choose materials.</strong> Use wool, traditional Arabic tent material or tarpaulin.</li>"
            "<li><strong>Log in with your UAE Digital ID.</strong> The Abu Dhabi guidance describes logging in with a digital ID, submitting the application and receiving approval.</li>"
            "<li><strong>Submit the application.</strong> The Abu Dhabi guidance said no additional documents were required. Confirm whether that holds for your case.</li>"
            "<li><strong>Wait for approval.</strong> Do not order or install the tent until the permit is issued.</li>"
            "<li><strong>Install within the permit.</strong> Do not dig, and keep the tent clear of services.</li>"
            "<li><strong>Remove the tent promptly</strong> when the permitted period ends.</li>"
            "</ol>"
            "<p>Charitable tents follow a different route. They are submitted through tent installation companies, and the "
            "municipality said they are issued within one working day after site approval. Charities should appoint the "
            "installer early.</p>"
        ),
    },
    {
        "id": "site-check", "toc": "Check the site first", "eyebrow": "Before you apply",
        "headline": "What should you check on the site before you apply?", "illustration": "building",
        "body": (
            "<p>Most refusals and problems come from the ground, not the paperwork. Walk the frontage before you open "
            "TAMM and write down what you find.</p>"
            "<table><thead><tr><th>What to look for</th><th>Why it matters</th></tr></thead><tbody>"
            "<tr><td>Width of the strip between your wall and the pavement</td><td>The tent must sit between the plot and the pavement, so the strip decides the maximum size.</td></tr>"
            "<tr><td>Trees, lamp posts and signs</td><td>They reduce usable space and must not be disturbed.</td></tr>"
            "<tr><td>Manholes, drainage covers and hydrants</td><td>The Abu Dhabi guidance said tents must not sit over visible services.</td></tr>"
            "<tr><td>Overhead cables</td><td>Height matters near power lines, so check clearance and ask the distribution company if unsure.</td></tr>"
            "<tr><td>Neighbours' entrances and the road junction</td><td>The tent must not obstruct movement or visibility.</td></tr>"
            "<tr><td>Ground surface</td><td>No excavation was allowed, so check that the tent can be weighted or fixed without digging.</td></tr>"
            "</tbody></table>"
            "<p>Take dated photographs. They support your application and protect you if there is a dispute about damage "
            "later.</p>"
        ),
    },
    {
        "id": "events", "toc": "Business or event use", "eyebrow": "Special cases",
        "headline": "What if the tent is for a business, a public event or fundraising?", "illustration": "noc",
        "body": (
            "<p>The Ramadan tent permit is described as a service for family and charitable tents. The rules ban selling, "
            "buying, renting and promotional activity, and lectures and lessons, unless the necessary approvals are in place. "
            "That wording matters for several common situations.</p>"
            "<ul>"
            "<li><strong>A company iftar tent.</strong> If the tent promotes a brand or sells goods, ask the municipality which "
            "approvals apply before you apply.</li>"
            "<li><strong>A fundraising appeal.</strong> Collecting money or promoting a cause may need approval from other "
            "authorities. Do not assume the tent permit covers it.</li>"
            "<li><strong>A talk or lesson.</strong> Lectures and lessons are named in the restrictions. Ask first.</li>"
            "<li><strong>Music or amplified sound.</strong> Loudspeakers are not allowed inside or outside the tent.</li>"
            "</ul>"
            "<p>When in doubt, describe the activity to the municipality in writing and keep the reply with the permit. That "
            "one email can prevent a removal order in the middle of Ramadan.</p>"
        ),
    },
    {
        "id": "liability", "toc": "Liability and enforcement", "eyebrow": "Responsibility",
        "headline": "Who is responsible if something goes wrong?", "illustration": "structural-evaluation",
        "body": (
            "<p>The Abu Dhabi guidance made the permit holder responsible for damage to public or private property during "
            "installation or removal. It also said the municipality may require immediate removal in an emergency, after a "
            "complaint or if the conditions are breached, and that the permit holder releases the municipality from related claims. "
            "The Al Ain announcement says violations may lead to permit withdrawal and tent removal.</p>"
            "<p>Neither source states fine amounts in the pages we read. Older news reports quote fines, but those relate to earlier "
            "years, so do not rely on a figure. Treat the permit as a legal document.</p>"
            "<p>Practical protections:</p>"
            "<ul>"
            "<li>Photograph the pavement, kerb and nearby fixtures before installation and after removal.</li>"
            "<li>Ask the installer to confirm in writing who repairs any damage.</li>"
            "<li>Keep the permit on site and share a copy with the installer.</li>"
            "<li>Appoint one person to answer calls from the municipality.</li>"
            "</ul>"
        ),
    },
    {
        "id": "example", "toc": "Worked example", "eyebrow": "Worked example",
        "headline": "What does the process look like for a villa owner?", "illustration": "villa",
        "body": (
            "<p>This is an illustration, not advice for a specific plot.</p>"
            "<p>A family in an Al Ain villa wants an iftar majlis tent for the month. In January, they measure the strip between "
            "their wall and the pavement. They find that a palm tree and a drainage cover limit the space, so a 60 square metre "
            "tent will not fit. They plan a smaller tent that stays clear of both.</p>"
            "<p>When the service opens, the owner logs in to TAMM with a Digital ID and applies. The permit is issued, and only "
            "then does the owner book the installer. The installer sets up without digging. A caterer brings prepared food, so "
            "no stove or charcoal is needed. After Eid, the family has the tent removed and checks that the pavement is "
            "undamaged.</p>"
            "<p>A second case: a charity wants a larger tent for community iftar meals. It works through a tent installation "
            "company, which submits the application. The company checks whether Civil Defence, the distribution company or the "
            "traffic authority need to approve the site. The charity does not start until the site is approved.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Mistakes to avoid", "eyebrow": "Common mistakes",
        "headline": "What are the common mistakes to avoid?", "illustration": "structural-evaluation",
        "body": (
            "<ol>"
            "<li><strong>Ordering the tent first.</strong> A permit must come before installation.</li>"
            "<li><strong>Ignoring the measurements.</strong> Sixty square metres is a ceiling, not a target.</li>"
            "<li><strong>Digging for posts.</strong> The Abu Dhabi guidance said excavation was not allowed.</li>"
            "<li><strong>Blocking the pavement.</strong> The tent must not affect pedestrians, traffic or services.</li>"
            "<li><strong>Cooking on site.</strong> Cooking equipment and charcoal are banned.</li>"
            "<li><strong>Selling or promoting.</strong> A charity appeal inside a tent can break the rules without approval.</li>"
            "<li><strong>Using 2026 details without checking.</strong> Confirm height, area and conditions when the 2027 service opens.</li>"
            "<li><strong>Leaving the tent up.</strong> Remove it promptly when the permit period ends.</li>"
            "</ol>"
        ),
    },
    {
        "id": "roles", "toc": "Who is affected", "eyebrow": "Who is affected",
        "headline": "What does this mean for villa owners, charities, installers and landlords?", "illustration": "building",
        "body": (
            "<p><strong>Villa owners.</strong> Treat the tent like any other temporary structure. Plan early, apply through TAMM "
            "and keep the permit visible. If your villa has an approval history, our "
            "<a href=\"../villa-permit-al-ain.html\">villa permit guide</a> shows how Al Ain approvals fit together.</p>"
            "<p><strong>Charities and organisers.</strong> Choose an installer who knows the approval route and confirms site "
            "approvals. Keep a record of every consent.</p>"
            "<p><strong>Installers.</strong> Do not accept an order until the permit is shown. Keep to the stated size, height "
            "and materials.</p>"
            "<p><strong>Landlords and tenants.</strong> Agree in the tenancy who may apply for a tent and who is responsible for "
            "damage.</p>"
            "<p>For help with an Al Ain submission, see our <a href=\"../al-ain-city-municipality-approval.html\">Al Ain City "
            "Municipality approval</a> page or <a href=\"../tamm-building-permit-al-ain.html\">the TAMM building permit guide</a>, "
            "which explains how to work through TAMM.</p>"
        ),
    },
]

CHECKLIST = [
    "Tent type chosen: temporary or charitable",
    "Space measured against 60 sqm and 4.5 m",
    "Trees, poles and covers marked on the sketch",
    "Materials chosen: wool, Arabic tent or tarpaulin",
    "UAE Digital ID ready for TAMM",
    "Permit issued before the tent is ordered",
    "No cooking, charcoal or loudspeakers planned",
    "Removal date agreed with the installer",
]

FAQ = [
    ("Do I need a permit for a Ramadan tent in Al Ain?",
     "Yes. Al Ain City Municipality issues Ramadan tent permits through TAMM, including a temporary tent outside the "
     "residential plot and a charitable tent installed by a company."),
    ("How much does an Al Ain Ramadan tent permit cost?",
     "The municipality said all Ramadan tent services were free for all categories. Installation and rental charges from a "
     "contractor are separate."),
    ("What is the maximum size of a Ramadan tent outside my plot?",
     "The municipality listed one tent per plot, up to 60 square metres and 4.5 metres in height, placed between the plot "
     "and the pavement without affecting traffic, pedestrians or services."),
    ("What is not allowed in a Ramadan tent?",
     "Cooking equipment, charcoal, loudspeakers, and any selling, buying, renting or promotion, or lectures and lessons, "
     "without the necessary approvals."),
    ("When does Ramadan 2027 start?",
     "UAE astronomers expect it to begin on 8 February 2027, subject to moon sighting. Check official announcements "
     "closer to the date."),
    ("Which other authorities may need to approve a tent?",
     "Depending on the location, the municipality listed Civil Defence, Al Ain Distribution Company, the General Authority "
     "of Islamic Affairs and Endowments, the Traffic and Patrols Department and the Abu Dhabi Integrated Transport Centre."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.dmt.gov.ae/en/aam/Media-Centre/News/Al-Ain-City-Municipality-Offers-Ramadan-and-Temporary-Tent-Permits-via-TAMM" rel="noopener" target="_blank">'
    'Al Ain City Municipality: Ramadan and temporary tent permits via TAMM (DMT website)</a></li>'
    '<li><a href="https://gulfnews.com/uae/ramadan/abu-dhabi-sets-strict-rules-for-ramadan-tent-permits-1.500445042" rel="noopener" target="_blank">'
    'Gulf News: Abu Dhabi sets strict rules for Ramadan tent permits (16 February 2026)</a></li>'
    '<li><a href="https://www.gulftoday.ae/news/2026/01/20/abu-dhabi-issues-guidelines-for-setting-up-ramadan-tents-in-the-emirate" rel="noopener" target="_blank">'
    'Gulf Today: Abu Dhabi issues guidelines for setting up Ramadan tents (20 January 2026)</a></li>'
    '<li><a href="https://gulfnews.com/uae/when-will-ramadan-2027-begin-uae-astronomers-share-latest-moon-sighting-forecasts-1.500705567" rel="noopener" target="_blank">'
    'Gulf News: When will Ramadan 2027 begin? UAE astronomers share forecasts</a></li>'
    '<li><a href="https://www.tamm.abudhabi" rel="noopener" target="_blank">TAMM, Abu Dhabi Government Services</a></li>'
    '</ul><p><em>Last updated: 19 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Ramadan tent permit checklist", CHECKLIST,
        cta_text="Talk to our team about permits and approvals for your Al Ain property.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Al Ain Ramadan tent permit:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
