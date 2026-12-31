# General guidance; no fees, buffer distances or timelines beyond what the sources state, no promises. Facts from The National
# on Abu Dhabi's 2016 cultural heritage law (12 Oct 2016), Abu Dhabi Media Office releases on the Shaabiya/Al Khrais finds
# (16 Jun 2023), the Modern Heritage Conservation Initiative (25 Jul 2023), the Iron Age cemetery and the Funerary Landscapes
# of Al Ain Project (21 Apr 2025) and the Ain Al Thuraya Festival (13 Dec 2026), Business Today on the UNESCO sites (30 Jun 2026)
# and WAM via Khaleej Times on the Qattara tomb (23 Aug 2026).
"""Article: heritage approval in Al Ain - building, digging or changing use near cultural sites and what DCT Abu Dhabi controls."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-heritage-approval-guide",
    "title": "Heritage Approval Al Ain: Owner's Guide | Al Ain Approval",
    "description": "Heritage approval in Al Ain: when work near cultural sites, oases or listed buildings needs DCT Abu Dhabi permission, and what to do if you find remains.",
    "headline_lines": ("Heritage approval in Al Ain:", "what to check before you build or dig."),
    "headline_plain": "Heritage approval in Al Ain: when building, digging or changing use near cultural sites needs DCT Abu Dhabi permission",
    "lead": "Al Ain is ending its year as Arab Tourism Capital with heritage at the centre, from a festival at Al Ain Oasis to new finds in its ancient cemeteries. For anyone building in the city, that heritage is also a planning matter. Here is what to check.",
    "excerpt": "Heritage approval in Al Ain explained: the 2016 cultural heritage law, work in or near cultural sites, listed modern buildings, finds during excavation, and the steps for owners and contractors.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-30", "read_minutes": 11,
    "hero_photo": "al-ain-heritage-approval",
    "hero_alt": "Heritage approval Al Ain - the round mud-brick tower of Al Jahili Fort beside a green tree under a clear sky",
    "card_photo": "al-ain-heritage-approval",
    "card_alt": "Round mud-brick tower of a historic fort in Al Ain representing heritage approval",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "When do you need heritage approval in Al Ain?", "illustration": "urban-planning",
        "body": (
            "<p><strong>Short answer:</strong> You need <strong>heritage approval in Al Ain</strong> when work touches a "
            "cultural site, the area near one, or a protected building. Abu Dhabi's 2016 cultural heritage law bars "
            "infrastructure and other activities in or near cultural sites without permission from the culture authority, "
            "now the Department of Culture and Tourism - Abu Dhabi (DCT). Ask early, before design is fixed.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>The Cultural Sites of Al Ain have been on the UNESCO World Heritage List since 2011.</li>"
            "<li>The 2016 law requires permission for infrastructure work in cultural sites or nearby areas.</li>"
            "<li>Industrial, commercial, agricultural and investment activities there also need permission.</li>"
            "<li>Some modern buildings in Al Ain are protected, and demolition applications for them are not allowed.</li>"
            "<li>Ancient tombs keep turning up during construction, so excavation may meet archaeology.</li>"
            "<li>Heritage offences can bring up to two years in jail or fines from AED 500,000 to AED 10 million.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "Why now", "eyebrow": "In the news",
        "headline": "Why is heritage in focus in Al Ain this month?", "illustration": "municipality",
        "body": (
            "<p>On 13 December 2026, the Abu Dhabi Media Office reported that the first Ain Al Thuraya Festival drew about "
            "145,000 visitors. It ran from 27 November to 6 December at Al Ain Museum and Al Ain Oasis, during Al Ain's "
            "year as Arab Tourism Capital 2026.</p>"
            "<p>It capped a busy heritage year. In July, DCT Abu Dhabi announced a Wadi Suq and Late Bronze Age tomb in the "
            "Qattara cemetery, about 11 metres long and 2.5 metres wide, used for at least a thousand years. In June, DCT "
            "marked 15 years since the Cultural Sites of Al Ain joined the UNESCO list.</p>"
            "<p>More visitors means more cafés, shops, guest houses and events near heritage areas. That is good for "
            "business. It also means more applications to build close to sites that the law protects.</p>"
        ),
    },
    {
        "id": "sites", "toc": "The protected sites", "eyebrow": "What is protected",
        "headline": "Which places in Al Ain are protected as heritage?", "illustration": "urban-planning",
        "body": (
            "<p>Al Ain has three layers of heritage that matter to anyone planning works.</p>"
            "<table><thead><tr>" + TH + "Layer</th>" + TH + "Examples in Al Ain</th></tr></thead><tbody>"
            "<tr><td>UNESCO World Heritage</td><td>Hafit, Hili, Bidaa Bint Saud and the oasis areas: 17 linked sites</td></tr>"
            "<tr><td>Archaeology</td><td>Ancient cemeteries such as Qattara, and buried tombs, settlements and aflaj</td></tr>"
            "<tr><td>Modern heritage</td><td>Listed 20th-century buildings, such as the old central market</td></tr>"
            "</tbody></table>"
            "<p>The UNESCO listing groups four clusters into 17 interconnected sites. About seven are open to the public, "
            "according to Business Today's report of DCT's anniversary statement, and more are being prepared.</p>"
            "<p>Archaeology is harder to see. Much of it is under the ground, including old water channels (aflaj), "
            "fields and graves. A plot can look empty and still hold remains.</p>"
        ),
    },
    {
        "id": "law", "toc": "The 2016 law", "eyebrow": "The law",
        "headline": "What does Abu Dhabi's cultural heritage law require?", "illustration": "noc",
        "body": (
            "<p>The law was issued in October 2016 by the late Sheikh Khalifa bin Zayed Al Nahyan as Ruler of Abu Dhabi. "
            "The National's report of it named the Abu Dhabi Tourism and Culture Authority, whose culture role DCT now "
            "holds. Without the authority's permission, the law prohibits:</p>"
            "<ul>"
            "<li>transferring ownership of physical cultural heritage;</li>"
            "<li>carrying out infrastructure activities in cultural sites or nearby areas; and</li>"
            "<li>industrial, commercial, agricultural, scientific or investment activities in those areas.</li>"
            "</ul>"
            "<p>Archaeological excavation is reserved to the authority, which can license excavation under its "
            "supervision. Finds belong to the Emirate of Abu Dhabi. The law also sets a time frame for reporting "
            "discoveries; The National did not give the figure, so check it with DCT.</p>"
            "<p>The report put penalties for heritage crimes at up to two years in jail or a fine from AED 500,000 to "
            "AED 10 million. Those numbers show how seriously the emirate treats the subject.</p>"
            "<p>The report did not define how far \"nearby areas\" extend. We have not seen a single published distance "
            "for Al Ain, so treat any plot close to a site, an oasis or a listed building as one to check.</p>"
        ),
    },
    {
        "id": "modern", "toc": "Listed buildings", "eyebrow": "Modern heritage",
        "headline": "Can you alter or demolish an old building in Al Ain?", "illustration": "building",
        "body": (
            "<p>Not always. In July 2023, DCT announced its Modern Heritage Conservation Initiative, giving immediate and "
            "unconditional protection to a first set of 64 buildings and sites across the emirate under the cultural "
            "heritage law. No demolition applications will be allowed for them. Priority goes to maintenance and "
            "rehabilitation according to each building's grade.</p>"
            "<p>The Al Ain entries named in the release include:</p>"
            "<ul>"
            "<li>the former Hilton Al Ain hotel;</li>"
            "<li>Al Ain Old Central Market;</li>"
            "<li>the Al Ain Vegetable and Fish Market; and</li>"
            "<li>the Al Ain Old Gold Souk with Al Nyadat Eid Musalla.</li>"
            "</ul>"
            "<p>DCT called this a first set and said it would keep surveying, so the list may grow. If you own, lease or "
            "plan to refit an older building, check its status with DCT before you design changes. The Department of "
            "Municipalities and Transport (DMT) supported the initiative, so the municipality is part of the same "
            "picture.</p>"
        ),
    },
    {
        "id": "finds", "toc": "Finds on site", "eyebrow": "Archaeology",
        "headline": "What happens if construction uncovers remains in Al Ain?", "illustration": "structural-evaluation",
        "body": (
            "<p>It happens more often than people think. Three official examples:</p>"
            "<table><thead><tr>" + TH + "Where</th>" + TH + "What was found</th></tr></thead><tbody>"
            "<tr><td>Shaabiya, Kuwaitat</td><td>About 20 Late Pre-Islamic graves, found during road and infrastructure upgrades</td></tr>"
            "<tr><td>Al Khrais project</td><td>An Iron Age cemetery, at least 35 graves and more than 50 ancient aflaj</td></tr>"
            "<tr><td>Al Ain Region, 2025</td><td>The UAE's first major Iron Age cemetery, likely over 100 tombs</td></tr>"
            "</tbody></table>"
            "<p>DCT started the Funerary Landscapes of Al Ain Project in 2024 to study the growing number of prehistoric "
            "tombs found during archaeological monitoring of construction work. In other words, monitoring is already "
            "part of how some projects in Al Ain are built.</p>"
            "<p>If your excavation meets bones, pottery, stone walls or old channels, stop work in that area, protect it "
            "and report it. Do not move or keep anything. Excavation of heritage is the authority's role, and finds "
            "belong to the emirate. A short pause, handled well, is far better than a criminal case.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Steps", "eyebrow": "Step by step",
        "headline": "How should an owner plan a project near a heritage site?", "illustration": "noc",
        "body": (
            "<p>The order below is our recommendation, not an official procedure. Confirm the current route with DCT Abu "
            "Dhabi and Al Ain City Municipality.</p>"
            "<ol>"
            "<li><strong>Map the plot.</strong> Note any cultural site, oasis, old fort or listed building nearby.</li>"
            "<li><strong>Ask DCT early.</strong> Confirm whether the plot is in or near a protected area.</li>"
            "<li><strong>Check the building.</strong> For existing buildings, ask whether it is on the modern heritage list.</li>"
            "<li><strong>Brief the designers.</strong> Height, materials, colour and setbacks may need to respect the setting.</li>"
            "<li><strong>Plan the dig.</strong> Ask whether archaeological monitoring is required during excavation.</li>"
            "<li><strong>Build time into the programme.</strong> Allow for heritage review and for a possible find.</li>"
            "<li><strong>Submit the building permit.</strong> Use the TAMM route with any heritage comments attached.</li>"
            "<li><strong>Brief the site team.</strong> Tell operators what to do if they uncover anything.</li>"
            "<li><strong>Report finds at once.</strong> Stop, protect and report; never remove items.</li>"
            "<li><strong>Keep records.</strong> File every heritage letter and site report with the project.</li>"
            "</ol>"
            "<p>Our <a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> and "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a> page explain the "
            "permit route that heritage comments feed into.</p>"
        ),
    },
    {
        "id": "design", "toc": "Design near sites", "eyebrow": "Design",
        "headline": "How should new buildings near heritage areas be designed?", "illustration": "villa",
        "body": (
            "<p>Beyond the law, Al Ain has its own design language. Earth tones, simple forms, shaded openings and "
            "courtyards are part of the city's character. Our <a href=\"emirate-dna-al-ain-architecture-guide.html\">Emirate "
            "DNA guide for Al Ain</a> covers the design principles, and our "
            "<a href=\"al-ain-urban-plan-2040-guide.html\">Al Ain Urban Plan 2040 guide</a> explains the bigger picture.</p>"
            "<p>Near a heritage site, good design tends to step back. Lower heights, quiet colours, careful lighting and "
            "screened services help a new building sit well beside an old one. These are general principles, not fixed "
            "rules. Ask DCT and the municipality what applies to your plot.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "municipality",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>A café near Al Ain Oasis.</strong> The tenant wants an outdoor seating deck and a new sign. Before "
            "design, they ask DCT whether the unit is near a protected area and what the setting needs, then go through the "
            "municipality for the fit-out and sign.</p>"
            "<p><strong>A villa extension in Hili.</strong> The owner plans a basement. Because the area has known "
            "archaeology, they ask whether monitoring is needed during the dig and build float into the programme "
            "in case of a find.</p>"
            "<p><strong>Refitting an older market building.</strong> The landlord checks whether the building is on the "
            "modern heritage list. If it is, the plan becomes repair and rehabilitation, not demolition.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Assuming an empty plot is clear.</strong> Remains can lie under flat, bare ground.</li>"
            "<li><strong>Asking too late.</strong> Heritage comments after design can mean redesign.</li>"
            "<li><strong>Planning a demolition first.</strong> Protected buildings cannot be demolished.</li>"
            "<li><strong>Carrying on after a find.</strong> Stop, protect and report.</li>"
            "<li><strong>Keeping a souvenir.</strong> Finds belong to the emirate.</li>"
            "<li><strong>No float in the programme.</strong> A find without time allowed becomes a dispute.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should owners, designers and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Owners and developers</strong> should check the plot's heritage setting before buying or "
            "designing, and ask DCT early.</p>"
            "<p><strong>Designers</strong> should treat heritage as a design input, not a last-minute comment, and keep "
            "records of every heritage decision.</p>"
            "<p><strong>Contractors</strong> should brief operators on finds, agree a stop-and-report procedure, and "
            "include heritage risk in the programme and contract.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Building near a heritage site needs careful design, sensitive foundations and a clear excavation plan. Our "
            "parent firm, <a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; "
            "Partners Engineering Consultancy in Abu Dhabi</a>, provides architectural, structural and MEP design, "
            "authority submissions and site supervision. It has delivered more than 2,500 projects in over 15 countries. "
            "For help with choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">"
            "Das And Partners: engineering consultants in Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Nearby cultural sites, oases and old buildings mapped",
    "DCT asked whether the plot is in or near a protected area",
    "Modern heritage status of any existing building checked",
    "Heritage setting included in the design brief",
    "Need for archaeological monitoring confirmed",
    "Time for heritage review and finds built into the programme",
    "Building permit submitted with heritage comments",
    "Site team briefed on stop-and-report",
    "Any find reported at once",
    "Heritage letters and reports filed",
]

FAQ = [
    ("Who gives heritage approval in Al Ain?",
     "Cultural heritage across the emirate of Abu Dhabi, including Al Ain, is managed by the Department of Culture and "
     "Tourism - Abu Dhabi (DCT), which holds the culture role named in the 2016 cultural heritage law."),
    ("Do I need permission to build near a heritage site in Al Ain?",
     "The 2016 law, as reported by The National, prohibits infrastructure activities in cultural sites or nearby areas "
     "without the authority's permission. Ask DCT early if your plot is close to a site, oasis or listed building."),
    ("Can a listed old building in Al Ain be demolished?",
     "Not if it is on DCT's modern heritage list. DCT said in 2023 that no demolition applications will be allowed for "
     "the protected buildings; the priority is maintenance and rehabilitation."),
    ("What should I do if workers find remains on my site?",
     "Stop work in that area, protect it and report it to the authority. Do not move or keep anything. Under the 2016 "
     "law, excavation is the authority's role and finds belong to the Emirate of Abu Dhabi."),
    ("What are the penalties for heritage offences in Abu Dhabi?",
     "The National reported that heritage crimes under the 2016 law carry up to two years in jail or a fine from "
     "AED 500,000 to AED 10 million."),
    ("Which parts of Al Ain are UNESCO World Heritage?",
     "The Cultural Sites of Al Ain, inscribed in 2011, cover Hafit, Hili, Bidaa Bint Saud and the oasis areas, grouped "
     "into 17 interconnected sites."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/tourism/ain-al-thuraya-festival-draws-145000-visitors-in-1st-al-ain-region-edition-supporting-cultural-tourism-and-national-businesses/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Ain Al Thuraya Festival draws 145,000 visitors in first Al Ain Region edition (13 December 2026)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/arts-culture/department-of-culture-and-tourism-abu-dhabi-discovers-first-major-iron-age-cemetery-in-al-ain-region/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: DCT Abu Dhabi discovers first major Iron Age cemetery in Al Ain Region (21 April 2025)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/arts-culture/the-department-of-culture-and-tourism-announces-the-protection-of-over-60-sites-throughout-abu-dhabi-emirate-in-line-with-the-cultural-heritage-law/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: DCT announces the protection of over 60 sites in line with the Cultural Heritage Law (25 July 2023)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/arts-culture/department-of-culture-and-tourism-abu-dhabi-reveals-new-archaeological-discoveries-in-the-emirate/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: DCT Abu Dhabi reveals new archaeological discoveries in the emirate (16 June 2023)</a></li>'
    '<li><a href="https://www.thenationalnews.com/uae/sheikh-khalif%61-issues-abu-dhabi-law-on-cultural-heritage-1.159220" rel="noopener" target="_blank">'
    'The National: Sheikh Khalifa issues Abu Dhabi law on cultural heritage (12 October 2016)</a></li>'
    '<li><a href="https://www.khaleejtimes.com/uae/top-2026-archaeological-finds-60000-human-traces-bronze-age-tomb" rel="noopener" target="_blank">'
    'Khaleej Times (WAM): UAE\'s top 2026 archaeological finds, including the Qattara tomb (23 August 2026)</a></li>'
    '<li><a href="https://businesstoday.me/government/dct-abu-dhabi-commemorates-15th-anniversary-of-al-ain-unesco-world-heritage-inscription/" rel="noopener" target="_blank">'
    'Business Today Middle East: DCT Abu Dhabi commemorates 15th anniversary of Al Ain UNESCO World Heritage inscription (30 June 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm whether your plot or building is affected, and '
    'what approvals apply, with DCT Abu Dhabi and Al Ain City Municipality before you design, dig or demolish.</p>'
    '<p><em>Last updated: 30 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Heritage approval checklist", CHECKLIST,
        cta_text="Talk to our team about designing, permitting and building close to heritage sites in Al Ain.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="urban-planning",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Heritage approval:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
