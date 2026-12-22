# General guidance; no fees beyond what the authority states, no durations beyond the authority's wording, no promises. Facts from the
# DMT Commercial Signage Regulations (version 5.0), the Al Ain Municipality storefront campaign item on the DMT website (3 Aug 2024),
# the ADDED H1 2026 Al Ain licence figures (Zawya, Gulf News), the Abu Dhabi Civil Defence illuminated-sign fine (Gulf News, 4 Jul 2026)
# and the DMT signboard and facade fines under Law No. 2 of 2012 (Khaleej Times, 22 Mar and 25 May 2025).
"""Article: Al Ain shop sign permit - DMT signage rules, sign positions, Civil Defence approval for lit signs and fines."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "al-ain-shop-sign-permit-guide",
    "title": "Al Ain Shop Sign Permit Guide 2027 | Al Ain Approval",
    "description": "Al Ain shop sign permit guide: the six sign types DMT allows, where each can go, when lit signs need Civil Defence approval and the fines to avoid.",
    "headline_lines": ("Al Ain shop sign permit:", "what to check before you install."),
    "headline_plain": "Al Ain shop sign permit: the sign types, positions, approvals and fines every new business should know",
    "lead": "New business licences in Al Ain are rising fast, and every new shop needs a sign. Here is how an Al Ain shop sign permit works, from the DMT signage rules to Civil Defence approval for lit signs.",
    "excerpt": "Al Ain shop sign permit explained: the six sign types DMT allows, where each can go on a building, when a lit sign needs Civil Defence approval and the fines for unpermitted signs.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-22", "read_minutes": 11,
    "hero_photo": "al-ain-shop-sign-permit",
    "hero_alt": "Al Ain shop sign permit - raised 3D letters on a white fascia sign panel above a shopfront",
    "card_photo": "al-ain-shop-sign-permit",
    "card_alt": "Fascia shop sign with raised 3D letters representing an Al Ain shop sign permit",
})

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "Do you need an Al Ain shop sign permit?", "illustration": "municipality",
        "body": (
            "<p><strong>Yes.</strong> A commercial sign on a building needs a permit before it goes up. The Department of "
            "Municipalities and Transport (DMT) sets the sign type, size and position. Signs without a permit, or with an expired "
            "one, are fined. Illuminated signs on facades or rooftops also need prior Civil Defence approval.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>DMT allows six types of commercial sign. Anything else needs a special case approval.</li>"
            "<li>Your position in the building decides where the sign can go: fascia, parapet, mezzanine or building top.</li>"
            "<li>All wiring and lighting must sit inside the sign. No exposed bulbs.</li>"
            "<li>Phone numbers and websites may take up only 10 per cent of the sign.</li>"
            "<li>A sign without a valid permit can be fined Dh2,000, rising to Dh8,000 for repeat offences.</li>"
            "<li>An illuminated board on a facade or rooftop without prior Civil Defence approval can be fined Dh10,000.</li>"
            "</ul>"
        ),
    },
    {
        "id": "news", "toc": "Why it matters now", "eyebrow": "In the news",
        "headline": "Why are shop signs in focus in Al Ain?", "illustration": "urban-planning",
        "body": (
            "<p>Al Ain is opening businesses at a fast pace. The Abu Dhabi Department of Economic Development (ADDED) reported "
            "2,225 new economic licences in Al Ain in the first half of 2026. That is up 35 per cent. Construction alone added "
            "698 new licences, up 178 per cent. The figures were shared at the Al Ain Future Business Forum 2026.</p>"
            "<table><thead><tr><th style=\"background:#fff;color:#1f1f1f\">Date</th><th style=\"background:#fff;color:#1f1f1f\">What was published</th><th style=\"background:#fff;color:#1f1f1f\">What it means</th></tr></thead><tbody>"
            "<tr><td>3 August 2024</td><td>Al Ain Municipality and DED storefront campaign</td><td>Unapproved signs were cited</td></tr>"
            "<tr><td>March 2025</td><td>DMT facade change fines</td><td>Lighting and fixtures need a licence</td></tr>"
            "<tr><td>May 2025</td><td>DMT signboard fines</td><td>Dh2,000 to Dh8,000 without a permit</td></tr>"
            "<tr><td>July 2026</td><td>Civil Defence illuminated board fine</td><td>Dh10,000 without approval</td></tr>"
            "<tr><td>First half of 2026</td><td>ADDED licence figures</td><td>2,225 new licences in Al Ain</td></tr>"
            "</tbody></table>"
            "<p>The storefront campaign ran in downtown Al Ain with the Department of Economic Development. It targeted "
            "promotional signs shown without approval, flags and banners that spoil the street, and unauthorised changes to "
            "building facades. Violations and warnings were issued.</p>"
            "<p>The message for a new business is simple. Your trade licence lets you trade. It does not let you fix a sign "
            "to the building. That needs its own approval.</p>"
        ),
    },
    {
        "id": "sign-types", "toc": "Permitted sign types", "eyebrow": "The rules",
        "headline": "Which sign types does DMT allow?", "illustration": "building",
        "body": (
            "<p>The DMT Commercial Signage Regulations apply across the Emirate of Abu Dhabi, including Al Ain. They define a "
            "commercial sign as a permanent sign on a building that advertises a business inside that building. Their aims are "
            "to raise quality, cut visual clutter, protect the building's architecture and improve how streets look.</p>"
            "<p>Six sign types are permitted. The first three are the main ground-floor signs. The others are mostly used at "
            "mezzanine level or as extra signs.</p>"
            "<table><thead><tr><th style=\"background:#fff;color:#1f1f1f\">Sign type</th><th style=\"background:#fff;color:#1f1f1f\">What it is</th></tr></thead><tbody>"
            "<tr><td>3D stencil cut</td><td>Letters at least 0.5 cm deep cut into a background plate</td></tr>"
            "<tr><td>3D with background</td><td>3D letters mounted on a background panel</td></tr>"
            "<tr><td>3D without background</td><td>3D letters fixed straight onto the building</td></tr>"
            "<tr><td>Internal window sign</td><td>Internally lit 3D letters inside a window</td></tr>"
            "<tr><td>Banner</td><td>A sign shown at right angles to the building</td></tr>"
            "<tr><td>Projecting sign</td><td>Letters on a background, at right angles to the building</td></tr>"
            "</tbody></table>"
            "<p>Signs that do not fit these types are not automatically banned. Artistic signs and heritage signs can be "
            "considered, subject to approval by the municipality and the Department of Economic Development. Expect more "
            "questions and a longer review if you go down this route.</p>"
        ),
    },
    {
        "id": "position", "toc": "Where your sign can go", "eyebrow": "Position",
        "headline": "Where can your sign go on the building?", "illustration": "building-entrance",
        "body": (
            "<p>Where your business sits in the building decides where its sign may go. "
            "A clinic on the first floor cannot simply copy the sign of the shop below.</p>"
            "<table><thead><tr><th style=\"background:#fff;color:#1f1f1f\">Your unit</th><th style=\"background:#fff;color:#1f1f1f\">Sign location</th><th style=\"background:#fff;color:#1f1f1f\">Key rule</th></tr></thead><tbody>"
            "<tr><td>Ground floor shop</td><td>Fascia</td><td>Use it if it is 80 cm or taller</td></tr>"
            "<tr><td>Ground floor shop</td><td>Parapet</td><td>Only if the fascia is under 80 cm</td></tr>"
            "<tr><td>Mezzanine</td><td>Mezzanine zone</td><td>Max 2 m high, 20 cm above the parapet sign</td></tr>"
            "<tr><td>Anchor tenant</td><td>Building top</td><td>Max 2 m high and 75% of the width</td></tr>"
            "<tr><td>Upper floor office</td><td>Building entrance</td><td>Max 0.56 square metres</td></tr>"
            "</tbody></table>"
            "<p><strong>Ground floor.</strong> The fascia is the strip between the top of the door and the next floor. The "
            "parapet is the slab between the ground floor and the floor above. If both are under 80 cm, use 3D letters without "
            "background on the parapet, or a stencil cut or sticker on the fascia. A glass shopfront with no fascia needs its "
            "sign at least 2.5 metres above the ground.</p>"
            "<p><strong>Mezzanine.</strong> A banner or projecting sign is only allowed for a medical clinic, salon, health "
            "club, or a business type the Department of Economic Development decides. Other mezzanine businesses use the "
            "mezzanine signage zone or an internal window sign.</p>"
            "<p><strong>Building top.</strong> Only one sign per elevation, only for the anchor tenant, and only a business "
            "name, building name or logo. In practice the landlord controls this space, so ask before you design it.</p>"
            "<p><strong>Building entrance.</strong> Businesses on upper floors can show a small sign at the entrance. Examples "
            "of the allowed size are 75 x 75 cm, 85 x 65 cm or 1 m x 50 cm.</p>"
        ),
    },
    {
        "id": "design", "toc": "Design details", "eyebrow": "Design",
        "headline": "What must the sign itself look like?", "illustration": "structural-evaluation",
        "body": (
            "<p>The general rules apply to every commercial sign, on both commercial and industrial buildings. They cover "
            "three things: placement, components and content.</p>"
            "<p><strong>Placement.</strong> Mount the sign directly against the building. If the shopfront is set back in a "
            "recess, the sign must be flush with the building. In a colonnade, it goes between the columns. No sign may cover "
            "a major architectural feature. No sign may block views into or out of the shop, although glass fascias are "
            "excluded from this rule. All signs in one signage zone should match in height and position.</p>"
            "<p><strong>Components.</strong> All cables, wires, lights and electrical parts must be inside the sign. Cables to "
            "the sign must be hidden in the wall or in a neat conduit that fits the building's design. No bulbs may stick out "
            "or be exposed. Only 3D letters without background and banners may be lit from outside, and the light fittings "
            "may not project more than 15 cm from the sign.</p>"
            "<p><strong>Content.</strong> A sign may show phone numbers or websites, but only on 10 per cent of the sign "
            "area. A second language in Latin letters is allowed, and so is a business logo. No part of the sign may "
            "advertise third-party products.</p>"
            "<p>In Al Ain, the look of the street also matters. The <a href=\"emirate-dna-al-ain-architecture-guide.html\">"
            "Emirate DNA guide</a> explains how the emirate is thinking about facades and urban identity. A sign that respects "
            "the building is easier to approve.</p>"
        ),
    },
    {
        "id": "special-cases", "toc": "Villas and malls", "eyebrow": "Special cases",
        "headline": "What if your business is in a villa or a mall?", "illustration": "villa",
        "body": (
            "<p>The regulations have separate sections for these buildings. Check yours before you order anything.</p>"
            "<p><strong>Commercial villas.</strong> A business with its own entrance to a villa may have one sign along a "
            "street frontage. It can go on the top or body of the villa, up to 3.75 square metres. Or it can go on the "
            "boundary wall, up to 1.5 square metres. Example sizes are 1 m x 3.75 m on the villa, or 2 m x 75 cm on the "
            "wall.</p>"
            "<p><strong>Retail malls.</strong> The mall owner or management defines all signage zones on the facade first. The "
            "total signage zones may not exceed 20 per cent of a facade. The mall then makes a submission to the Department of "
            "Economic Development with elevations and a table of each zone, its size and its sign type. A tenant in a mall "
            "works inside that approved scheme. On mall facades of 15 metres or less, each sign may be up to 6 square metres "
            "with letters no taller than 1 metre.</p>"
        ),
    },
    {
        "id": "process", "toc": "How to get the permit", "eyebrow": "Step by step",
        "headline": "How do you get a shop sign permit in Al Ain?", "illustration": "noc",
        "body": (
            "<p>Service names and document lists change, so confirm the current application route with Al Ain City "
            "Municipality or on TAMM before you apply. The steps below are the order we recommend, whichever channel you "
            "use.</p>"
            "<ol>"
            "<li><strong>Licence first.</strong> Make sure your trade licence is active and shows the business name exactly as "
            "it will appear on the sign. Our <a href=\"trade-license-renewal-guide-2026.html\">trade licence renewal guide</a> "
            "covers the licence side.</li>"
            "<li><strong>Check the lease and the landlord.</strong> Read your tenancy contract for signage terms. Ask the "
            "landlord in writing which signage zone is yours.</li>"
            "<li><strong>Survey and choose.</strong> Measure and photograph the facade. Use the position table above to pick a "
            "permitted sign type.</li>"
            "<li><strong>Prepare the drawing.</strong> Show the sign on the elevation with its size, materials, fixing and "
            "lighting. Mark where cables run.</li>"
            "<li><strong>Apply and wait.</strong> Submit through the channel the municipality confirms. Do not install while "
            "the application is pending.</li>"
            "<li><strong>Lit sign? Add Civil Defence.</strong> If the board is illuminated on a facade or rooftop, get the "
            "Civil Defence approval as well. Our <a href=\"../adcd-approval-al-ain.html\">ADCD approval page</a> explains that "
            "side.</li>"
            "<li><strong>Install and keep records.</strong> Use a sign contractor who follows the approved drawing. Keep the "
            "permit and note its expiry date.</li>"
            "</ol>"
            "<p>If your sign is part of a wider fit-out or facade change, it may sit inside a bigger building permit. See our "
            "<a href=\"../tamm-building-permit-al-ain.html\">TAMM building permit guide</a> for how those applications work.</p>"
        ),
    },
    {
        "id": "fines", "toc": "Fines", "eyebrow": "Penalties",
        "headline": "What happens if you put up a sign without a permit?", "illustration": "civil-defense",
        "body": (
            "<p>Three sets of rules can catch an unapproved sign. Two come from DMT under Law No. 2 of 2012 on the look of "
            "public spaces. The third comes from Civil Defence.</p>"
            "<table><thead><tr><th style=\"background:#fff;color:#1f1f1f\">Violation</th><th style=\"background:#fff;color:#1f1f1f\">Fine</th><th style=\"background:#fff;color:#1f1f1f\">Authority</th></tr></thead><tbody>"
            "<tr><td>Sign with no permit or an expired permit</td><td>Dh2,000, then Dh4,000, then Dh8,000</td><td>DMT</td></tr>"
            "<tr><td>Unlicensed changes to a facade, such as lighting works</td><td>Dh1,000, then Dh2,000, then Dh4,000</td><td>DMT</td></tr>"
            "<tr><td>Illuminated board on a facade or rooftop without approval</td><td>Dh10,000</td><td>Civil Defence</td></tr>"
            "</tbody></table>"
            "<p>The DMT signboard fine is set out in Article 66 and doubles with each repeat. The facade rule covers adding "
            "tools, equipment or devices, or decorative works and changes to building facades and shops. Lighting works are "
            "one of the examples given.</p>"
            "<p>The Civil Defence fine is item 53 of the general violations under Cabinet Resolution No. 24 of 2012. It covers "
            "existing buildings and those under construction. Independent private homes are excluded. Civil Defence says the "
            "aim is public safety, because unapproved installations may not meet safety requirements.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Common mistakes", "eyebrow": "Avoid these",
        "headline": "What are the most common sign mistakes?", "illustration": "urban-planning",
        "body": (
            "<p>Most refusals and fines come from a short list of avoidable errors.</p>"
            "<ul>"
            "<li><strong>Ordering the sign first.</strong> The maker builds to your logo, not to the rules. Get the design "
            "checked before you pay a deposit.</li>"
            "<li><strong>Wrong zone.</strong> A mezzanine business puts its sign on the ground-floor fascia, or a small tenant "
            "takes the building top.</li>"
            "<li><strong>Exposed wiring.</strong> Loose cables, visible transformers and spotlights on brackets break the "
            "components rules.</li>"
            "<li><strong>Temporary banners left up.</strong> Flags and banners shown without approval were a target of the Al "
            "Ain storefront campaign.</li>"
            "<li><strong>Forgetting renewal.</strong> An expired permit is treated the same way as no permit.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Who does what", "eyebrow": "Roles",
        "headline": "What should owners, tenants and contractors do now?", "illustration": "municipality",
        "body": (
            "<p><strong>Building owners</strong> should define the signage zones on each elevation and share them with every "
            "tenant. A clear signage plan keeps the building consistent and avoids disputes over the building top.</p>"
            "<p><strong>Tenants</strong> should treat the sign as part of the fit-out, not an afterthought. Budget for it, "
            "design it to the rules and apply before opening day. Our <a href=\"../al-ain-city-municipality-approval.html\">"
            "Al Ain City Municipality approval</a> page explains the wider process.</p>"
            "<p><strong>Sign contractors</strong> should ask for the permit before they drill. If the tenant cannot show it, "
            "wait.</p>"
            "<p><strong>Consultants</strong> should draw the sign on a measured elevation and check it against the position "
            "and size rules. Our <a href=\"../building-design.html\">building design</a> team works this way.</p>"
            "<h3>Need design and engineering as well as the approval?</h3>"
            "<p>Approval drawings are only as good as the design behind them. Our parent firm, "
            "<a href=\"https://www.dasandpartnersengineering.com/engineering-consultancy-abu-dhabi\">DAS &amp; Partners Engineering Consultancy "
            "in Abu Dhabi</a>, provides architectural, structural and MEP design, authority submissions and site supervision. It has "
            "delivered more than 2,500 projects in over 15 countries. For help with choosing a consultant, see "
            "<a href=\"https://www.dasandpartners.com/engineering-consultants-abu-dhabi\">Das And Partners: engineering consultants in "
            "Abu Dhabi</a>.</p>"
        ),
    },
]

CHECKLIST = [
    "Trade licence active with the exact business name",
    "Signage zone agreed in writing with the landlord",
    "Facade measured and photographed",
    "Permitted sign type chosen for your unit's position",
    "Elevation drawing with size, materials, fixing and lighting",
    "Wiring and lighting fully inside the sign",
    "Contact details within 10 per cent of the sign area",
    "Civil Defence approval for any illuminated facade or rooftop board",
    "Permit issued before installation, expiry date noted",
]

FAQ = [
    ("Do I need a permit for a shop sign in Al Ain?",
     "Yes. A commercial sign on a building needs a permit. DMT fines signs that are installed without a permit or with an "
     "expired permit. Confirm the current application route with Al Ain City Municipality or TAMM."),
    ("What is the fine for a shop sign without a permit in Abu Dhabi?",
     "Under Article 66 of Law No. 2 of 2012, DMT fines Dh2,000 for a first offence, Dh4,000 for a second and Dh8,000 for a "
     "third and later offences."),
    ("Does an illuminated sign need Civil Defence approval?",
     "Yes, for illuminated advertising boards on building facades or rooftops. Installing one without prior approval can be "
     "fined Dh10,000 under Cabinet Resolution No. 24 of 2012. Independent private homes are excluded."),
    ("Can I put my phone number and website on the sign?",
     "Yes, but they may cover only 10 per cent of the total sign area. You may also add a logo and a second language in Latin "
     "letters. Third-party product adverts are not allowed."),
    ("Can a first-floor clinic have a projecting sign?",
     "A banner or projecting sign is allowed at mezzanine level, or for a business in the building body, only for a medical "
     "clinic, salon, health club or another business type the Department of Economic Development decides."),
    ("How big can a sign on a commercial villa be?",
     "One sign per street frontage. On the top or body of the villa it may be up to 3.75 square metres. On the boundary wall "
     "it may be up to 1.5 square metres."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.dmt.gov.ae/-/media/Project/DMT/DMT/E-Library/10-22/Commercial-Signage-Regulations---Version-5.pdf" rel="noopener" target="_blank">'
    'Department of Municipalities and Transport: Commercial Signage Regulations, version 5.0</a></li>'
    '<li><a href="https://dmt.gov.ae/en/aam/Media-Centre/News/Al-Ain-Municipality-Organizes-Campaign-on-Commercial-Storefronts" rel="noopener" target="_blank">'
    'Al Ain Municipality: campaign on commercial storefronts (DMT website, 3 August 2024)</a></li>'
    '<li><a href="https://www.zawya.com/en/economy/al-ain-issues-2225-new-economic-licences-in-h1-2026-added-1211045" rel="noopener" target="_blank">'
    'Zawya: Al Ain issues 2,225 new economic licences in H1 2026, ADDED</a></li>'
    '<li><a href="https://gulfnews.com/business/al-ain-new-business-licences-jump-35-as-investment-gathers-pace-1.500686135" rel="noopener" target="_blank">'
    'Gulf News: Al Ain new business licences jump 35% as investment gathers pace</a></li>'
    '<li><a href="https://gulfnews.com/uae/abu-dhabi-imposes-dh10000-fine-for-unauthorised-illuminated-building-ads-1.500596786" rel="noopener" target="_blank">'
    'Gulf News: Abu Dhabi imposes Dh10,000 fine for unauthorised illuminated building ads (4 July 2026)</a></li>'
    '<li><a href="https://www.khaleejtimes.com/uae/abu-dhabi-illegal-billboards-signages-fines" rel="noopener" target="_blank">'
    'Khaleej Times: Abu Dhabi fines for illegal billboards and signs (25 May 2025)</a></li>'
    '<li><a href="https://www.khaleejtimes.com/uae/abu-dhabi-building-modifications-fine" rel="noopener" target="_blank">'
    'Khaleej Times: fines for unlicensed commercial building facade changes (22 March 2025)</a></li>'
    '</ul><p>This guide is general information, not legal advice. Confirm the current rules with Al Ain City Municipality, TAMM or '
    'Abu Dhabi Civil Defence before you install a sign.</p>'
    '<p><em>Last updated: 22 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Shop sign permit checklist", CHECKLIST,
        cta_text="Talk to our team about sign permits and facade approvals for your Al Ain business.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Al Ain shop sign permit:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
