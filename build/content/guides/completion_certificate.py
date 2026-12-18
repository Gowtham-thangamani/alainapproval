"""Completion certificate guide for Al Ain."""
from .base import register

GUIDE = register({
    "slug": "completion-certificate-al-ain",
    "crumb": "Completion Certificate in Al Ain",
    "service_name": "Building Completion Certificate Support in Al Ain",
    "title": "Completion Certificate Al Ain | Building Handover Guide",
    "description": "Completion certificate in Al Ain: what it confirms, the inspections and documents behind it, and why it is needed before occupation. Plan with our team.",
    "h1": ("Completion certificate", "in Al Ain."),
    "lead": "How the completion certificate is obtained for a building in Al Ain, and what must be in place first.",
    "photo": "structural-inspection", "alt": "Engineer inspecting a concrete structure on site during a completion inspection",
    "contact": "contact.html?service=municipality", "cta_illustration": "building",
    "cta_text": "Talk to our team about the completion certificate for your Al Ain building.",
    "faq_headline": "the completion certificate in Al Ain",
    "card": "The inspections and papers needed before a building in Al Ain can be occupied.",
    "related": ["al-ain-city-municipality-approval", "adcd-approval-al-ain", "aadc-noc-al-ain"],
    "short": ("A completion certificate confirms that a building has been built in line with its approved permit and "
              "drawings and has passed the required inspections. In Al Ain it is normally needed before the building can be "
              "occupied and before permanent utility connections are arranged."),
    "sections": [
        {"id": "what-it-is", "toc": "What it is", "h2": "What is a completion certificate in Al Ain?",
         "html": (
             "<p>The completion certificate closes the building process. It shows that the building matches the approved "
             "drawings and permit conditions, and that the relevant inspections have been passed. Once it is issued, the "
             "building can be occupied and used for its approved purpose.</p>"
             "<p>It is issued through the municipality, building on approvals from other authorities. If any authority’s "
             "inspection has not been passed, the certificate cannot be completed. For this reason, completion should be "
             "planned from the beginning of the project, not in its last week.</p>"
             "<p>Abu Dhabi Circular No. 9 of 2026 reinforces the importance of documented phases. Phase reports signed by "
             "the supervision consultant and the contractor become part of the record. See our "
             '<a href="blog/abu-dhabi-circular-9-2026-al-ain-construction.html">Circular No. 9 guide</a>.</p>')},
        {"id": "what-is-checked", "toc": "What is checked", "h2": "What is checked before the certificate is issued?",
         "html": (
             "<ul>"
             "<li><strong>Construction against approved drawings:</strong> the building is as permitted.</li>"
             "<li><strong>Fire and life safety:</strong> installed systems pass Civil Defence inspection. See "
             '<a href="adcd-approval-al-ain.html">ADCD approval in Al Ain</a>.</li>'
             "<li><strong>Utilities:</strong> the electrical and water installations are ready for connection. See "
             '<a href="aadc-noc-al-ain.html">AADC NOC in Al Ain</a>.</li>'
             "<li><strong>Transport and access:</strong> entrances, parking and road works match the approvals. See "
             '<a href="itc-traffic-approval-al-ain.html">ITC traffic approval</a>.</li>'
             "<li><strong>Documents:</strong> test certificates, as-built information and consultant reports are complete.</li>"
             "</ul>"
             "<p>The exact checklist depends on the building type and on current requirements, which we confirm for "
             "each project.</p>")},
        {"id": "steps", "toc": "Steps", "h2": "How do you get the completion certificate?",
         "html": (
             "<ol>"
             "<li><strong>Finish the works</strong> in line with the permit and approved drawings.</li>"
             "<li><strong>Complete testing and commissioning</strong> of fire, electrical, mechanical and plumbing systems.</li>"
             "<li><strong>Collect the documents:</strong> test certificates, consultant reports and photographs of the works.</li>"
             "<li><strong>Request inspections</strong> from each authority involved.</li>"
             "<li><strong>Correct any defects</strong> and ask for re-inspection if needed.</li>"
             "<li><strong>Apply for the certificate</strong> through the official channel, following the same online route "
             'as the <a href="tamm-building-permit-al-ain.html">building permit</a>.</li>'
             "</ol>"
             "<p>We do not publish fixed durations or fees. They depend on the project and the inspection results.</p>")},
        {"id": "problems", "toc": "Common problems", "h2": "What stops a completion certificate being issued?",
         "html": (
             "<ul>"
             "<li>Work that differs from the approved drawings without an approved modification.</li>"
             "<li>Fire systems that were not commissioned or do not match the approved design.</li>"
             "<li>Missing test certificates or consultant reports.</li>"
             "<li>Unresolved comments from earlier submissions.</li>"
             "<li>Utility or access works that are not ready for inspection.</li>"
             "</ul>"
             "<p>Walk the building against the approved set well before the inspection. The "
             '<a href="al-ain-city-municipality-approval.html">municipality approval</a> file you kept from the start '
             "is the reference everything is checked against.</p>")},
        {"id": "after", "toc": "After issue", "h2": "What happens after the certificate is issued?",
         "html": (
             "<p>With the certificate in hand, the owner can arrange permanent utility connections and occupy the "
             "building. Keep copies of the certificate, the permit and the approved drawings with the property records. "
             "Later changes, such as extensions or a change of use, will need new approvals.</p>"
             "<p>Al Ain Approval supports you from the first permit to the final certificate. Contact us if you are "
             "approaching completion or if your certificate has stalled, and see our "
             '<a href="services.html#municipality">municipality approval services</a>.</p>')},
    ],
    "faq": [
        ("What is a completion certificate?",
         "It is the document confirming that a building has been built in line with its approved permit and drawings and has passed the required inspections."),
        ("Do I need it before moving into my villa?",
         "Yes. The building should not be occupied until the completion certificate has been issued."),
        ("Is it the same as the Civil Defence completion certificate?",
         "No. Civil Defence issues its own completion certificate for fire and life safety. It is one of the approvals behind the building completion certificate."),
        ("Do I need it to get permanent electricity and water?",
         "Permanent utility connections are normally arranged once construction is complete and the required certificates are in place. Confirm the steps with the utility."),
        ("What if there are defects at inspection?",
         "The defects must be corrected and a re-inspection requested. Checking the building against the approved drawings first reduces this risk."),
        ("Can Al Ain Approval manage the process for me?",
         "Yes. We coordinate the documents, inspections and follow-up with the authorities until the certificate is issued."),
    ],
})
