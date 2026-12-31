# General guidance; no fees or timelines beyond what the sources state, no promises. Facts from the Abu Dhabi Media Office on
# the Speed of Doing Business targets (16 Nov 2026), the 56% result (9 Dec 2026) and TAMM business bank accounts with ADCB
# (17 Dec 2026), and Gulf News on Al Ain's H1 2026 licence figures from the Al Ain Future Business Forum (24 Sep 2026).
"""Article: business licence in Al Ain - the ADDED economic licence, the premises approvals behind it, and what changed in 2026."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-business-licence-guide",
    "title": "Business Licence Al Ain: 2026 Setup Guide | Al Ain Approval",
    "description": "Business licence in Al Ain: how the ADDED economic licence works on TAMM, which activities start at once, and the premises approvals some still need.",
    "headline_lines": ("Business licence in Al Ain:", "faster to get, but check the premises."),
    "headline_plain": "Business licence in Al Ain: how the economic licence works after the Speed of Doing Business reforms, and the premises approvals behind it",
    "lead": "Abu Dhabi says it now takes 56% less time, on average, to open a business, and most activities can start as soon as they are licensed. For a new business in Al Ain, the shop, clinic or workshop still has to be right. Here is how the two fit together.",
    "excerpt": "Business licence in Al Ain explained: the ADDED economic licence on TAMM, the Speed of Doing Business changes, which activities start at once, and the premises approvals some still need.",
    "category": "Licensing", "category_slug": "licensing",
    "date": "2026-12-29", "read_minutes": 11,
    "hero_photo": "al-ain-business-licence",
    "hero_alt": "Business licence Al Ain - a Come in, we are open sign hanging in the glass door of a newly opened shop",
    "card_photo": "al-ain-business-licence",
    "card_alt": "Open sign on a shop door representing a new business licence in Al Ain",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "How do you get a business licence in Al Ain?", "illustration": "municipality",
        "body": (
            "<p><strong>Short answer:</strong> A <strong>business licence in Al Ain</strong> is an economic licence from "
            "the Abu Dhabi Department of Economic Development (ADDED), applied for through Business Space on TAMM. Most "
            "activities can now start as soon as they are licensed. Some, such as clinics, schools, restaurants and "
            "factories, still need approvals from other authorities, and the premises must meet them.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>ADDED issues economic licences across the emirate, including the Al Ain Region.</li>"
            "<li>Abu Dhabi reported on 9 December 2026 that average business opening times fell by 56%.</li>"
            "<li>85% of economic activities can now be undertaken immediately upon licensing.</li>"
            "<li>Since 17 December 2026, some new businesses can activate an ADCB account within minutes through TAMM.</li>"
            "<li>Healthcare, education, food, beauty and industrial activities often need extra approvals.</li>"
            "<li>The premises (lease, fit-out, Civil Defence, signs) is where most delays still start.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "What changed", "eyebrow": "In the news",
        "headline": "What changed for new businesses in December 2026?", "illustration": "noc",
        "body": (
            "<p>Three announcements from the Abu Dhabi Media Office set the scene.</p>"
            "<table><thead><tr>" + TH + "Date</th>" + TH + "Announcement</th></tr></thead><tbody>"
            "<tr><td>16 Nov 2026</td><td>ADDED targets an average 53% cut in time to start operating, across five sectors</td></tr>"
            "<tr><td>9 Dec 2026</td><td>Average business opening times down 56% after a 90-day programme</td></tr>"
            "<tr><td>17 Dec 2026</td><td>Business bank accounts activated within minutes through TAMM, starting with ADCB</td></tr>"
            "</tbody></table>"
            "<p>The work sits under the Speed of Doing Business programme, led by ADDED with 16 local and federal "
            "government entities. The Media Office said processes were modernised, documents simplified, services "
            "integrated and several requirements handled in parallel, while regulatory, safety and quality standards were "
            "kept.</p>"
            "<p>Business Space on TAMM now acts as a single window. It tracks applications and follows the investor "
            "journey up to the point where a business is legally ready to operate. ADDED also set up an Investor Journey "
            "Command Centre to monitor the experience.</p>"
        ),
    },
    {
        "id": "al-ain", "toc": "Why Al Ain", "eyebrow": "Local picture",
        "headline": "Why does this matter in Al Ain right now?", "illustration": "urban-planning",
        "body": (
            "<p>Al Ain is growing as a place to start a business. At the first Al Ain Future Business Forum in September "
            "2026, ADDED reported that new economic licences in the Al Ain Region rose 35% in the first half of 2026, to "
            "2,225.</p>"
            "<table><thead><tr>" + TH + "Sector, H1 2026</th>" + TH + "Change reported</th></tr></thead><tbody>"
            "<tr><td>Construction</td><td>698 new licences, up 178%</td></tr>"
            "<tr><td>Professional, scientific and technical</td><td>Up 263%</td></tr>"
            "<tr><td>Financial and insurance</td><td>Up 125%</td></tr>"
            "<tr><td>Information and communications</td><td>Up 83%</td></tr>"
            "<tr><td>Manufacturing</td><td>121 new licences, up 10%</td></tr>"
            "</tbody></table>"
            "<p>A surge in construction licences means more contractors, more site offices and more workshops. A rise in "
            "professional licences means more consultancies and offices. All of them need premises, and many of those "
            "premises need work before they can open.</p>"
        ),
    },
    {
        "id": "immediate", "toc": "Instant vs approval", "eyebrow": "Two routes",
        "headline": "Which activities can start straight away, and which need approvals?", "illustration": "noc",
        "body": (
            "<p>The key figure is 85%. The Media Office said 85% of economic activities can now be undertaken immediately "
            "upon licensing. In 2025, the share of new licences issued without approvals from other entities was 51.6%, "
            "according to the November release.</p>"
            "<p>The other 15% still need another authority to approve them. The five priority sectors chosen for the "
            "programme show where those approvals sit, and the targeted time cuts for each:</p>"
            "<table><thead><tr>" + TH + "Sector</th>" + TH + "Targeted time cut</th></tr></thead><tbody>"
            "<tr><td>Education</td><td>77%</td></tr>"
            "<tr><td>Healthcare</td><td>63%</td></tr>"
            "<tr><td>Food and beverage</td><td>54%</td></tr>"
            "<tr><td>Beauty and wellness</td><td>39%</td></tr>"
            "<tr><td>Industrial</td><td>34%</td></tr>"
            "</tbody></table>"
            "<p>These are targets from November, not promises for a single case. ADDED said it would measure and report "
            "actual results. The 16 entities in the programme include the Department of Municipalities and Transport "
            "(DMT), the Abu Dhabi Civil Defence Authority, the Department of Health, ADAFSA, the Department of Education "
            "and Knowledge and the Environment Agency, which tells you who may still be involved.</p>"
        ),
    },
    {
        "id": "premises", "toc": "The premises", "eyebrow": "Where delays start",
        "headline": "What premises approvals can a new Al Ain business need?", "illustration": "building",
        "body": (
            "<p>The licence is about the activity. The premises is about the building. For a desk-based business in a "
            "ready office, the premises side may be simple. For a clinic, café, salon, workshop or factory, it usually is "
            "not.</p>"
            "<table><thead><tr>" + TH + "Item</th>" + TH + "Who to ask</th></tr></thead><tbody>"
            "<tr><td>Lease and registered tenancy</td><td>Landlord and Abu Dhabi Real Estate Centre channels</td></tr>"
            "<tr><td>Fit-out or alteration works</td><td>Al Ain City Municipality, via TAMM</td></tr>"
            "<tr><td>Fire and life safety</td><td>Abu Dhabi Civil Defence Authority</td></tr>"
            "<tr><td>Power and water changes</td><td>Al Ain Distribution Company</td></tr>"
            "<tr><td>Shop sign</td><td>Al Ain City Municipality</td></tr>"
            "<tr><td>Sector rules (health, food, education)</td><td>The sector regulator</td></tr>"
            "</tbody></table>"
            "<p>Not every business needs every item. But if a unit needs new partitions, a kitchen extract, a new toilet, "
            "more power or a different use, plan the approvals before you sign the lease. Our pages on "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a>, "
            "<a href=\"../adcd-approval-al-ain.html\">Civil Defence approval</a> and "
            "<a href=\"../aadc-noc-al-ain.html\">AADC NOC</a> explain each route.</p>"
        ),
    },
    {
        "id": "unit-check", "toc": "Checking a unit", "eyebrow": "Before you sign",
        "headline": "What should you check in a shop or office unit before signing?", "illustration": "building-entrance",
        "body": (
            "<p>A fast licence is wasted if the unit cannot take the business. These are the building questions we would "
            "ask before any lease is signed. None of them has a single published answer; they depend on the building, the "
            "activity and the authority.</p>"
            "<ul>"
            "<li><strong>Permitted use.</strong> Is the unit approved for retail, office, food or industrial use? A change "
            "of use is a bigger job than a fit-out.</li>"
            "<li><strong>Power.</strong> Is the existing supply enough for ovens, chillers, machines or medical equipment? "
            "More load can mean an application to the distribution company.</li>"
            "<li><strong>Drainage and water.</strong> Can a kitchen, salon or clinic connect its sinks, and is there room "
            "for a grease trap where one is needed?</li>"
            "<li><strong>Ventilation and extract.</strong> Is there a route for a kitchen extract or fresh air that does "
            "not disturb neighbours?</li>"
            "<li><strong>Fire safety.</strong> Are the exits, alarm, sprinklers and fire rating right for the new use and "
            "the number of people?</li>"
            "<li><strong>Access.</strong> Is the entrance step-free, and is there parking or loading where the activity "
            "needs it?</li>"
            "<li><strong>Existing approvals.</strong> Did the last tenant's works have approval, or will you inherit a "
            "problem?</li>"
            "</ul>"
            "<p>A short site visit by an engineer can answer most of these in a day. It costs far less than a lease on a "
            "unit that cannot open.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Steps", "eyebrow": "Step by step",
        "headline": "What are the steps to open a business in Al Ain?", "illustration": "noc",
        "body": (
            "<p>The order below is our recommendation, not an official procedure. Confirm the current route and fees on "
            "TAMM.</p>"
            "<ol>"
            "<li><strong>Pick the activity.</strong> Choose the exact economic activity, as it sets every approval after it.</li>"
            "<li><strong>Check if it starts at once.</strong> Ask whether it needs approval from another authority.</li>"
            "<li><strong>Shortlist premises.</strong> Check the unit's permitted use and condition before you commit.</li>"
            "<li><strong>Test the fit-out.</strong> List the works and approvals the unit will need for your activity.</li>"
            "<li><strong>Apply on TAMM.</strong> Use Business Space for the economic licence.</li>"
            "<li><strong>Open the bank account.</strong> Apply in the licensing journey if the ADCB route suits you.</li>"
            "<li><strong>Get the fit-out approved.</strong> Submit drawings before work starts, not after.</li>"
            "<li><strong>Clear Civil Defence.</strong> Fire and life safety must be right before you open.</li>"
            "<li><strong>Add sector approvals.</strong> Health, food or education approvals where they apply.</li>"
            "<li><strong>Open and keep records.</strong> Keep every approval in one file for inspections and renewal.</li>"
            "</ol>"
        ),
    },
    {
        "id": "bank", "toc": "Bank account", "eyebrow": "Banking",
        "headline": "How does the new TAMM business bank account work?", "illustration": "municipality",
        "body": (
            "<p>Announced on 17 December 2026, the service lets businesses activate an account with Abu Dhabi Commercial "
            "Bank (ADCB) within minutes of the bank receiving a complete application through TAMM. There are two ways in: "
            "through Business Space as part of the licensing journey, or through a separate ADCB account-opening service "
            "on TAMM. With the investor's consent, TAMM shares licence, business and investor data with the bank.</p>"
            "<p>Note the limits the Media Office gave. The service is for UAE dirham accounts. Applications needing more "
            "information or enhanced checks take longer. Partnerships, limited liability companies, other legal forms and "
            "multi-currency accounts are planned for later phases. The bank still makes its own decision.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "villa",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>An engineering design office in Al Jimi.</strong> The activity can likely start once licensed. "
            "The founder rents a fitted office, checks that no alteration works are needed, applies on TAMM and opens "
            "quickly.</p>"
            "<p><strong>A café on a busy road in Al Ain.</strong> Food and beverage needs more. The owner checks the unit "
            "can take a kitchen extract and grease trap, gets the fit-out drawings approved, clears Civil Defence and food "
            "safety, then applies for the shop sign.</p>"
            "<p><strong>A small contracting company.</strong> Construction licences have surged in Al Ain. The owner "
            "licenses the activity, takes a yard and office in an industrial area, and checks what the site office, store "
            "and any fuel tank need from Civil Defence before moving in.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Signing the lease first.</strong> Check the unit can take your activity before you commit.</li>"
            "<li><strong>Choosing a vague activity.</strong> The activity decides the approvals; pick it carefully.</li>"
            "<li><strong>Starting fit-out without approval.</strong> Works need approval before they start.</li>"
            "<li><strong>Forgetting Civil Defence.</strong> Fire and life safety can hold up an opening.</li>"
            "<li><strong>Reading 85% as 100%.</strong> Your activity may be in the share that needs approvals.</li>"
            "<li><strong>Losing the paperwork.</strong> You will need it again at renewal and at inspections.</li>"
            "</ul>"
            "<p>When the licence comes up for renewal, our <a href=\"trade-license-renewal-guide-2026.html\">trade licence "
            "renewal guide</a> covers that stage.</p>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should founders, landlords and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Founders</strong> should confirm their activity and whether it needs other approvals, then judge "
            "each unit against those needs before they sign.</p>"
            "<p><strong>Landlords</strong> should know what their units can take: power, drainage, extract routes and "
            "fire safety. Tenants who can open fast will choose units that are ready.</p>"
            "<p><strong>Fit-out contractors</strong> should ask for the licence, the activity and the approved drawings "
            "before mobilising, and keep the approvals for the tenant's file.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Fit-out drawings, MEP changes and Civil Defence submissions are often what decide the opening date. Our "
            "parent firm, <a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; "
            "Partners Engineering Consultancy in Abu Dhabi</a>, provides architectural, structural and MEP design, "
            "authority submissions and site supervision. It has delivered more than 2,500 projects in over 15 countries. "
            "For help with choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">"
            "Das And Partners: engineering consultants in Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Exact economic activity chosen",
    "Need for other authority approvals checked",
    "Premises use and condition checked before the lease",
    "Fit-out works and approvals listed",
    "Economic licence applied for on TAMM",
    "Business bank account route chosen",
    "Fit-out drawings approved before works",
    "Civil Defence approval obtained",
    "Sector approvals obtained where needed",
    "All approvals filed for renewal and inspections",
]

FAQ = [
    ("Who issues a business licence in Al Ain?",
     "Economic licences across the emirate of Abu Dhabi, including the Al Ain Region, are issued by the Abu Dhabi "
     "Department of Economic Development (ADDED). Applications go through Business Space on the TAMM platform."),
    ("Can I start trading as soon as I get the licence?",
     "For many activities, yes. The Abu Dhabi Media Office said on 9 December 2026 that 85% of economic activities can be "
     "undertaken immediately upon licensing. The rest still need approvals from other authorities."),
    ("Which businesses still need extra approvals?",
     "The programme's priority sectors show where approvals sit: education, healthcare, food and beverage, beauty and "
     "wellness, and industrial activities. Check your activity on TAMM before you sign a lease."),
    ("Can I open a business bank account through TAMM?",
     "Yes, for some applicants. Since 17 December 2026, businesses can apply to ADCB through TAMM and have an account "
     "activated within minutes of a complete application. It is for UAE dirham accounts, and some legal forms come later."),
    ("Does my shop fit-out need a permit in Al Ain?",
     "Alteration and fit-out works usually need municipal approval before they start, and fire and life safety must "
     "satisfy Civil Defence. Ask Al Ain City Municipality about your unit before work begins."),
    ("How many new licences were issued in Al Ain in 2026?",
     "ADDED reported 2,225 new economic licences in the Al Ain Region in the first half of 2026, up 35%, including 698 "
     "construction licences, up 178%."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/economy/abu-dhabi-enables-business-bank-account-activation-within-minutes-through-tamm-supporting-speed-of-doing-business-programme/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: business bank account activation within minutes through TAMM (17 December 2026)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/economy/abu-dhabi-cuts-average-time-to-open-a-business-by-56-following-success-of-speed-of-doing-business-programme/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Abu Dhabi cuts average time to open a business by 56% (9 December 2026)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/economy/streamlined-regulatory-processes-target-53-reduction-in-time-to-open-a-business-across-5-sectors-in-abu-dhabi/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: streamlined processes target 53% reduction in time to open a business across five sectors (16 November 2026)</a></li>'
    '<li><a href="https://gulfnews.com/business/al-ain-new-business-licences-jump-35-as-investment-gathers-pace-1.500686135" rel="noopener" target="_blank">'
    'Gulf News: Al Ain new business licences jump 35% as investment gathers pace (24 September 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm your activity, approvals and fees on TAMM and with '
    'the relevant authorities before you sign a lease or start works.</p>'
    '<p><em>Last updated: 29 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "New business checklist", CHECKLIST,
        cta_text="Talk to our team about fit-out drawings, Civil Defence and municipal approvals for your new business premises in Al Ain.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Business licence:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
