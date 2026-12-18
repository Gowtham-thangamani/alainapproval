"""TAMM building permit guide for Al Ain."""
from .base import register

GUIDE = register({
    "slug": "tamm-building-permit-al-ain",
    "crumb": "TAMM Building Permit in Al Ain",
    "service_name": "TAMM Building Permit Support in Al Ain",
    "title": "TAMM Building Permit Al Ain | Application Guide",
    "description": "TAMM building permit in Al Ain: who applies, what to prepare, the application steps and how a consultant avoids returned submissions. Ask our team.",
    "h1": ("TAMM building permit", "in Al Ain."),
    "lead": "A practical guide to applying for a building permit in Al Ain through the Abu Dhabi government’s digital channels.",
    "photo": "planning-documents", "alt": "Consultants reviewing building permit drawings and a site plan beside a laptop",
    "contact": "contact.html?service=municipality", "cta_illustration": "noc",
    "cta_text": "Talk to our team about your building permit application in Al Ain.",
    "faq_headline": "the TAMM building permit in Al Ain",
    "card": "How a building permit application is prepared and submitted for an Al Ain plot.",
    "related": ["al-ain-city-municipality-approval", "villa-permit-al-ain", "adcd-approval-al-ain"],
    "short": ("TAMM is the Abu Dhabi government’s digital services platform. Building permit applications for Al Ain are "
              "prepared by a registered consultant and submitted through the government’s online channels to Al Ain City "
              "Municipality. A permit is issued once the drawings and supporting approvals pass review."),
    "sections": [
        {"id": "what-is-tamm", "toc": "What TAMM is", "h2": "What does a TAMM building permit mean in Al Ain?",
         "html": (
             "<p>TAMM is the digital platform through which the Abu Dhabi government delivers many of its services to "
             "residents, businesses and consultants. People in Al Ain often say “TAMM building permit” to mean the building "
             "permit that is applied for and tracked through the government’s online services.</p>"
             "<p>The permit itself is issued by the planning and building control side of the Department of Municipalities and "
             "Transport (DMT), working through Al Ain City Municipality. The online system is how the application is lodged "
             "and followed up, not the authority that decides it.</p>"
             "<p>Digital submission has become standard across the emirate. Abu Dhabi Circular No. 9 of 2026, for example, "
             "requires phase reports to be submitted through the Unified Permitting System. Read our "
             '<a href="blog/abu-dhabi-circular-9-2026-al-ain-construction.html">guide to Circular No. 9 for Al Ain '
             "projects</a> for that side of the process.</p>")},
        {"id": "who-applies", "toc": "Who applies", "h2": "Who can apply for a building permit in Al Ain?",
         "html": (
             "<p>The owner is the client, but the submission is made by a consultant registered with the municipality. The "
             "consultant prepares and stamps the drawings and acts as the point of contact for reviewers. The contractor "
             "normally becomes involved once the permit is in place.</p>"
             "<p>For that reason, appointing the right consultant early is the most useful decision an owner can make. "
             "Al Ain Approval works with registered consultants and engineering teams and coordinates the whole package, "
             'including the <a href="al-ain-city-municipality-approval.html">municipality approval</a>.</p>')},
        {"id": "prepare", "toc": "What to prepare", "h2": "What do you need to prepare before applying?",
         "html": (
             "<ul>"
             "<li><strong>Ownership and plot documents:</strong> title deed and the site plan.</li>"
             "<li><strong>Planning parameters:</strong> permitted use, setbacks, height and plot coverage for the plot.</li>"
             "<li><strong>Design drawings:</strong> architectural, structural and MEP drawings in the required formats.</li>"
             "<li><strong>Consultant documents:</strong> appointment or authorisation letter.</li>"
             "<li><strong>Supporting clearances:</strong> for example "
             '<a href="adcd-approval-al-ain.html">Civil Defence design approval</a> and the '
             '<a href="aadc-noc-al-ain.html">AADC electricity and water NOC</a>.</li>'
             "</ul>"
             "<p>If your project affects roads, access or parking, include the "
             '<a href="itc-traffic-approval-al-ain.html">traffic approval</a> in your plan as well.</p>')},
        {"id": "steps", "toc": "Application steps", "h2": "What are the steps to apply?",
         "html": (
             "<ol>"
             "<li><strong>Check the plot.</strong> Confirm ownership and the planning parameters before design.</li>"
             "<li><strong>Develop the design.</strong> Coordinate the architectural, structural and MEP drawings.</li>"
             "<li><strong>Pre-check the package.</strong> A review against the authority’s standards removes avoidable comments.</li>"
             "<li><strong>Lodge the application online.</strong> The consultant submits and pays any official fees due at "
             "the time. Fees are set by the authority, so confirm them directly.</li>"
             "<li><strong>Answer review comments.</strong> Comments are normal. Each one needs a complete response.</li>"
             "<li><strong>Receive the permit.</strong> Note its conditions and keep the approved drawings.</li>"
             "</ol>"
             "<p>We do not quote durations, because they depend on the project and the review cycle. We give a realistic "
             "estimate at the first consultation.</p>")},
        {"id": "returned", "toc": "Avoiding returns", "h2": "How can you avoid a returned application?",
         "html": (
             "<ul>"
             "<li>Make sure the title deed, site plan and drawings all agree.</li>"
             "<li>Design within the setbacks, height and plot coverage set for the plot.</li>"
             "<li>Attach the clearances other authorities will expect to see.</li>"
             "<li>Respond to every comment, and say clearly where the drawings have changed.</li>"
             "<li>Do not start work before the permit is issued.</li>"
             "</ul>"
             "<p>After the permit, the next milestones are inspections during construction and a "
             '<a href="completion-certificate-al-ain.html">completion certificate</a> at the end. If you are planning a '
             'private house, read our <a href="villa-permit-al-ain.html">villa permit guide</a> too. We can handle the '
             "whole sequence for you.</p>")},
    ],
    "faq": [
        ("Is TAMM the same as the municipality?",
         "No. TAMM is the Abu Dhabi government’s digital services platform. The permit is decided by the planning and building control authorities, working through Al Ain City Municipality."),
        ("Can I apply for the permit myself?",
         "Drawings must be prepared and stamped by a consultant registered with the municipality, who submits the application. Owners normally appoint a consultant first."),
        ("What are the fees for a building permit in Al Ain?",
         "Fees are set by the authority and depend on the project, so we do not publish figures. We will tell you the official fees for your case when we prepare the quotation."),
        ("How long does a building permit take?",
         "It depends on the project, the completeness of the submission and the review cycle. We give a realistic estimate at the initial consultation."),
        ("Do I need Civil Defence and utility approvals first?",
         "Often the municipality expects to see them with the submission, or soon after. We sequence them so that nothing holds up the permit."),
        ("Can I start building once I submit?",
         "No. Construction should only start once the permit has been issued and its conditions are understood."),
    ],
})
