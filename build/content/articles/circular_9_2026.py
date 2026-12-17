# General guidance; no fees, durations or guarantees. Facts from the UPPC press release (13 Oct 2026) and law-firm analysis.
# Expanded 17 Dec 2026 (why it was issued, report contents, roles, mistakes, worked example).
"""Article: Abu Dhabi Circular No. 9 of 2026 — what it means for construction projects in Al Ain."""
from ... import schema
from ...components import faq, headline, section
from .base import article_layout_b, register

META = register({
    "slug": "abu-dhabi-circular-9-2026-al-ain-construction",
    "title": "Circular No. 9 of 2026: Al Ain Construction Guide | Al Ain Approval",
    "description": "Abu Dhabi Circular No. 9 of 2026 explained for Al Ain projects: phase reports, consultant and contractor duties, joint liability and how to prepare.",
    "headline_lines": ("Circular No. 9 of 2026:", "what it means for Al Ain projects."),
    "headline_plain": "Abu Dhabi Circular No. 9 of 2026: what it means for construction projects in Al Ain",
    "lead": "Abu Dhabi Circular No. 9 of 2026 changes how construction phases are documented and closed across the emirate, including Al Ain. Here is what consultants, contractors and owners need to do.",
    "excerpt": "Circular No. 9 of 2026 brings certified phase reports, joint liability and digital submissions to every building project in Abu Dhabi emirate, including Al Ain.",
    "category": "Municipality", "category_slug": "municipality",
    "date": "2026-12-16", "modified": "2026-12-17", "read_minutes": 12,
    "hero_photo": "construction-site", "hero_alt": "Abu Dhabi Circular No. 9 of 2026 - building under construction in Al Ain",
    "card_photo": "construction-site", "card_alt": "Building under construction, covered by Abu Dhabi Circular No. 9 of 2026",
})

SECTIONS = [
    {
        "id": "short-answer", "toc": "The short answer", "eyebrow": "The short answer",
        "headline": "What is Abu Dhabi Circular No. 9 of 2026?", "illustration": "municipality",
        "body": (
            "<p><strong>Abu Dhabi Circular No. 9 of 2026</strong> is a circular issued in October 2026 by the Urban Planning "
            "and Permits Centre (UPPC) at the Department of Municipalities and Transport (DMT). It sets out the duties of "
            "supervision consultants and contractors at every construction stage, requires a certified technical report "
            "signed by both at the end of each phase, and makes the two jointly liable for non-compliant work. It applies to "
            "all new and ongoing building projects in the Emirate of Abu Dhabi, which includes Al Ain.</p>"
            "<p><strong>Key takeaways</strong></p>"
            "<ul>"
            "<li>It covers structural, architectural, mechanical, electrical and plumbing (MEP) works, plus any extra scopes "
            "the building control authority specifies for a project.</li>"
            "<li>Contractors must notify the supervision consultant before each major phase and record site conditions.</li>"
            "<li>At the end of each phase, the consultant and contractor sign a dated technical report, and the consultant "
            "submits it through the Unified Permitting System.</li>"
            "<li>For designated project categories, these reports can replace physical phase permits.</li>"
            "<li>Random site inspections continue, and violations can lead to enforcement action, fines and legal penalties.</li>"
            "</ul>"
        ),
    },
    {
        "id": "who-it-applies-to", "toc": "Does it apply in Al Ain?", "eyebrow": "Scope",
        "headline": "Does Circular No. 9 apply to projects in Al Ain?", "illustration": "building",
        "body": (
            "<p>Yes. According to the UPPC, the circular applies to all new and ongoing building projects in the Emirate of "
            "Abu Dhabi. Al Ain is part of the emirate, and its building control sits within the DMT framework that also "
            "covers Abu Dhabi City and Al Dhafra Region. So a villa in Al Jimi, a commercial building in Al Muwaiji or a "
            "warehouse in Al Ain Industrial Area is treated in the same way as a project on Abu Dhabi island.</p>"
            "<p>The word <em>ongoing</em> matters. Projects already under construction when the circular was issued are "
            "covered too, not only projects permitted afterwards. If your Al Ain project is mid-way through construction, "
            "the reporting and documentation steps apply to the phases still to come.</p>"
            "<p>The circular covers these scopes of work:</p>"
            "<ul>"
            "<li>Structural works: foundations, frame, slabs and other load-bearing elements.</li>"
            "<li>Architectural works: walls, openings, finishes and the building envelope.</li>"
            "<li>MEP works: mechanical, electrical and plumbing installations.</li>"
            "<li>Any additional scopes or phases the building control authority specifies for a particular project.</li>"
            "</ul>"
        ),
    },
    {
        "id": "why-issued", "toc": "Why it was issued", "eyebrow": "Background",
        "headline": "Why did Abu Dhabi issue Circular No. 9 of 2026?", "illustration": "urban-planning",
        "body": (
            "<p>The UPPC says the circular has three aims: to <strong>accelerate project delivery</strong>, to "
            "<strong>clarify who is accountable</strong> at each stage, and to make oversight more efficient while keeping "
            "strict quality and safety standards. Its press release summarises the change in three headings: clear "
            "accountability, digital approvals and continued quality oversight.</p>"
            "<p>Eng. Abdulla Mohamed Al Blooshi, Director General of the UPPC, said that clear responsibilities and efficient "
            "procedures are essential for projects across Abu Dhabi to progress smoothly while meeting quality and safety "
            "standards. He added that expanding the use of certified technical reports and digital processes is intended to "
            "make delivery more efficient while keeping rigorous regulatory oversight.</p>"
            "<p>Law-firm analysis places the circular within a wider set of recent DMT measures for the real estate sector. "
            "These include rules on escrow account disbursements before a project reaches 20% completion and rules on jointly "
            "owned property and owners' committees. The common thread is more documentation, clearer responsibilities and "
            "more transparency for investors and owners.</p>"
            "<p>For Al Ain, where many projects are private villas and small commercial buildings, the practical message is "
            "simple: the paperwork for each phase now matters as much as the work itself.</p>"
        ),
    },
    {
        "id": "what-changes", "toc": "What changes on site", "eyebrow": "What changes",
        "headline": "What changes for consultants and contractors?", "illustration": "construction-demolition",
        "body": (
            "<p>The circular gives each party a clear job at each stage of construction.</p>"
            "<p><strong>The supervision consultant</strong> monitors construction to make sure the work follows the "
            "approved drawings, the technical specifications and the building codes. The consultant also submits the final "
            "phase report through the Unified Permitting System.</p>"
            "<p><strong>The contractor</strong> documents all works systematically throughout construction. Before starting "
            "any major phase, the contractor must formally notify the supervision consultant and record the existing site "
            "conditions according to the approved procedures.</p>"
            "<p>In practice, that turns each phase into four steps:</p>"
            "<ol>"
            "<li><strong>Notify:</strong> the contractor tells the consultant a major phase is about to start.</li>"
            "<li><strong>Record:</strong> the contractor documents site conditions before work begins.</li>"
            "<li><strong>Supervise and inspect:</strong> the consultant checks the work against the approved design.</li>"
            "<li><strong>Certify and submit:</strong> both sign a dated technical report covering the executed works, "
            "inspection results and any corrective actions, and the consultant submits it online.</li>"
            "</ol>"
            "<p>Legal analysis of the circular also notes that photographic evidence and visual technical reports are "
            "expected, to show that the work matches the approved plans.</p>"
        ),
    },
    {
        "id": "phase-reports", "toc": "Phase reports", "eyebrow": "Phase reports",
        "headline": "Can a technical report replace a phase permit?", "illustration": "noc",
        "body": (
            "<p>For designated project categories, yes. The UPPC says the circular authorises certified technical reports, "
            "submitted online through the Unified Permitting System, to replace physical phase permits. The aim is to cut "
            "the waiting time between construction stages.</p>"
            "<p>Three limits are worth knowing before you plan around this:</p>"
            "<ul>"
            "<li>It applies to <strong>designated</strong> categories only. Confirm with the building control authority "
            "whether your project qualifies before assuming a phase can close on a report alone.</li>"
            "<li>It does <strong>not</strong> remove mandatory physical inspections.</li>"
            "<li>It does <strong>not</strong> remove clearances from other authorities, such as the Abu Dhabi Civil Defence "
            "Authority, where these apply.</li>"
            "</ul>"
            "<p>The UPPC will also keep carrying out random, unannounced field inspections to check construction quality "
            "and confirm that the reports submitted online are accurate. A report that does not match what is on site is a "
            "compliance problem, not a shortcut.</p>"
        ),
    },
    {
        "id": "report-contents", "toc": "What a report contains", "eyebrow": "Report contents",
        "headline": "What should a certified phase report contain?", "illustration": "building",
        "body": (
            "<p>The circular sets the minimum content. At the end of each phase, the report must be <strong>dated and signed "
            "by both the consultant and the contractor</strong>, and it must describe:</p>"
            "<ul>"
            "<li>the <strong>works executed</strong> in that phase;</li>"
            "<li>the <strong>inspection results</strong>;</li>"
            "<li>any <strong>corrective actions</strong> taken.</li>"
            "</ul>"
            "<p>The UPPC also says the circular raises documentation standards, with <strong>photographic evidence and visual "
            "technical reports</strong> used to show that executed works conform to the approved plans.</p>"
            "<p>In our experience, a report is easiest to approve when it lets a reviewer trace each statement back to "
            "evidence. A practical structure is:</p>"
            "<ol>"
            "<li>Project details, permit reference and the phase being closed.</li>"
            "<li>The approved drawings and specifications the work was checked against, with revision numbers.</li>"
            "<li>A summary of the works executed, by discipline.</li>"
            "<li>Inspection records, with dated photos taken before elements are covered up.</li>"
            "<li>Any defects found, the corrective action and the re-inspection result.</li>"
            "<li>The site-condition record made before the phase started.</li>"
            "<li>Signatures and dates from both the consultant and the contractor.</li>"
            "</ol>"
            "<p>This structure is our recommendation, not an official template. Use any format the building control "
            "authority or the Unified Permitting System requires.</p>"
        ),
    },
    {
        "id": "joint-liability", "toc": "Joint liability", "eyebrow": "Joint liability",
        "headline": "Who is responsible if something goes wrong?", "illustration": "structural-evaluation",
        "body": (
            "<p>The circular sets <strong>joint liability</strong> between the supervision consultant and the contractor for "
            "any non-compliance, defects or non-conforming works within their defined legal scopes. Signing a phase report "
            "is therefore a professional statement by both parties that the work was done and inspected as described.</p>"
            "<p>The simplified reporting does not relieve consultants or contractors of their legal obligations. Violations "
            "can lead to enforcement action, fines and legal penalties.</p>"
            "<p>For owners and developers in Al Ain, this has two practical effects:</p>"
            "<ul>"
            "<li><strong>Choose the supervision consultant carefully.</strong> Their reports now carry more weight in the "
            "approval process, so their site presence and record-keeping matter more than ever.</li>"
            "<li><strong>Review your contracts.</strong> Because the circular also applies to ongoing projects, law-firm "
            "analysis suggests existing consultancy, construction and project management agreements may need updating so "
            "that reporting duties, sign-off and responsibilities match the circular.</li>"
            "</ul>"
        ),
    },
    {
        "id": "roles", "toc": "Owners, consultants, contractors", "eyebrow": "Who does what",
        "headline": "What does the circular mean for owners, consultants and contractors?", "illustration": "villa",
        "body": (
            "<p><strong>Owners and developers.</strong> The UPPC calls on developers to review the circular and ensure full "
            "compliance. Owners do not sign the phase reports, but they appoint the people who do. Ask your consultant how "
            "they will notify, record and report each phase, and check that the contracts reflect those duties.</p>"
            "<p><strong>Supervision consultants.</strong> The consultant monitors the work against the approved drawings, "
            "specifications and building codes, co-signs each phase report and submits it through the Unified Permitting "
            "System. Because the consultant is jointly liable with the contractor, regular site presence and a reliable "
            "record of inspections are essential.</p>"
            "<p><strong>Contractors.</strong> The contractor must document all works throughout execution, notify the "
            "consultant before each major phase and record site conditions. The contractor also co-signs each report, so "
            "site teams need to keep photos and records up to date as they go, not at the end of the phase.</p>"
            "<p><strong>Buyers and tenants.</strong> The circular is aimed at project parties, but a well-documented build "
            "gives later owners a clearer record of how the building was constructed and inspected.</p>"
        ),
    },
    {
        "id": "how-to-prepare", "toc": "How to prepare", "eyebrow": "How to prepare",
        "headline": "How should Al Ain projects prepare?", "illustration": "urban-planning",
        "body": (
            "<p>Whether you are an owner, a developer, a consultant or a contractor, these steps help keep an Al Ain project "
            "moving under Circular No. 9 of 2026:</p>"
            "<ol>"
            "<li><strong>Map your phases.</strong> List the major structural, architectural and MEP phases still ahead and "
            "who signs off each one.</li>"
            "<li><strong>Agree a notice routine.</strong> Set how the contractor notifies the consultant before each phase, "
            "and how site conditions are recorded, before work starts.</li>"
            "<li><strong>Standardise the evidence.</strong> Use one format for photos, inspection records and corrective "
            "actions, so each phase report is quick to compile and easy to check.</li>"
            "<li><strong>Check the drawings are current.</strong> Supervision is measured against the approved drawings. If "
            "the design changed on site, get the revision approved before the phase is reported.</li>"
            "<li><strong>Confirm your category.</strong> Ask the building control authority whether your project is in a "
            "designated category where a report can replace a phase permit.</li>"
            "<li><strong>Plan the other authorities.</strong> Civil Defence and utility clearances still follow their own "
            "process, so keep them in the programme.</li>"
            "<li><strong>Review contracts and insurance.</strong> Make sure the agreements reflect the reporting duties "
            "and the joint liability the circular sets.</li>"
            "</ol>"
            "<p>Getting this right early avoids rework at the end of a phase and reduces the risk of findings during an "
            "unannounced inspection.</p>"
        ),
    },
    {
        "id": "mistakes", "toc": "Mistakes to avoid", "eyebrow": "Common mistakes",
        "headline": "What are the common mistakes to avoid?", "illustration": "noc",
        "body": (
            "<ol>"
            "<li><strong>Assuming every project qualifies for report-based closure.</strong> Only designated project "
            "categories can use certified reports in place of phase closure permits.</li>"
            "<li><strong>Skipping the notice before a phase.</strong> The contractor's formal notice and site-condition "
            "record are part of the process, not an optional extra.</li>"
            "<li><strong>Writing the report from memory.</strong> Reports should be built from dated photos and inspection "
            "records collected during the phase.</li>"
            "<li><strong>Reporting work that differs from the approved drawings.</strong> Unannounced site visits are used "
            "to check that reports are accurate.</li>"
            "<li><strong>Forgetting other authorities.</strong> Civil Defence and other external clearances still apply.</li>"
            "<li><strong>Leaving old contracts unchanged.</strong> The circular covers ongoing projects, so agreements signed "
            "earlier may not reflect the new reporting and liability position.</li>"
            "</ol>"
        ),
    },
    {
        "id": "worked-example", "toc": "Worked example", "eyebrow": "Worked example",
        "headline": "How might this work for a villa in Al Ain?", "illustration": "structural-evaluation",
        "body": (
            "<p>Consider a private villa under construction in Al Ain, with the frame complete and the MEP first fix about "
            "to start. This is an illustration, not advice for a specific project.</p>"
            "<p>Before the MEP phase begins, the contractor sends the supervision consultant a formal notice and records "
            "the site conditions, with photos of the completed frame and openings. During the phase, the consultant "
            "inspects the installations against the approved MEP drawings. A conduit route that differs from the drawings "
            "is found, corrected and re-inspected, and the correction is recorded with photos.</p>"
            "<p>At the end of the phase, the consultant and contractor prepare one report listing the works executed, the "
            "inspection results and the corrective action, date and sign it, and the consultant submits it through the "
            "Unified Permitting System. Whether the phase can close on that report alone depends on whether the project is "
            "in a designated category. Any physical inspection required for that stage still takes place, and the project "
            "can still receive an unannounced site visit.</p>"
        ),
    },
]

CHECKLIST = [
    "Major phases still ahead on site",
    "Who notifies, records and signs each phase",
    "Photo and inspection record format",
    "Approved drawings match the work on site",
    "Is the project in a designated category?",
    "Civil Defence and utility clearances",
    "Contracts reflect reporting duties",
    "Liability and insurance cover",
]

FAQ = [
    ("When was Abu Dhabi Circular No. 9 of 2026 issued?",
     "The Urban Planning and Permits Centre at the Department of Municipalities and Transport announced the circular in "
     "a press release published on 13 October 2026."),
    ("Does Circular No. 9 of 2026 apply in Al Ain?",
     "Yes. It applies to all new and ongoing building projects in the Emirate of Abu Dhabi, and Al Ain is part of the "
     "emirate."),
    ("Does the circular apply to projects already under construction?",
     "Yes. It covers ongoing projects as well as new ones, so the reporting steps apply to the phases still to be "
     "completed."),
    ("Who submits the phase report?",
     "The consultant and contractor prepare, date and sign the certified technical report together, and the supervision "
     "consultant submits it through the Unified Permitting System."),
    ("Does a phase report replace site inspections?",
     "No. For designated project categories it can replace a physical phase permit, but mandatory physical inspections "
     "and clearances from other authorities such as Civil Defence still apply, and the UPPC continues random site "
     "inspections."),
    ("What happens if the rules are not followed?",
     "The supervision consultant and contractor are jointly liable for non-compliant or defective work within their "
     "scopes, and violations can lead to enforcement action, fines and legal penalties."),
]

SOURCES = (
    '<p><strong>Sources</strong></p><ul>'
    '<li><a href="https://www.zawya.com/en/press-release/government-news/urban-planning-and-permits-centre-issues-circular-to-streamline-construction-procedures-1625773" rel="noopener" target="_blank">'
    'Urban Planning and Permits Centre press release on Circular No. 9 of 2026 (via Zawya, 13 October 2026)</a></li>'
    '<li><a href="https://galadarilaw.com/news/what-abu-dhabis-strategic-regulatory-updates-mean-for-construction-projects/" rel="noopener" target="_blank">'
    'Galadari Advocates &amp; Legal Consultants: What Abu Dhabi’s strategic regulatory updates mean for construction projects (November 2026)</a></li>'
    '</ul><p><em>Last updated: 17 December 2026 · By the Al Ain Approval team, DAS and Partners Engineering Consultancy</em></p>'
)
SECTIONS[-1]["body"] += SOURCES


def build():
    p, body = article_layout_b(
        META, SECTIONS, "Circular No. 9 readiness checklist", CHECKLIST,
        cta_text="Talk to our team about supervision and approvals for your project in Al Ain.", cta_eyebrow="Get in touch",
        further_reading=True, cta_illustration="municipality",
    )
    p.schema.append(schema.faq_schema(FAQ))
    faq_html = section(faq(p, FAQ, headline("Circular No. 9 of 2026:<br>common questions.", tag="h2")), tone="ivory", id="faq")
    marker = '<section class="section tone-ivory" id="related">'
    body = body.replace(marker, faq_html + marker, 1) if marker in body else body + faq_html
    return [(p, body)]
