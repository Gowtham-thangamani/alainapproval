"""Villa permit guide for Al Ain."""
from .base import register

GUIDE = register({
    "slug": "villa-permit-al-ain",
    "crumb": "Villa Permit in Al Ain",
    "service_name": "Villa Building Permit Support in Al Ain",
    "title": "Villa Permit Al Ain | Building Permit & Approvals Guide",
    "description": "Villa permit in Al Ain: design, documents, municipality, Civil Defence and utility approvals for a new villa or extension. Plan your approvals with us.",
    "h1": ("Villa permit", "in Al Ain."),
    "lead": "What a villa owner needs to do to obtain a building permit in Al Ain, from plot checks to the completion certificate.",
    "photo": "villa-design", "alt": "Modern two-storey limestone villa in Al Ain with timber screens and palms",
    "contact": "contact.html?service=municipality", "cta_illustration": "municipality",
    "cta_text": "Talk to our team about your villa permit in Al Ain.",
    "faq_headline": "villa permits in Al Ain",
    "card": "The approvals a new villa or extension needs, in the order you will need them.",
    "related": ["tamm-building-permit-al-ain", "adcd-approval-al-ain", "completion-certificate-al-ain"],
    "short": ("A villa permit in Al Ain is a building permit from Al Ain City Municipality for a new villa, an extension or a "
              "major renovation. A registered consultant prepares the architectural, structural and MEP drawings, "
              "obtains the supporting approvals and submits the application. Construction starts only after the permit is issued."),
    "sections": [
        {"id": "overview", "toc": "Overview", "h2": "What is a villa permit in Al Ain?",
         "html": (
             "<p>For a private villa, the building permit is the municipality’s permission to build. Al Ain City Municipality "
             "reviews the design against the planning parameters of the plot, such as permitted use, setbacks, height and "
             "plot coverage, and against building and safety codes.</p>"
             "<p>The same route applies to new villas, extensions and major renovations. Smaller works may follow a "
             "different process, so check what applies to your case before you commission work. Our wider guide to "
             '<a href="al-ain-city-municipality-approval.html">Al Ain City Municipality approval</a> sets out the framework.</p>')},
        {"id": "documents", "toc": "Documents", "h2": "What documents does a villa permit need?",
         "html": (
             "<ul>"
             "<li><strong>Plot and site plan:</strong> the approved plot plan or survey plan.</li>"
             "<li><strong>Title deed:</strong> a copy of the ownership document.</li>"
             "<li><strong>Client brief:</strong> your requirements for rooms, outdoor spaces and boundaries.</li>"
             "<li><strong>Consultant letter:</strong> the consultant’s authorisation or appointment letter.</li>"
             "<li><strong>Drawings:</strong> architectural, structural and MEP drawings prepared to the authority’s standards.</li>"
             "</ul>"
             '<p>If you do not yet have drawings, our <a href="villa-design.html">villa design service</a> prepares the '
             "architectural concept, structural design and MEP design as a coordinated package.</p>")},
        {"id": "approvals", "toc": "Other approvals", "h2": "Which other approvals does a villa need?",
         "html": (
             "<p>The municipality is the main authority, but other approvals commonly sit around it:</p>"
             "<ul>"
             "<li><strong>Civil Defence:</strong> fire and life safety requirements apply to residential buildings. See "
             '<a href="adcd-approval-al-ain.html">ADCD approval in Al Ain</a>.</li>'
             "<li><strong>Electricity and water:</strong> connections and demand are reviewed by the utility. See "
             '<a href="aadc-noc-al-ain.html">AADC NOC in Al Ain</a>.</li>'
             "<li><strong>Access:</strong> driveways and entrances onto public roads may need review. See "
             '<a href="itc-traffic-approval-al-ain.html">ITC traffic approval</a>.</li>'
             "</ul>"
             "<p>Which of these apply depends on the plot and the design. We confirm them at the start so that the "
             "design is prepared once and not revised later.</p>")},
        {"id": "steps", "toc": "Steps", "h2": "What are the steps for a villa permit in Al Ain?",
         "html": (
             "<ol>"
             "<li><strong>Check the plot.</strong> Confirm ownership and the planning parameters.</li>"
             "<li><strong>Agree the brief.</strong> Set room needs, budget priorities and style before design.</li>"
             "<li><strong>Develop coordinated drawings.</strong> Architecture, structure and MEP are designed together.</li>"
             "<li><strong>Submit the application.</strong> See the "
             '<a href="tamm-building-permit-al-ain.html">building permit application steps</a>.</li>'
             "<li><strong>Answer comments.</strong> Revise and resubmit until approved.</li>"
             "<li><strong>Build and inspect.</strong> Follow permit conditions and notify inspections.</li>"
             "<li><strong>Close out.</strong> Obtain the "
             '<a href="completion-certificate-al-ain.html">completion certificate</a> before occupation.</li>'
             "</ol>"
             "<p>We do not publish fixed fees or durations, as both depend on the villa and the review cycle. We will give "
             "you a written quotation that separates government fees from our service fees.</p>")},
        {"id": "mistakes", "toc": "Common mistakes", "h2": "What mistakes slow down a villa permit?",
         "html": (
             "<ul>"
             "<li>Designing before checking setbacks and plot coverage.</li>"
             "<li>Starting work on site before the permit is issued.</li>"
             "<li>Using drawings that differ between architecture, structure and MEP.</li>"
             "<li>Leaving Civil Defence and utility planning until the end.</li>"
             "<li>Changing the design after approval without telling the authority.</li>"
             "</ul>"
             "<p>Al Ain Approval is a single point of contact for design and approval. Start with a "
             'conversation: <a href="contact.html?service=municipality">tell us about your villa</a>.</p>')},
    ],
    "faq": [
        ("Do I need a building permit to build a villa in Al Ain?",
         "Yes. New villas, extensions and major renovations need a building permit from Al Ain City Municipality before construction starts."),
        ("Can I design the villa and get the permit through one company?",
         "Yes. Al Ain Approval provides villa design, with architectural, structural and MEP drawings, and coordinates the permit and supporting approvals."),
        ("Does a villa need Civil Defence approval?",
         "Fire and life safety requirements apply to residential buildings. The systems required depend on the villa, so confirm them at the design stage."),
        ("How much does a villa permit cost?",
         "Government fees are set by the authority and depend on the project, so we do not publish figures. Our quotation separates government fees from our service fees."),
        ("How long does the villa permit take?",
         "It depends on the villa, how quickly design decisions are made and the review cycle. We give a realistic estimate at the first consultation."),
        ("Can I move in once construction is finished?",
         "Only after the final inspections have been passed and the completion certificate has been issued."),
    ],
})
