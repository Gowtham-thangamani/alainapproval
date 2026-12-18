"""ITC (Integrated Transport Centre) / traffic approval guide for Al Ain."""
from .base import register

GUIDE = register({
    "slug": "itc-traffic-approval-al-ain",
    "crumb": "ITC Traffic Approval in Al Ain",
    "service_name": "ITC Traffic and Transport Approval in Al Ain",
    "title": "ITC Traffic Approval Al Ain | Access, Parking & Roads",
    "description": "ITC traffic approval in Al Ain: when a transport NOC is needed, traffic impact studies, access and parking, documents and how to prepare. Speak to us.",
    "h1": ("ITC traffic approval", "in Al Ain."),
    "lead": "When a development in Al Ain needs transport approval, and how access, parking and road works are prepared for review.",
    "photo": "road-and-traffic", "alt": "Busy road junction in the UAE with traffic lanes and street lighting",
    "contact": "contact.html?service=traffic", "cta_illustration": "traffic-transport",
    "cta_text": "Talk to our team about traffic and access approvals for your Al Ain project.",
    "faq_headline": "ITC traffic approval in Al Ain",
    "card": "Access, parking and road approvals from the Integrated Transport Centre.",
    "related": ["al-ain-city-municipality-approval", "tamm-building-permit-al-ain", "completion-certificate-al-ain"],
    "short": ("ITC traffic approval is approval from the Integrated Transport Centre (ITC), part of the Department of "
              "Municipalities and Transport (DMT), for developments that affect roads, access, parking or public transport. "
              "It can include a traffic impact assessment, access and parking review and a transport NOC."),
    "sections": [
        {"id": "what-is-itc", "toc": "What it is", "h2": "What is ITC traffic approval in Al Ain?",
         "html": (
             "<p>The Integrated Transport Centre (ITC) is the transport authority within the Department of Municipalities and "
             "Transport. It looks at how developments connect to the road network and how people and vehicles will move "
             "in and around them.</p>"
             "<p>Any development that affects traffic patterns, road access or public transport may need ITC approval. That "
             "includes commercial buildings, residential complexes, industrial facilities and infrastructure projects. A "
             "simple private villa is less likely to need a full traffic study, but access and driveway arrangements still "
             "have to comply with the rules.</p>"
             "<p>Transport approval is one of several clearances that sit around the "
             '<a href="al-ain-city-municipality-approval.html">municipality approval</a>. Plan it with the others rather than '
             "at the end.</p>")},
        {"id": "what-it-covers", "toc": "What it covers", "h2": "What does a traffic approval cover?",
         "html": (
             "<ul>"
             "<li><strong>Traffic impact assessment:</strong> an assessment of the traffic a development will generate.</li>"
             "<li><strong>Access arrangements:</strong> entrances, exits and connections to existing roads.</li>"
             "<li><strong>Parking:</strong> the number and layout of spaces, and how vehicles circulate.</li>"
             "<li><strong>Transport NOC:</strong> a certificate confirming that the transport authority has no objection.</li>"
             "<li><strong>Temporary traffic arrangements</strong> during construction, where works affect public roads.</li>"
             "</ul>"
             "<p>Which of these apply depends on the size and use of the project and its location. We confirm the scope with "
             "you at the start.</p>")},
        {"id": "documents", "toc": "Documents", "h2": "What documents are needed for ITC approval?",
         "html": (
             "<p>A typical submission includes the site plan and location, the proposed access and parking layout, the "
             "building use and area schedule, and any study the authority has asked for. If the project affects an existing "
             "road, you may need road design drawings and temporary diversion plans. Our engineering teams prepare these under "
             '<a href="road-design-and-traffic-diversions.html">road design and traffic diversions</a> and '
             '<a href="parking-design.html">parking design</a>.</p>'
             "<p>For building entrances onto public roads, see "
             '<a href="building-entrance-approval.html">building entrance approval</a>. The final list is confirmed '
             "against the authority’s current requirements.</p>")},
        {"id": "process", "toc": "Process", "h2": "How does the transport approval process work?",
         "html": (
             "<ol>"
             "<li><strong>Define the scope.</strong> Decide if a traffic study, access review or only an NOC is needed.</li>"
             "<li><strong>Prepare the design.</strong> Access, parking and circulation are drawn to the standards required.</li>"
             "<li><strong>Submit to the authority.</strong> The consultant submits through the official channel.</li>"
             "<li><strong>Respond to comments.</strong> Reviewers may ask for changes to access points or parking.</li>"
             "<li><strong>Obtain the approval or NOC.</strong> Reference it in the municipality submission.</li>"
             "</ol>"
             "<p>Timelines depend on the project, so we do not publish fixed figures. We give you an estimate after the "
             "first review.</p>")},
        {"id": "tips", "toc": "Avoiding delays", "h2": "How do you avoid transport approval delays?",
         "html": (
             "<ul>"
             "<li>Settle access points and parking numbers before the architectural design is locked.</li>"
             "<li>Submit complete drawings that match the building permit set.</li>"
             "<li>Ask for the transport NOC early if the municipality will require it.</li>"
             "<li>Keep the site plan, area schedule and parking count consistent across submissions.</li>"
             "</ul>"
             "<p>Al Ain Approval coordinates the engineering and the submission, so that transport comments are resolved "
             'alongside your <a href="tamm-building-permit-al-ain.html">building permit</a> and, at the end of the '
             'project, your <a href="completion-certificate-al-ain.html">completion certificate</a>. See our '
             '<a href="services.html#traffic">traffic and transport approval services</a>.</p>')},
    ],
    "faq": [
        ("What does ITC stand for?",
         "ITC stands for the Integrated Transport Centre, the transport authority within the Department of Municipalities and Transport (DMT)."),
        ("Do all projects in Al Ain need ITC approval?",
         "No. It is needed for developments that affect traffic, road access, parking or public transport. The scope depends on the size, use and location of the project."),
        ("What is a transport NOC?",
         "It is a No Objection Certificate showing that the transport authority has reviewed the project’s access and traffic arrangements and has no objection."),
        ("Is a traffic impact study always required?",
         "Not always. Whether one is needed depends on the project. We confirm the scope with you at the start."),
        ("Can you prepare road and parking designs too?",
         "Yes. Our engineering design services include road design and traffic diversions, parking design and building entrance approvals."),
        ("How long does transport approval take?",
         "It depends on the project and the review cycle. We do not quote fixed durations; we give a realistic estimate after reviewing your drawings."),
    ],
})
