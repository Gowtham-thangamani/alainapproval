# General guidance; no fees beyond what the authority states, no durations beyond the authority's wording, no promises. Facts from the
# Al Ain City Municipality news item on the DMT website (5 Sep 2026), the DMT tenancy guidance reported by Gulf News (24 Oct and
# 19 Nov 2026), the DMT breeding-ranch services release (Abu Dhabi Media Office, 26 Nov 2025) and TAMM service pages.
"""Article: Al Ain livestock farm permit - lease registration, the 15 per cent building limit and the three-month rule."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-livestock-farm-permit-guide",
    "title": "Al Ain Livestock Farm Permit Guide 2027 | Al Ain Approval",
    "description": "Al Ain livestock farm permit guide: register the lease on TAMM, start within three months, keep to the 15 per cent building limit and protect your lease.",
    "headline_lines": ("Al Ain livestock farm permit:", "how to build and keep your farm."),
    "headline_plain": "Al Ain livestock farm permit: how to register the lease, build within the limit and keep your farm",
    "lead": "Al Ain City Municipality is acting on unused livestock farms. Here is how an Al Ain livestock farm permit fits with the lease, the 15 per cent building limit and the three-month rule.",
    "excerpt": "Al Ain livestock farm permit explained: lease registration on TAMM, the three-month rule, the 15 per cent building limit and the steps to follow before you build.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-21", "read_minutes": 11,
    "hero_photo": "al-ain-livestock-farm-permit",
    "hero_alt": "Al Ain livestock farm permit - camel standing behind the rails of a fenced farm pen",
    "card_photo": "al-ain-livestock-farm-permit",
    "card_alt": "Camel in a fenced pen representing an Al Ain livestock farm permit",
})

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do you need a permit to build on a livestock farm in Al Ain?", "illustration": "municipality",
        "body": (
            "<p><strong>Yes.</strong> You need an Al Ain livestock farm permit before you build. The Department of Municipalities "
            "and Transport (DMT) says construction requires permits, must follow the approved site plan and, for covered farm "
            "types, may not exceed 15 per cent of the plot. New beneficiaries must also register the lease and start using "
            "the farm within three months.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>Register the lease on TAMM within 30 working days, or the allocation is withdrawn automatically.</li>"
            "<li>Start using the farm within three months of the allocation date.</li>"
            "<li>Get a permit before you add a shed, store, worker's room or fence that is not on the approved plan.</li>"
            "<li>Keep built-up space to 15 per cent for covered farm types. Licensed animal production projects are exempt.</li>"
            "<li>A farm that breaks its tenancy conditions can be repossessed without prior notice.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "What changed in 2026", "eyebrow": "In the news",
        "headline": "Why are livestock farms in the news in Al Ain?", "illustration": "urban-planning",
        "body": (
            "<p>Livestock farms, known locally as <em>izab</em>, are plots leased from the municipality for keeping animals. On "
            "5 September 2026, Al Ain City Municipality launched an awareness campaign on registering and using them. The aim is to "
            "reduce unused and abandoned farms, so that land reaches people who will use it. DMT then published wider guidance for "
            "tenants across the emirate.</p>"
            "<table><thead><tr><th>Date</th><th>What was published</th><th>What it means for you</th></tr></thead><tbody>"
            "<tr><td>26 November 2025</td><td>DMT launched TAMM services for exchanging, replacing and waiving breeding ranches</td><td>Transfers have an official route</td></tr>"
            "<tr><td>5 September 2026</td><td>Al Ain campaign on lease registration and use</td><td>30 working days to register, three months to start</td></tr>"
            "<tr><td>October 2026</td><td>DMT guidance on tenancy conditions</td><td>Fines or repossession are possible</td></tr>"
            "<tr><td>19 November 2026</td><td>Gulf News report on the guidance</td><td>The 15 per cent building limit is spelled out</td></tr>"
            "</tbody></table>"
            "<p>The message is clear. A farm is not a private plot to hold for later. It must be registered, used and built on "
            "only as approved.</p>"
        ),
    },
    {
        "id": "who", "toc": "Who needs what", "eyebrow": "Your situation",
        "headline": "Which approval do you need?", "illustration": "noc",
        "body": (
            "<p>Start with your situation, because the first step is different for each tenant.</p>"
            "<table><thead><tr><th>Your situation</th><th>First step</th><th>Then</th></tr></thead><tbody>"
            "<tr><td>You have a new allocation</td><td>Register the lease on TAMM</td><td>Land corner certificate, handover, then permits</td></tr>"
            "<tr><td>You have a lease and want a new shed</td><td>Compare what is built with the site plan</td><td>Apply for a permit before you order materials</td></tr>"
            "<tr><td>Your lease is close to expiry</td><td>Renew it on TAMM</td><td>Start building works after the renewal</td></tr>"
            "<tr><td>Your old farm was never registered</td><td>Visit the nearest Municipal Presence Centre</td><td>Check that the farm qualifies</td></tr>"
            "<tr><td>You rent two neighbouring plots</td><td>Ask whether they can be merged</td><td>Design on the merged plan, not before</td></tr>"
            "</tbody></table>"
        ),
    },
    {
        "id": "lease", "toc": "Register the lease", "eyebrow": "Before you build",
        "headline": "How do you register a livestock farm lease in Al Ain?", "illustration": "municipality",
        "body": (
            "<p>The municipality has set out the order after an allocation:</p>"
            "<ol>"
            "<li><strong>Issue the lease contract.</strong> Use the TAMM service called \"Register or Renew a Livestock Farm Lease "
            "Contract\" within 30 working days. If you miss this, the allocation is withdrawn automatically.</li>"
            "<li><strong>Apply for a land corner certificate.</strong> This is the certificate for temporary lands. Attach the lease contract.</li>"
            "<li><strong>Meet the surveyor.</strong> A surveyor marks the plot corners and hands over the site.</li>"
            "<li><strong>Start using the farm.</strong> You may begin once the approved requirements are met, and within three months "
            "of the allocation date.</li>"
            "</ol>"
            "<p>Notice how short this is. Three months must cover the contract, the survey, any permit and the arrival of the animals. "
            "So apply for the lease in the first week, not the fifth. And do not put up a fence before the corners are marked. A fence "
            "in the wrong place is a boundary breach from day one.</p>"
        ),
    },
    {
        "id": "limit", "toc": "The 15 per cent limit", "eyebrow": "What you can build",
        "headline": "How much can you build on an Al Ain livestock farm?", "illustration": "building",
        "body": (
            "<p>For the farm categories covered by the rule, built-up space cannot exceed <strong>15 per cent</strong> of the total "
            "farm area. Licensed animal production projects are exempt. The table shows the arithmetic. The plot sizes are "
            "examples only, not official farm sizes.</p>"
            "<table><thead><tr><th>Example plot</th><th>Total area</th><th>15 per cent limit</th></tr></thead><tbody>"
            "<tr><td>30 m x 30 m</td><td>900 sq m</td><td>135 sq m</td></tr>"
            "<tr><td>40 m x 40 m</td><td>1,600 sq m</td><td>240 sq m</td></tr>"
            "<tr><td>50 m x 50 m</td><td>2,500 sq m</td><td>375 sq m</td></tr>"
            "<tr><td>60 m x 60 m</td><td>3,600 sq m</td><td>540 sq m</td></tr>"
            "</tbody></table>"
            "<p>What counts as built-up space? The reports we read do not say. Open shade structures are the obvious question. Until the "
            "municipality confirms, we suggest you count every roofed structure: animal sheds, feed stores, workers' rooms, toilets and "
            "tank rooms. If the total still fits, you are on the safe side. If it does not, ask before you draw.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Permit steps", "eyebrow": "Step by step",
        "headline": "How do you get an Al Ain livestock farm permit?", "illustration": "structural-evaluation",
        "body": (
            "<p>We found no public checklist written only for livestock farm buildings. The steps below are our recommended good "
            "practice, so confirm the document list with the municipality.</p>"
            "<ol>"
            "<li><strong>Collect the papers.</strong> Lease contract, site plan, land corner certificate and the tenant's Emirates ID.</li>"
            "<li><strong>Measure what exists.</strong> List every structure with its length, width, height and use.</li>"
            "<li><strong>Check the limit.</strong> Add the existing and the planned areas and compare the total with 15 per cent.</li>"
            "<li><strong>Confirm the farm type.</strong> Breeding, camel racing and licensed production are treated differently.</li>"
            "<li><strong>Ask about the route.</strong> Confirm with the municipality which permit covers your work.</li>"
            "<li><strong>Prepare the drawings.</strong> Show the plot corners, distances, sheds, water, power, drainage and waste area.</li>"
            "<li><strong>Apply and answer comments.</strong> Our <a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit</a> page explains the system.</li>"
            "<li><strong>Build what was approved.</strong> Keep the permit on site and do not add \"one more room\".</li>"
            "<li><strong>Close the file.</strong> Ask whether the work needs a final inspection. See our <a href=\"../completion-certificate-al-ain.html\">completion certificate</a> page.</li>"
            "</ol>"
        ),
    },
    {
        "id": "others", "toc": "Other approvals", "eyebrow": "Beyond the municipality",
        "headline": "Which other approvals might a livestock farm need?", "illustration": "civil-defense",
        "body": (
            "<p>A shed is simple, but a working farm also needs power, water, animals and access.</p>"
            "<table><thead><tr><th>Topic</th><th>Who to ask</th><th>Why it matters</th></tr></thead><tbody>"
            "<tr><td>Power and water</td><td>Al Ain Distribution Company</td><td>New load, a pump or digging near existing lines</td></tr>"
            "<tr><td>Fire safety</td><td>Abu Dhabi Civil Defence Authority</td><td>Hay stores, generators, fuel and workers' rooms</td></tr>"
            "<tr><td>Animal registration</td><td>Abu Dhabi Agriculture and Food Safety Authority (ADAFSA), through TAMM</td><td>TAMM lists a service for registering livestock in a new holding</td></tr>"
            "<tr><td>Waste</td><td>The municipality</td><td>Waste may go only to designated sites</td></tr>"
            "<tr><td>Access from a road</td><td>The municipality</td><td>A new entrance can affect a road or service corridor</td></tr>"
            "</tbody></table>"
            "<p>Not every farm needs every approval. Our pages on the <a href=\"../aadc-noc-al-ain.html\">distribution company NOC</a> and "
            "<a href=\"../adcd-approval-al-ain.html\">Civil Defence approval</a> explain when each one applies.</p>"
        ),
    },
    {
        "id": "unregistered", "toc": "Unregistered farms", "eyebrow": "Older farms",
        "headline": "Can you register an old farm that has no contract?", "illustration": "noc",
        "body": (
            "<p>Sometimes. The municipality says registration is open only to farms that were established and actively used, with "
            "livestock present, by the first quarter of 2025. You apply at the nearest Municipal Presence Centre in the farm's area. "
            "The contract is issued, and fees are collected, from the date of the application.</p>"
            "<p>What if the farm does not qualify? The municipality has said it will remove unregistered and abandoned farms. So do "
            "not spend money on a new shed to make an unregistered farm look active. Settle the contract first.</p>"
        ),
    },
    {
        "id": "not-allowed", "toc": "What is not allowed", "eyebrow": "Limits",
        "headline": "What can a livestock farm tenant not do?", "illustration": "building",
        "body": (
            "<p>The DMT guidance lists actions that need approval or are not permitted:</p>"
            "<ul>"
            "<li>Building outside the allocated boundary or changing the land without authorisation.</li>"
            "<li>Selling, subletting or transferring the farm, swapping plots or changing location without approval.</li>"
            "<li>Using a breeding farm for camel racing, or a racing farm for another purpose.</li>"
            "<li>Leaving the farm unused for long periods, or keeping fewer animals than the minimum for its size and class.</li>"
            "<li>Dumping waste anywhere except a designated site.</li>"
            "</ul>"
            "<p>There is an official route for some transfers. In November 2025, DMT launched TAMM services to exchange, replace or waive "
            "breeding ranches in regulated areas. The release listed a service fee of 3.6 per cent of the lease value and AED 500 "
            "for contract registration, plus the annual rent. It did not name Al Ain areas, so check that your farm is covered.</p>"
        ),
    },
    {
        "id": "losing", "toc": "How farms are lost", "eyebrow": "Risk",
        "headline": "How can you lose a livestock farm?", "illustration": "structural-evaluation",
        "body": (
            "<table><thead><tr><th>What went wrong</th><th>Stated result</th></tr></thead><tbody>"
            "<tr><td>Lease not issued within 30 working days</td><td>Automatic withdrawal</td></tr>"
            "<tr><td>Farm not used within three months</td><td>Withdrawal and cancellation, with no new allocation</td></tr>"
            "<tr><td>Tenancy conditions not met</td><td>Possible fines and repossession without prior notice</td></tr>"
            "<tr><td>Lease renewed late</td><td>Tenancy rights may be interrupted, or penalties may apply</td></tr>"
            "<tr><td>Lease expired and not renewed</td><td>Remove structures, fences, equipment and waste, and restore the land, unless the municipality agrees otherwise</td></tr>"
            "</tbody></table>"
            "<p>The reports do not publish the fine amounts, so be careful with any figure you see on social media. The last row "
            "matters most to anyone planning a costly building. You are building on leased land, so check the remaining lease term "
            "before you decide what to spend.</p>"
        ),
    },
    {
        "id": "examples", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "villa",
        "body": (
            "<p>These are illustrations, not advice for a specific farm.</p>"
            "<h3>Example one: a new allocation</h3>"
            "<p>A family receives a plot. They issue the lease in week one, apply for the corner certificate in week two and meet the "
            "surveyor. A simple shed is drawn while they wait. The animals arrive before the three months end.</p>"
            "<h3>Example two: an older farm with too much built</h3>"
            "<p>A 1,600 sq m farm has 200 sq m of sheds. The tenant wants a 90 sq m feed store. The limit is 240 sq m, so only 40 sq m "
            "is left. The choice is a smaller store, or removing an old shed first.</p>"
            "<h3>Example three: two neighbouring plots</h3>"
            "<p>One tenant rents two plots side by side and wants a shed across the shared line. The plots must be merged first, "
            "which is possible if there are no planning restrictions. One lease then covers both. The municipality can also "
            "reverse a merger, so the tenant keeps the shed clear of the old line where possible.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "noc",
        "body": (
            "<ol>"
            "<li><strong>Waiting to register.</strong> Thirty working days go quickly.</li>"
            "<li><strong>Fencing before the survey.</strong> The corners come first.</li>"
            "<li><strong>Treating shade as free area.</strong> Ask whether it counts.</li>"
            "<li><strong>Buying a prefabricated cabin.</strong> \"Temporary\" does not mean \"no permit\".</li>"
            "<li><strong>Copying the neighbour.</strong> Their farm may be another category, or in breach.</li>"
            "<li><strong>Subletting by handshake.</strong> It needs approval.</li>"
            "<li><strong>Forgetting the expiry date.</strong> Set a reminder three months ahead.</li>"
            "</ol>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should tenants, consultants and contractors do now?", "illustration": "urban-planning",
        "body": (
            "<p><strong>Tenants</strong> should check three dates this week: allocation, contract and expiry. Then walk the farm with the "
            "site plan in hand.</p>"
            "<p><strong>Consultants</strong> should start every farm job with a measured survey and an area table. Our "
            "<a href=\"../building-design.html\">building design</a> team works this way.</p>"
            "<p><strong>Contractors</strong> should ask for the permit before they pour a slab. If the tenant cannot show it, stop. Our "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a> page explains the wider process.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Approval drawings are only as good as the design behind them. Our parent firm, "
            "<a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; Partners Engineering Consultancy "
            "in Abu Dhabi</a>, provides architectural, structural and MEP design, authority submissions and site supervision. For help "
            "with choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">Das And Partners: "
            "engineering consultants in Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Lease registered on TAMM within 30 working days",
    "Land corner certificate issued and corners marked",
    "Farm in use within three months of allocation",
    "Every existing structure measured and listed",
    "Existing plus planned area within 15 per cent",
    "Permit issued before materials are ordered",
    "Animals registered and minimum number kept",
    "Lease expiry date in the calendar",
]

FAQ = [
    ("Do I need a permit to build a shed on my livestock farm in Al Ain?",
     "Yes. DMT guidance says construction on livestock farms requires permits and must stay within the approved site plan. "
     "Confirm the right permit with Al Ain City Municipality before you order materials."),
    ("How much of a livestock farm can be built on?",
     "For covered farm categories, built-up space cannot exceed 15 per cent of the total farm area. Licensed animal "
     "production projects are exempt."),
    ("How long do I have to start using a new livestock farm?",
     "Three months from the allocation date. If you do not start in time, the allocation can be withdrawn and cancelled, and "
     "you cannot request a new one."),
    ("How do I register a livestock farm lease in Al Ain?",
     "Use the TAMM service \"Register or Renew a Livestock Farm Lease Contract\" within 30 working days of allocation. Then "
     "apply for the land corner certificate and attach the lease."),
    ("Can I register an existing farm that has no contract?",
     "Only if it was established and actively used, with livestock present, by the first quarter of 2025. Apply at the nearest "
     "Municipal Presence Centre."),
    ("Can I sell or sublet my livestock farm?",
     "Not without approval. DMT has TAMM services for exchanging, replacing or waiving breeding ranches in regulated areas. "
     "Check whether your farm is covered."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.dmt.gov.ae/en/aam/Media-Centre/News/Al-Ain-Municipality-Gives-Beneficiaries-of-Livestock-Farms-Three-Months-to-Begin-Utilization" rel="noopener" target="_blank">'
    'Al Ain City Municipality: three months for livestock farm beneficiaries to begin use (DMT website, 5 September 2026)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/transport/department-of-municipalities-and-transport-launches-services-for-managing-breeding-ranch-lease-contracts-in-regulated-areas-via-tamm-platform/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: DMT services for breeding ranch lease contracts on TAMM (26 November 2025)</a></li>'
    '<li><a href="https://www.tamm.abudhabi/en/aspects-of-life/environmentagriculture/livestock/LivestockRegistration/RequestforRegisteringNewLivestock" rel="noopener" target="_blank">'
    'TAMM: register livestock in a new holding</a></li>'
    '<li><a href="https://gulfnews.com/uae/abu-dhabi-warns-livestock-farm-tenants-use-it-or-lose-it-1.500753212" rel="noopener" target="_blank">'
    'Gulf News: Abu Dhabi warns livestock farm tenants, use it or lose it (19 November 2026)</a></li>'
    '<li><a href="https://gulfnews.com/uae/environment/abu-dhabi-warns-farm-tenants-of-fines-and-repossession-over-rule-violations-1.500721992" rel="noopener" target="_blank">'
    'Gulf News: Abu Dhabi warns farm tenants of fines and repossession (24 October 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm the current rules with Al Ain City Municipality or TAMM before you build.</p>'
    '<p><em>Last updated: 21 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Livestock farm permit checklist", CHECKLIST,
        cta_text="Talk to our team about permits and approvals for your Al Ain farm.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Al Ain livestock farm permit:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
