"""AADC (Al Ain Distribution Company) NOC / utility connection guide."""
from .base import register

GUIDE = register({
    "slug": "aadc-noc-al-ain",
    "crumb": "AADC NOC in Al Ain",
    "service_name": "AADC NOC and Utility Connection Approval in Al Ain",
    "title": "AADC NOC Al Ain | Electricity & Water Connection Approval",
    "description": "AADC NOC in Al Ain explained: electricity and water connection approvals, load details, meters and how to sequence them with your building permit.",
    "h1": ("AADC NOC", "in Al Ain."),
    "lead": "How to secure electricity and water approvals from the Al Ain Distribution Company (AADC) without delaying your project.",
    "photo": "pipeline-infrastructure", "alt": "Utility pipeline infrastructure running across open ground in the UAE",
    "contact": "contact.html?service=electricity-water", "cta_illustration": "electricity-water",
    "cta_text": "Talk to our team about your AADC NOC and utility connections in Al Ain.",
    "faq_headline": "AADC NOC in Al Ain",
    "card": "Electricity and water NOCs, load details and meters, planned alongside your permit.",
    "related": ["al-ain-city-municipality-approval", "tamm-building-permit-al-ain", "villa-permit-al-ain"],
    "short": ("An AADC NOC is a No Objection Certificate or approval from the Al Ain Distribution Company (AADC), which supplies "
              "electricity and water in Al Ain. You need it to show that your project’s power and water demand is accepted "
              "and that a connection can be made. It is best planned before the design is finalised."),
    "sections": [
        {"id": "what-is-aadc", "toc": "What it is", "h2": "What is an AADC NOC in Al Ain?",
         "html": (
             "<p>The Al Ain Distribution Company (AADC) is the utility that distributes electricity and water in Al Ain. When "
             "you build a new villa, a commercial building or an industrial facility, AADC needs to know what supply the "
             "building will demand and where it will connect to the network.</p>"
             "<p>An NOC or approval from AADC confirms that the utility has reviewed the building’s electrical and water "
             "details and has no objection to the project. Without it, a permit application can stall, and the building "
             "cannot be connected permanently.</p>"
             "<p>The municipality often asks to see utility clearances as part of its own review. Our guide to "
             '<a href="al-ain-city-municipality-approval.html">Al Ain City Municipality approval</a> explains how the '
             "approvals fit together.</p>")},
        {"id": "what-it-covers", "toc": "What it covers", "h2": "What do electricity and water approvals cover?",
         "html": (
             "<p>The scope depends on the project, but typically includes:</p>"
             "<ul>"
             "<li><strong>New connection applications</strong> for electricity and water.</li>"
             "<li><strong>Load calculations</strong> showing the electrical demand of the building.</li>"
             "<li><strong>Water demand estimates</strong> prepared for the supply and any storage requirements.</li>"
             "<li><strong>Meter arrangements</strong> and the location of the connection points.</li>"
             "<li><strong>Temporary supply</strong> for construction, where it is needed.</li>"
             "</ul>"
             "<p>For larger or more complex sites, infrastructure works such as substations or network extensions may be "
             "discussed with the utility. Whether this applies to you is decided by the utility on the basis of your load "
             "and location, so we do not assume it in advance.</p>")},
        {"id": "documents", "toc": "Documents", "h2": "What documents do you need for the AADC NOC?",
         "html": (
             "<p>Every project is assessed individually, but you should expect to prepare:</p>"
             "<ul>"
             "<li>Plot and ownership details, such as the title deed and site plan.</li>"
             "<li>Architectural and MEP drawings showing the electrical and water installations.</li>"
             "<li>Electrical load calculations and a water demand estimate.</li>"
             "<li>The consultant’s appointment or authorisation letter.</li>"
             "<li>Any approvals already issued, for example the building permit or Civil Defence design approval.</li>"
             "</ul>"
             "<p>Confirm the current list with the utility. Requirements are updated from time to time, and our team keeps "
             "track of them for each submission.</p>")},
        {"id": "sequence", "toc": "Sequence", "h2": "When should you apply for the AADC NOC?",
         "html": (
             "<p>Plan the utility approvals early. Load and water demand figures influence the design of the building, so "
             "changing them later can mean reissuing drawings. A sensible order for most projects is:</p>"
             "<ol>"
             "<li>Estimate electrical load and water demand during the preliminary design.</li>"
             "<li>Share the estimates with AADC early and note its comments.</li>"
             "<li>Finalise the MEP design in line with those comments.</li>"
             "<li>Include the utility clearance in the building permit submission. See the "
             '<a href="tamm-building-permit-al-ain.html">TAMM building permit</a> page.</li>'
             "<li>Request permanent connections once construction is complete and inspections are done. The "
             '<a href="completion-certificate-al-ain.html">completion certificate</a> is usually needed.</li>'
             "</ol>"
             "<p>We do not quote fixed durations or fees for utility connections here. They depend on the project and on "
             "the utility’s own schedule of charges.</p>")},
        {"id": "mistakes", "toc": "Common mistakes", "h2": "What delays AADC approvals?",
         "html": (
             "<ul>"
             "<li>Load figures that change after approval, so drawings and calculations no longer match.</li>"
             "<li>Applying for the connection before the building is ready for inspection.</li>"
             "<li>Missing or outdated ownership and consultant documents.</li>"
             "<li>Treating utilities as a final-stage task instead of an early design input.</li>"
             "</ul>"
             "<p>Al Ain Approval prepares the submissions, follows them up and keeps the MEP design aligned with the "
             'utility’s comments. See our <a href="services.html#electricity-water">electricity and water approval '
             "services</a>, or tell us about your project through the contact page.</p>")},
    ],
    "faq": [
        ("What does AADC stand for?",
         "AADC stands for the Al Ain Distribution Company, the utility that distributes electricity and water in Al Ain."),
        ("Do I need an AADC NOC for a new villa?",
         "A new villa needs electricity and water connections, and the utility must review the building’s demand. Confirm the exact requirements for your plot at the design stage."),
        ("Is the AADC NOC the same as the building permit?",
         "No. The building permit comes from the municipality. The AADC approval is a separate clearance from the utility, although the two are often needed together."),
        ("Can I get a temporary supply during construction?",
         "Temporary supply arrangements are part of the utility’s services. Ask early so that the site is ready when work starts."),
        ("When can the permanent connection be made?",
         "Permanent connections are normally arranged once construction is complete and the required inspections and certificates are in place. Confirm the steps with the utility."),
        ("Does Al Ain Approval apply to AADC on my behalf?",
         "Yes. We prepare and submit the application, follow up with the utility on your behalf, and keep you informed."),
    ],
})
