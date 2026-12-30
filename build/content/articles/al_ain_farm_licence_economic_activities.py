# General guidance; no fees or timelines beyond what the sources state, no promises. Facts from the Abu Dhabi Media Office on
# ADAFSA's decision on plant and animal activities on farms (10 Mar 2024), Decision No. (5) of 2025 adding 74 economic
# activities on agricultural land (12 Sep 2025), and the five agricultural innovation initiatives launched in Al Ain
# (14 Dec 2026).
"""Article: farm licence in Al Ain - licensing plant, animal and economic activities on a farm, the conditions and the steps."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-farm-licence-economic-activities-guide",
    "title": "Farm Licence Al Ain: Economic Activities Guide | Al Ain Approval",
    "description": "Farm licence in Al Ain: which plant, animal and economic activities ADAFSA allows on farms, the planting and area conditions, and how to apply on TAMM.",
    "headline_lines": ("Farm licence in Al Ain:", "what you can add to your farm, and how."),
    "headline_plain": "Farm licence in Al Ain: which activities a farm can be licensed for, the conditions and the steps",
    "lead": "Al Ain has just launched five new initiatives in farming research, from desert fish farming to palm protection. If you own a farm and want to grow, add greenhouses or open it to visitors, here is how the farm licence works.",
    "excerpt": "Farm licence in Al Ain explained: the plant, animal and economic activities ADAFSA allows on farms, the planting and area conditions, and the steps to apply on TAMM.",
    "category": "Licensing", "category_slug": "licensing",
    "date": "2026-12-25", "read_minutes": 11,
    "hero_photo": "al-ain-farm-licence-economic-activities",
    "hero_alt": "Farm licence Al Ain - rows of vegetable crops on an oasis farm with a shade structure and visitor seating under desert cliffs",
    "card_photo": "al-ain-farm-licence-economic-activities",
    "card_alt": "Oasis farm with vegetable rows and a visitor shade area representing a farm licence in Al Ain",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do you need a farm licence in Al Ain?", "illustration": "environmental",
        "body": (
            "<p><strong>Short answer:</strong> Yes, if the farm is used for production or business. The Abu Dhabi Agriculture "
            "and Food Safety Authority (ADAFSA) sets which plant, animal and economic activities a farm can be licensed for, "
            "with conditions on how much of the farm is planted. Owners apply through TAMM, and any new building still needs "
            "municipal approval.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>A <strong>farm licence in Al Ain</strong> follows ADAFSA's rules, the same as anywhere in the emirate.</li>"
            "<li>Decision No. (5) of 2025 raised the list of economic activities allowed on farms to 145.</li>"
            "<li>For a plant activity, at least 25% of the farm must be planted, with minimum densities for palms and trees.</li>"
            "<li>Greenhouse vegetables must cover at least 10% of the farm to count as that activity.</li>"
            "<li>Animal production, including land-based aquaculture, is allowed where water is too scarce or salty for crops.</li>"
            "<li>Built-up area for economic activities must stay within the limit set by the competent authority.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "Why it matters now", "eyebrow": "In the news",
        "headline": "Why is farming in focus in Al Ain this month?", "illustration": "urban-planning",
        "body": (
            "<p>On 14 December 2026, the Abu Dhabi Media Office reported the launch in Al Ain of five initiatives to make the "
            "region a hub for farming innovation and food production. They are led by the International Affairs Office at the "
            "UAE Presidential Court with Silal's Innovation Oasis, CGIAR and other partners.</p>"
            "<table><thead><tr>" + TH + "Initiative</th>" + TH + "What it does</th></tr></thead><tbody>"
            "<tr><td>UAE-CGIAR Agri-Research Fund</td><td>Grants and research access, based at Silal's Innovation Oasis in Al Ain</td></tr>"
            "<tr><td>Al Ain Desert Aquaculture Partnership</td><td>Fish farming technology for desert conditions, with WorldFish</td></tr>"
            "<tr><td>Agriculture Innovation Programme</td><td>Desert and salt-tolerant food solutions, managed by ICBA</td></tr>"
            "<tr><td>Red Palm Weevil Technology Bundle</td><td>Sensing, AI and early detection to protect date palms</td></tr>"
            "<tr><td>Digital and Smart Agriculture Partnership</td><td>Digital farm systems with the Ministry of Climate Change and Environment</td></tr>"
            "</tbody></table>"
            "<p>The message for farm owners is that Al Ain wants its farms productive and modern. New technology will need new "
            "structures on some farms: shade houses, greenhouses, tanks, stores or small processing rooms. Before any of that, "
            "the farm's licence has to match what the owner wants to do.</p>"
        ),
    },
    {
        "id": "rules", "toc": "The rules", "eyebrow": "The framework",
        "headline": "Which rules decide what a farm can be licensed for?", "illustration": "noc",
        "body": (
            "<p>Three steps built the current framework. Each one widened what a farm owner may do, while keeping the farm a "
            "farm.</p>"
            "<table><thead><tr>" + TH + "Instrument</th>" + TH + "What it did</th></tr></thead><tbody>"
            "<tr><td>Board Resolution No. (3) of 2023</td><td>Set out economic activities allowed on farms</td></tr>"
            "<tr><td>ADAFSA decision, March 2024</td><td>Defined the plant and animal activities and their conditions</td></tr>"
            "<tr><td>Decision No. (5) of 2025</td><td>Added 74 activities, bringing the total to 145</td></tr>"
            "</tbody></table>"
            "<p>The 2023 resolution came from a committee formed under the Abu Dhabi Executive Office and led by ADAFSA, with "
            "the Department of Economic Development, the Department of Municipalities and Transport (DMT) and the Department of "
            "Culture and Tourism. That mix explains why a farm project can touch several authorities.</p>"
            "<p>Decision No. (5) of 2025, issued on 12 September 2025 by H.H. Sheikh Mansour bin Zayed Al Nahyan as Chairman of "
            "ADAFSA's Board, added activities in six groups: 41 in plant production, 9 supporting plant production, 8 food "
            "support services, 12 industrial support activities, 2 general support services and 2 recreational activities. "
            "The Media Office said the 2023 decision had already let 482 farms benefit: 333 new licences, 120 amended "
            "licences and 29 holiday home permits.</p>"
        ),
    },
    {
        "id": "plant", "toc": "Plant activities", "eyebrow": "Growing",
        "headline": "What are the conditions for plant activities?", "illustration": "environmental",
        "body": (
            "<p>ADAFSA's March 2024 decision set minimum standards so that a licensed plant activity is real farming, not a "
            "label. The headline condition is that at least 25% of the farm area must be planted to practise one plant "
            "production activity. Activities can be combined if each one meets its minimum.</p>"
            "<table><thead><tr>" + TH + "Plant activity</th>" + TH + "Condition reported</th></tr></thead><tbody>"
            "<tr><td>Fruit trees</td><td>One tree per 40 square metres</td></tr>"
            "<tr><td>Palm trees</td><td>One palm per 100 square metres</td></tr>"
            "<tr><td>Open-field vegetables</td><td>Winter and summer crops, two rotations a season</td></tr>"
            "<tr><td>Greenhouse vegetables</td><td>Mesh, plastic or glass houses covering at least 10% of the farm</td></tr>"
            "<tr><td>Fodder crops</td><td>Up to 40% of the area and no more than 10 dunums, with animals kept on the farm</td></tr>"
            "</tbody></table>"
            "<p>The fodder condition does not apply to farms irrigated with recycled water. These figures are from the Abu "
            "Dhabi Media Office summary of the decision. Check the current text with ADAFSA before you plan planting around "
            "them.</p>"
            "<p>For a typical Al Ain farm, the palm rule matters most. Many farms already have palms, so the question is "
            "whether the density and planted area meet the minimum, and whether the palms are healthy. The new red palm weevil "
            "tools launched this month are aimed at exactly that.</p>"
        ),
    },
    {
        "id": "animal", "toc": "Animal activities", "eyebrow": "Livestock and fish",
        "headline": "When can a farm be licensed for animals or fish?", "illustration": "building",
        "body": (
            "<p>The same decision allows animal production where water scarcity, or salinity above 10,000 parts per million, "
            "makes plant production impossible. The permitted animal activities are:</p>"
            "<ul>"
            "<li>sheep, camels and cows;</li>"
            "<li>poultry, in open or closed systems; and</li>"
            "<li>land-based aquaculture, meaning fish and crustaceans.</li>"
            "</ul>"
            "<p>ADAFSA must approve the species, and the animals must actually be on the farm. Land-based aquaculture is the "
            "one to watch in Al Ain, given the new desert aquaculture partnership. A fish farm needs tanks, water treatment, "
            "power and often shade or a closed building, so it is as much a building project as a farming one.</p>"
            "<p>Livestock plots in the livestock areas follow their own municipal rules on leases, timing and building limits. "
            "Our <a href=\"al-ain-livestock-farm-permit-guide.html\">Al Ain livestock farm permit guide</a> covers that "
            "route.</p>"
        ),
    },
    {
        "id": "economic", "toc": "Economic activities", "eyebrow": "Beyond farming",
        "headline": "Which economic activities can a farm add?", "illustration": "municipality",
        "body": (
            "<p>The economic activities list lets a working farm add related business. The 2025 decision grouped the new "
            "activities into plant production, support to plant production, food support services, industrial support, "
            "general support services and recreation. The Media Office release did not name each activity, so check the "
            "full list on TAMM or with ADAFSA before you plan.</p>"
            "<p>Two conditions run through the decision:</p>"
            "<ul>"
            "<li>the built-up area used for economic activities must not exceed the area set by the competent authority in "
            "the emirate; and</li>"
            "<li>the farm must be used for its designated purpose.</li>"
            "</ul>"
            "<p>In plain terms, the farm comes first. A farm shop, a packing room or a visitor area can sit alongside the "
            "farming, but cannot replace it. Activities may be practised by farm owners or by licensed establishments in Abu "
            "Dhabi.</p>"
            "<p>Visitor stays are a separate licence. If you want guests to sleep on the farm, read our "
            "<a href=\"al-ain-holiday-home-licence-guide.html\">holiday home licence guide</a>, which covers the DCT Abu "
            "Dhabi route.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Steps to apply", "eyebrow": "Step by step",
        "headline": "How do you get a farm licence in Al Ain?", "illustration": "noc",
        "body": (
            "<p>The order below is our recommendation, not an official procedure. Confirm the current route with ADAFSA and "
            "DMT.</p>"
            "<ol>"
            "<li><strong>Check the land.</strong> Confirm the farm's ownership or lease, its area and its designated use.</li>"
            "<li><strong>Measure what is planted.</strong> Count palms and trees and map the planted area against the 25% rule.</li>"
            "<li><strong>Test the water.</strong> Salinity and supply decide whether a plant or animal activity is possible.</li>"
            "<li><strong>Choose the activities.</strong> Pick the main farming activity first, then any economic activities.</li>"
            "<li><strong>Plan the structures.</strong> List greenhouses, stores, tanks, shade and rooms, and their built-up area.</li>"
            "<li><strong>Get building approvals.</strong> Permanent structures need municipal approval before they are built.</li>"
            "<li><strong>Apply on TAMM.</strong> ADAFSA encourages farm owners to submit licence applications through TAMM.</li>"
            "<li><strong>Meet the conditions.</strong> Plant to the minimums, keep animals on the farm and follow species approval.</li>"
            "<li><strong>Keep records.</strong> Planting plans, water tests and approvals in one file for inspections.</li>"
            "<li><strong>Review each year.</strong> Update the licence when you add or stop an activity.</li>"
            "</ol>"
        ),
    },
    {
        "id": "buildings", "toc": "Building on the farm", "eyebrow": "Structures",
        "headline": "Do greenhouses and farm buildings need a permit?", "illustration": "villa",
        "body": (
            "<p>The farm licence covers the activity. It does not approve buildings. Stores, staff rooms, processing rooms, "
            "fish tanks in a building, large shade structures and boundary walls are construction, and construction in Al Ain "
            "goes through Al Ain City Municipality and the building permit route on TAMM. Our "
            "<a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> and "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a> page explain the "
            "steps.</p>"
            "<p>Whether a light greenhouse or shade net needs a full permit depends on its size and fixing, and on the farm's "
            "terms. We have not seen a single published rule for every case, so ask the municipality before you order the "
            "frame. Remember the built-up limit: every permanent structure counts against it.</p>"
            "<p>Power and water connections, generators and fuel stores may also bring in the Al Ain Distribution Company and "
            "Civil Defence. See our <a href=\"../aadc-noc-al-ain.html\">AADC NOC</a> and "
            "<a href=\"../adcd-approval-al-ain.html\">Civil Defence approval</a> pages.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "environmental",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>A palm farm in Al Hayer.</strong> The owner has mature palms and wants to add a greenhouse for "
            "vegetables. They check that the palms meet the density rule, size the greenhouse to at least 10% of the farm, "
            "and ask the municipality whether the structure needs a building permit before ordering it.</p>"
            "<p><strong>A farm with salty water near Sweihan Road.</strong> The water test shows high salinity, so crops are "
            "hard to grow. The owner looks at land-based aquaculture, asks ADAFSA to approve the species and plans tanks, "
            "shade and power as a building project.</p>"
            "<p><strong>A family farm near Jebel Hafeet.</strong> The owners want a small farm shop for their dates. They keep "
            "the planting above the minimum, check that a shop is on the activity list and keep the shop's floor area within "
            "the built-up limit.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Licensing the side business first.</strong> The farming activity must be real before economic activities make sense.</li>"
            "<li><strong>Counting unplanted land.</strong> The 25% rule is about planted area, not owned area.</li>"
            "<li><strong>Building before asking.</strong> Stores, rooms and big shade structures need approval first.</li>"
            "<li><strong>Going over the built-up limit.</strong> Every permanent structure counts.</li>"
            "<li><strong>Keeping animals without species approval.</strong> ADAFSA approves the species.</li>"
            "<li><strong>Mixing licences.</strong> Overnight guests need a DCT holiday home licence, not only a farm licence.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should owners, tenants and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Farm owners</strong> should map what is planted, test the water and decide on the main activity "
            "before spending on structures.</p>"
            "<p><strong>Tenants and operators</strong> of farms should check that the lease allows the activity and that the "
            "owner agrees in writing, then apply as a licensed establishment where the rules allow.</p>"
            "<p><strong>Contractors</strong> building greenhouses, tanks and farm buildings should ask for the farm licence "
            "and the building approval before they mobilise, and keep the approvals for the owner's file.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Greenhouses, fish tanks, stores and processing rooms need structural, MEP and site design before any permit. "
            "Our parent firm, <a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; "
            "Partners Engineering Consultancy in Abu Dhabi</a>, provides architectural, structural and MEP design, authority "
            "submissions and site supervision. It has delivered more than 2,500 projects in over 15 countries. For help with "
            "choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">Das And "
            "Partners: engineering consultants in Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Farm ownership or lease and designated use checked",
    "Planted area mapped against the 25% rule",
    "Palm and tree densities counted",
    "Water supply and salinity tested",
    "Main farming activity chosen",
    "Economic activities checked on the official list",
    "Structures listed with their built-up area",
    "Building approval from the municipality",
    "Licence application on TAMM",
    "Records kept for inspections",
]

FAQ = [
    ("Who issues a farm licence in Al Ain?",
     "Farm activities across Abu Dhabi, including Al Ain, follow the rules of the Abu Dhabi Agriculture and Food Safety "
     "Authority (ADAFSA). ADAFSA encourages farm owners to submit licence applications through TAMM."),
    ("How many economic activities are allowed on farms in Abu Dhabi?",
     "Decision No. (5) of 2025 added 74 activities to the list under Decision No. (3) of 2023, bringing the total to 145, "
     "across plant production, support services, food, industrial support and recreation."),
    ("How much of my farm must be planted?",
     "ADAFSA's 2024 decision, as reported by the Abu Dhabi Media Office, requires at least 25% of the farm area to be "
     "planted to practise one plant production activity, with minimum densities for fruit trees and palms."),
    ("Can I keep fish on my farm in Al Ain?",
     "Land-based aquaculture of fish and crustaceans is a permitted animal activity where water scarcity or salinity above "
     "10,000 ppm prevents crops. ADAFSA must approve the species, and the animals must be on the farm."),
    ("Do I need a permit to build a greenhouse on my farm?",
     "Greenhouse vegetables are a licensed activity, but structures are approved separately. Permanent buildings need "
     "municipal approval. Ask Al Ain City Municipality whether your greenhouse design needs a building permit before you "
     "order it."),
    ("Can I host guests overnight on my farm?",
     "Overnight stays need a holiday home licence from the Department of Culture and Tourism - Abu Dhabi, in addition to "
     "the farm's own licence and permitted uses."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/economy/abu-dhabi-agriculture-and-food-safety-authority-identifies-plant-and-animal-activities-for-engaging-in-economic-activities-on-farms/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: ADAFSA identifies plant and animal activities for economic activities on farms (10 March 2024)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/government-affairs/mansour-bin-zayed-issues-decision-approving-74-new-economic-activities-on-agricultural-land/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Decision No. (5) of 2025 approving 74 new economic activities on agricultural land (12 September 2025)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/economy/hazza-bin-zayed-witnesses-launch-of-five-initiatives-strengthening-al-ain-regions-position-as-a-leading-hub-for-agricultural-innovation-and-excellence-in-food-production/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: five initiatives launched to strengthen Al Ain as a hub for agricultural innovation (14 December 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm the current activity list, conditions and fees '
    'with ADAFSA and Al Ain City Municipality before you plant, build or apply.</p>'
    '<p><em>Last updated: 25 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Farm licence checklist", CHECKLIST,
        cta_text="Talk to our team about greenhouses, farm buildings and the approvals they need before you build on your Al Ain farm.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="environmental",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Farm licence:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
