# General guidance; no fees, fines or dates beyond what the sources state, no promises. Facts from the Abu Dhabi Media Office
# release on the Department of Health - Abu Dhabi regulations for public health pest control services (21 Dec 2026), The
# National's report of the same rules (22 Dec 2026), and the Media Office release on ADPHC taking over public health pest
# control from Tadweer (6 May 2024).
"""Article: pest control permit in Al Ain - the new DoH Abu Dhabi rules for pest control companies and what they mean."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-pest-control-permit-guide",
    "title": "Pest Control Permit Al Ain: New DoH Rules | Al Ain Approval",
    "description": "Pest control permit in Al Ain: the new Department of Health rules for pest control companies, staff certificates, pesticide storage and records.",
    "headline_lines": ("Pest control permit in Al Ain:", "the new rules, and who they affect."),
    "headline_plain": "Pest control permit in Al Ain: the new Department of Health rules for pest control companies and what they mean for building owners",
    "lead": "Abu Dhabi has issued new rules for public health pest control services. If you run a pest control company in Al Ain, or you hire one for a building, a farm or a hotel, here is what changes.",
    "excerpt": "Pest control permit in Al Ain explained: the new DoH Abu Dhabi rules, ADPHC permits, staff certificates of conformity, pesticide storage and records, and the six-month window to comply.",
    "category": "Licensing", "category_slug": "licensing",
    "date": "2026-12-28", "read_minutes": 11,
    "hero_photo": "al-ain-pest-control-permit",
    "hero_alt": "Pest control permit Al Ain - a cockroach on cracked concrete, the kind of pest licensed pest control companies treat in buildings",
    "card_photo": "al-ain-pest-control-permit",
    "card_alt": "Cockroach on a cracked concrete floor representing a pest control permit in Al Ain",
})

TH = '<th style="background:#fff;color:#1f1f1f">'

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do pest control companies in Al Ain need a permit?", "illustration": "environmental",
        "body": (
            "<p><strong>Short answer:</strong> Yes. Under new rules from the Department of Health - Abu Dhabi (DoH), a "
            "<strong>pest control permit in Al Ain</strong> is issued by the Abu Dhabi Public Health Centre (ADPHC) with "
            "the relevant authorities. Companies also need their licences, certified staff and proper pesticide records. "
            "Existing providers have six months from the effective date to comply.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>The rules apply across the emirate of Abu Dhabi, so they cover Al Ain as well as Abu Dhabi city.</li>"
            "<li>ADPHC issues permits for public health pest control services, working with other authorities.</li>"
            "<li>Staff must hold certificates of conformity from the Abu Dhabi Quality and Conformity Council (QCC).</li>"
            "<li>Banned, unregistered, adulterated, damaged or counterfeit pesticides are prohibited.</li>"
            "<li>Companies must register in ADPHC's data system, keep pesticide records and report infestations.</li>"
            "<li>Building owners should check that their contractor holds a valid permit before work starts.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "What changed", "eyebrow": "In the news",
        "headline": "What did Abu Dhabi announce in December 2026?", "illustration": "noc",
        "body": (
            "<p>On 21 December 2026, the Abu Dhabi Media Office reported that DoH had issued new regulations for public "
            "health pest control services. The stated aims are to prevent disease, protect community health and reduce "
            "the environmental risks of pests and of pesticide misuse. The National reported the same rules the next "
            "day.</p>"
            "<p>The regulations do four main things:</p>"
            "<table><thead><tr>" + TH + "Area</th>" + TH + "What the rules cover</th></tr></thead><tbody>"
            "<tr><td>Permits</td><td>ADPHC issues permits for public health pest control services</td></tr>"
            "<tr><td>People</td><td>Certified, trained staff with QCC certificates of conformity</td></tr>"
            "<tr><td>Pesticides</td><td>Use, distribution, transport, storage and safe disposal</td></tr>"
            "<tr><td>Oversight</td><td>Data registration, records, reporting, advertising and penalties</td></tr>"
            "</tbody></table>"
            "<p>The rules also set out how violations are settled, how penalties are appealed, and fees for issuing and "
            "renewing permits. The release did not state the fee or fine amounts, or the date the decision takes effect. "
            "Check those with ADPHC before you budget or plan.</p>"
        ),
    },
    {
        "id": "who", "toc": "Who is affected", "eyebrow": "Scope",
        "headline": "Who do the new pest control rules affect in Al Ain?", "illustration": "municipality",
        "body": (
            "<p>The rules are written for providers of public health pest control services. In practice they reach "
            "everyone who buys those services too.</p>"
            "<table><thead><tr>" + TH + "Who</th>" + TH + "Why it matters to them</th></tr></thead><tbody>"
            "<tr><td>Pest control companies</td><td>Permit, certified staff, records and reporting</td></tr>"
            "<tr><td>Building and facility managers</td><td>They hire the provider and keep the service file</td></tr>"
            "<tr><td>Hotels, restaurants and food outlets</td><td>Pests are an inspection risk for their own licences</td></tr>"
            "<tr><td>Farm and villa owners</td><td>Snakes, scorpions and rodents are common requests</td></tr>"
            "<tr><td>Contractors</td><td>Site camps, stores and new buildings need pest control too</td></tr>"
            "</tbody></table>"
            "<p>Note the word <em>public health</em>. These rules deal with pests that affect people, such as mosquitoes, "
            "flies, rodents and cockroaches. Pest control on crops is a separate agricultural matter. If your question is "
            "about spraying palms or vegetables on a farm, speak to the Abu Dhabi Agriculture and Food Safety Authority "
            "(ADAFSA) as well.</p>"
        ),
    },
    {
        "id": "adphc", "toc": "ADPHC's role", "eyebrow": "The regulator",
        "headline": "What does ADPHC do in pest control?", "illustration": "environmental",
        "body": (
            "<p>ADPHC took over public health pest control in May 2024. Before that, the service sat with the Abu Dhabi "
            "Waste Management Company (Tadweer Group), which kept its waste role. According to the Media Office release at "
            "the time, ADPHC:</p>"
            "<ul>"
            "<li>handles requests and reports about pests in homes, public areas and facilities;</li>"
            "<li>oversees permits for pest control activities across the emirate; and</li>"
            "<li>manages the regulation and distribution of pesticides.</li>"
            "</ul>"
            "<p>The pests named were disease carriers, such as mosquitoes, flies, rodents and ticks, and dangerous pests, "
            "such as snakes, scorpions, spiders and wasps. Individuals, farms and homeowners can call the Government "
            "Contact Centre on 800555 or raise a request through TAMM.</p>"
            "<p>The December 2026 rules build on that. They turn ADPHC's oversight into a clear set of duties for private "
            "providers, with a permit at the centre.</p>"
        ),
    },
    {
        "id": "requirements", "toc": "Company requirements", "eyebrow": "For providers",
        "headline": "What must a pest control company have under the new rules?", "illustration": "noc",
        "body": (
            "<p>Here is what the official release lists, in plain terms. The exact wording, forms and fees will be in the "
            "regulation text and on ADPHC's channels.</p>"
            "<table><thead><tr>" + TH + "Requirement</th>" + TH + "What it means</th></tr></thead><tbody>"
            "<tr><td>Licences and approvals</td><td>The trade licence plus the ADPHC permit for the service</td></tr>"
            "<tr><td>Certified staff</td><td>QCC certificates of conformity for employees</td></tr>"
            "<tr><td>Training</td><td>Accredited professional training and qualifications</td></tr>"
            "<tr><td>Data system</td><td>Register and keep details current in ADPHC's system</td></tr>"
            "<tr><td>Records</td><td>Keep records of pesticide distribution</td></tr>"
            "<tr><td>Reports</td><td>Report infested areas and the control programmes used</td></tr>"
            "</tbody></table>"
            "<p>Two points stand out. First, the duty is on the company and on its people: an unqualified technician is a "
            "violation in itself. Second, the reporting duty means ADPHC will see where infestations are and how they are "
            "treated. That data feeds back into public health planning.</p>"
        ),
    },
    {
        "id": "pesticides", "toc": "Pesticide storage", "eyebrow": "Handling",
        "headline": "How must pesticides be stored, moved and disposed of?", "illustration": "civil-defense",
        "body": (
            "<p>The rules cover the whole life of a pesticide: use, distribution, transport, storage and safe disposal. "
            "The release did not give technical limits, so we will not invent any. Instead, here is how a careful company "
            "should approach it.</p>"
            "<ul>"
            "<li><strong>Buy only registered products.</strong> Banned, unregistered, adulterated, damaged or counterfeit "
            "pesticides are prohibited, so keep supplier invoices and product registration details.</li>"
            "<li><strong>Store in a proper room.</strong> A chemical store is part of the premises. Its ventilation, "
            "spill control, fire safety and access should be designed, not improvised.</li>"
            "<li><strong>Transport safely.</strong> Keep products sealed, labelled and separated from people and food in "
            "vehicles.</li>"
            "<li><strong>Dispose of waste properly.</strong> Empty containers and leftovers need a safe disposal route, "
            "never general waste or drains.</li>"
            "</ul>"
            "<p>The store is where engineering meets licensing. If you are setting up or moving premises in Al Ain, ask "
            "Abu Dhabi Civil Defence what it needs for a chemical store before you sign the lease. Our "
            "<a href=\"../adcd-approval-al-ain.html\">Civil Defence approval in Al Ain</a> page explains the route.</p>"
        ),
    },
    {
        "id": "advertising", "toc": "Advertising rules", "eyebrow": "Marketing",
        "headline": "Can pest control companies still advertise freely?", "illustration": "building-entrance",
        "body": (
            "<p>No. The rules regulate advertising of pesticides and pest control services, so that the public gets "
            "accurate information. Advertising in breach of the approved requirements is listed as a violation.</p>"
            "<p>In practice, keep claims factual. Say which pests you treat and that you are permitted. Avoid promises "
            "about results, safety or speed that you cannot prove. Check flyers, vehicle graphics, websites and social "
            "posts. If your shopfront sign needs changing as well, our <a href=\"al-ain-shop-sign-permit-guide.html\">Al Ain "
            "shop sign permit guide</a> covers the municipal side.</p>"
        ),
    },
    {
        "id": "steps", "toc": "Steps to comply", "eyebrow": "Step by step",
        "headline": "How should a pest control company in Al Ain get ready?", "illustration": "noc",
        "body": (
            "<p>The order below is our recommendation, not an official procedure. Confirm the current route, documents and "
            "fees with ADPHC.</p>"
            "<ol>"
            "<li><strong>Read the regulation.</strong> Get the official text and note the effective date.</li>"
            "<li><strong>Mark the deadline.</strong> Count six months from the effective date and plan back from it.</li>"
            "<li><strong>Check the trade licence.</strong> Make sure the licensed activity matches the work you do.</li>"
            "<li><strong>List your staff.</strong> Note who holds a QCC certificate of conformity and who still needs one.</li>"
            "<li><strong>Book training.</strong> Use accredited courses and keep the certificates on file.</li>"
            "<li><strong>Audit your products.</strong> Remove anything unregistered, damaged or of unknown origin.</li>"
            "<li><strong>Review the store.</strong> Check the chemical room, vehicles and disposal route.</li>"
            "<li><strong>Register in the data system.</strong> Enter and update company details in ADPHC's system.</li>"
            "<li><strong>Set up records.</strong> Log pesticide distribution and each control programme.</li>"
            "<li><strong>Apply for the permit.</strong> Submit through the channel ADPHC names, with the fees it sets.</li>"
            "</ol>"
        ),
    },
    {
        "id": "owners", "toc": "For building owners", "eyebrow": "Hiring a provider",
        "headline": "What should building owners check before hiring pest control?", "illustration": "building",
        "body": (
            "<p>Owners and facility managers carry the risk if a pest problem leads to a complaint or a failed inspection. "
            "A short check protects them.</p>"
            "<table><thead><tr>" + TH + "Check</th>" + TH + "Ask for</th></tr></thead><tbody>"
            "<tr><td>Permit</td><td>A copy of the ADPHC permit and the trade licence</td></tr>"
            "<tr><td>Staff</td><td>Proof that technicians are certified</td></tr>"
            "<tr><td>Products</td><td>Names of the pesticides used and their registration</td></tr>"
            "<tr><td>Reports</td><td>A service report after every visit</td></tr>"
            "</tbody></table>"
            "<p>Good design also cuts pest risk. Sealed service penetrations, tight doors, screened openings, well-planned "
            "refuse rooms and drainage that does not hold water all make a building harder for pests to use. These are "
            "design choices, and they are cheaper on the drawings than after handover.</p>"
            "<p>For a new building, the design goes through the building permit route on TAMM and Al Ain City Municipality. "
            "See our <a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> and our "
            "<a href=\"../al-ain-city-municipality-approval.html\">Al Ain City Municipality approval</a> page.</p>"
        ),
    },
    {
        "id": "scenarios", "toc": "Worked examples", "eyebrow": "In practice",
        "headline": "What does this look like in practice?", "illustration": "villa",
        "body": (
            "<p>These examples are illustrations, not advice on a specific case.</p>"
            "<p><strong>A small pest control company in Al Ain industrial area.</strong> It has six technicians and a "
            "store behind its office. The owner lists who holds a certificate of conformity, books training for the rest, "
            "clears out old stock with no clear origin and asks Civil Defence what the store needs. Then it registers in "
            "ADPHC's system and applies for the permit well before the six months run out.</p>"
            "<p><strong>A hotel near Jebel Hafeet.</strong> The facilities manager asks the current contractor for its "
            "permit and staff certificates, and adds a clause to the contract requiring both to stay valid. Service "
            "reports go into the hotel's inspection file.</p>"
            "<p><strong>A family farm near Al Hayer.</strong> Scorpions and rodents are a problem near the store and the "
            "majlis. The owners use the TAMM request route or a permitted company, and keep crop spraying as a separate "
            "matter under ADAFSA's rules.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common mistakes?", "illustration": "structural-evaluation",
        "body": (
            "<ul>"
            "<li><strong>Waiting for the last month.</strong> Training and certificates take time to arrange.</li>"
            "<li><strong>Assuming the trade licence is enough.</strong> The service permit and certified staff are separate duties.</li>"
            "<li><strong>Keeping old stock.</strong> Unregistered or damaged products are prohibited, even if they were bought years ago.</li>"
            "<li><strong>No records.</strong> Distribution records and reports are now part of the rules.</li>"
            "<li><strong>Overselling in adverts.</strong> Advertising must be accurate and within the approved requirements.</li>"
            "<li><strong>Hiring on price alone.</strong> Owners should check the permit before they sign.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should companies, owners and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Pest control companies</strong> should get the regulation text, set their deadline and start on "
            "staff certificates and stock audits now.</p>"
            "<p><strong>Owners and facility managers</strong> should ask their provider for the permit and certificates, "
            "and update contracts at renewal.</p>"
            "<p><strong>Contractors</strong> should use permitted providers for site camps and stores, and keep pest "
            "control in mind when they build service openings, refuse rooms and drainage.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>A pest control company's premises need a safe chemical store, and every building needs details that keep "
            "pests out. Our parent firm, <a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">"
            "DAS &amp; Partners Engineering Consultancy in Abu Dhabi</a>, provides architectural, structural and MEP design, "
            "authority submissions and site supervision. It has delivered more than 2,500 projects in over 15 countries. "
            "For help with choosing a consultant, see <a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">"
            "Das And Partners: engineering consultants in Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Official regulation text and effective date obtained",
    "Six-month compliance deadline set",
    "Trade licence activity checked",
    "Staff certificates of conformity listed",
    "Accredited training booked and filed",
    "Unregistered or damaged products removed",
    "Chemical store, vehicles and disposal route reviewed",
    "Company registered in ADPHC's data system",
    "Pesticide and treatment records set up",
    "ADPHC permit applied for",
]

FAQ = [
    ("Who issues a pest control permit in Al Ain?",
     "Under the Department of Health - Abu Dhabi regulations announced in December 2026, the Abu Dhabi Public Health "
     "Centre (ADPHC), working with the relevant authorities, issues permits for public health pest control services "
     "across the emirate, including Al Ain."),
    ("How long do pest control companies have to comply?",
     "The official release says establishments have six months from the decision's effective date to meet the "
     "requirements. The release did not state the effective date, so confirm it with ADPHC."),
    ("Do pest control technicians need a certificate?",
     "Yes. Employees must hold certificates of conformity from the Abu Dhabi Quality and Conformity Council and have "
     "accredited professional training and qualifications."),
    ("Which pesticides are not allowed?",
     "The regulations prohibit using or distributing banned, unregistered, adulterated, damaged or counterfeit "
     "pesticides. They also cover transport, storage and safe disposal."),
    ("What are the fines for breaking the pest control rules?",
     "Penalties depend on the nature and recurrence of the violation, such as working without a permit or with "
     "uncertified staff. The release did not publish the amounts; ADPHC can confirm them."),
    ("How can a resident in Al Ain report pests?",
     "Individuals, farms and homeowners can call the Government Contact Centre on 800555 or submit a request through "
     "TAMM, according to the Abu Dhabi Media Office."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/health/department-of-health-abu-dhabi-issues-new-regulations-governing-public-health-pest-control-services-to-safeguard-community-wellbeing/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Department of Health - Abu Dhabi issues new regulations governing public health pest control services (21 December 2026)</a></li>'
    '<li><a href="https://www.mediaoffice.abudhabi/en/health/abu-dhabi-public-health-centre-expands-services-to-include-public-health-pest-control/" rel="noopener" target="_blank">'
    'Abu Dhabi Media Office: Abu Dhabi Public Health Centre expands services to include public health pest control (6 May 2024)</a></li>'
    '<li><a href="https://thenationalnews.com/news/uae/2026/12/22/abu-dhabi-announces-new-pest-control-rules-to-protect-public-health" rel="noopener" target="_blank">'
    'The National: Abu Dhabi announces new pest control rules to protect public health (22 December 2026)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm the regulation text, effective date, fees and '
    'penalties with the Abu Dhabi Public Health Centre before you apply or sign a contract.</p>'
    '<p><em>Last updated: 28 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Pest control permit checklist", CHECKLIST,
        cta_text="Talk to our team about chemical stores, premises approvals and building details that keep pests out in Al Ain.",
        cta_eyebrow="Get in touch", further_reading=True, cta_illustration="environmental",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Pest control permit:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
