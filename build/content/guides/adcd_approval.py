"""ADCD (Abu Dhabi Civil Defence Authority) approval guide for Al Ain."""
from .base import register

GUIDE = register({
    "slug": "adcd-approval-al-ain",
    "crumb": "ADCD Approval in Al Ain",
    "service_name": "ADCD Civil Defence Approval in Al Ain",
    "title": "ADCD Approval Al Ain | Civil Defence Fire Safety Permits",
    "description": "ADCD approval in Al Ain: when Civil Defence approval is needed, the design and completion stages, documents and how to avoid failed inspections.",
    "h1": ("ADCD approval", "in Al Ain."),
    "lead": "How Abu Dhabi Civil Defence Authority (ADCD) approval works for buildings in Al Ain, from fire design review to the completion certificate.",
    "photo": "fire-safety-system", "alt": "Red fire sprinkler pipework and sprinkler head in a modern building interior",
    "contact": "contact.html?service=civil-defense", "cta_illustration": "civil-defense",
    "cta_text": "Talk to our team about Civil Defence approval for your Al Ain building.",
    "faq_headline": "ADCD approval in Al Ain",
    "card": "Fire and life safety approval from design review to the Civil Defence completion certificate.",
    "related": ["al-ain-city-municipality-approval", "completion-certificate-al-ain", "villa-permit-al-ain"],
    "short": ("ADCD approval is the fire and life safety approval issued by the Abu Dhabi Civil Defence Authority (ADCD) "
              "for buildings in Abu Dhabi emirate, including Al Ain. It is needed at the design stage and again at completion, "
              "and it applies to new buildings, fit-outs, changes of use and significant modifications."),
    "sections": [
        {"id": "what-is-adcd", "toc": "What it is", "h2": "What is ADCD approval in Al Ain?",
         "html": (
             "<p>In Abu Dhabi emirate, including Al Ain, fire and life safety in buildings is regulated by the Abu Dhabi "
             "Civil Defence Authority (ADCD), which applies the UAE Fire and Life Safety Code of Practice. ADCD approval is "
             "the confirmation that a building’s fire safety design, and later its installed systems, meet that code.</p>"
             "<p>It applies to residential, commercial, industrial and institutional buildings. A private villa and a "
             "warehouse are both covered, although the systems required differ with the type, size and use of the building.</p>"
             "<p>The requirements are broad. They cover means of escape, fire compartmentation, fire detection and alarm, "
             "fire suppression such as sprinklers and hose reels, emergency lighting and exit signage, and the access the "
             "fire service needs around the building. Our article on "
             '<a href="blog/civil-defense-fire-safety-requirements.html">civil defence fire safety requirements</a> '
             "explains these in more detail.</p>")},
        {"id": "when-needed", "toc": "When it is needed", "h2": "When do you need Civil Defence approval?",
         "html": (
             "<p>Approval is needed at two main points in a project:</p>"
             "<ul>"
             "<li><strong>Design stage.</strong> The fire safety design is reviewed before, or alongside, the building "
             "permit. The municipality will expect to see it as part of a "
             '<a href="al-ain-city-municipality-approval.html">municipality submission</a>.</li>'
             "<li><strong>Completion stage.</strong> After construction, the installed systems are inspected and a Civil "
             "Defence completion certificate is issued. It is a prerequisite for occupying the building and feeds into the "
             '<a href="completion-certificate-al-ain.html">completion certificate</a> process.</li>'
             "</ul>"
             "<p>Approval also applies to fit-outs, a change of use and significant modifications to an existing building. "
             "If you are unsure whether your works trigger it, ask us before you start, because a late discovery can "
             "force redesign or rework.</p>")},
        {"id": "documents", "toc": "Documents", "h2": "What documents does ADCD approval need?",
         "html": (
             "<p>A strong design package shows how the project complies with the applicable fire and life safety "
             "requirements. It typically includes:</p>"
             "<ul>"
             "<li>Architectural drawings showing escape routes, travel distances and fire compartments.</li>"
             "<li>MEP drawings for the fire alarm, sprinkler, extinguishing and emergency lighting systems.</li>"
             "<li>Supporting calculations and system specifications.</li>"
             "<li>Details of the products to be used, because systems must use approved products.</li>"
             "</ul>"
             "<p>Submissions are made through the authority’s electronic services by a consultant or contractor registered "
             "with Civil Defence. Preparing the package to the code and to the authority’s drawing conventions reduces the "
             "number of comments raised during review.</p>")},
        {"id": "process", "toc": "Process", "h2": "How does the Civil Defence approval process work?",
         "html": (
             "<ol>"
             "<li><strong>Review the building use and size.</strong> These decide the systems and the standard to apply.</li>"
             "<li><strong>Design the fire safety systems.</strong> The architect and the MEP engineer coordinate escape "
             "routes, compartmentation and the active systems.</li>"
             "<li><strong>Submit the design for approval.</strong> A registered consultant submits online and tracks "
             "comments.</li>"
             "<li><strong>Respond to comments.</strong> Revised drawings or documents are resubmitted until the design "
             "is approved.</li>"
             "<li><strong>Install and commission.</strong> Contractors install the systems as approved and obtain test and "
             "commissioning certificates.</li>"
             "<li><strong>Final inspection.</strong> The authority inspects. After a successful inspection, the "
             "completion certificate is issued.</li>"
             "</ol>"
             "<p>Timelines depend on the project and the quality of the submission, so we do not publish fixed durations.</p>")},
        {"id": "inspection", "toc": "Inspection tips", "h2": "How do you prepare for the ADCD inspection?",
         "html": (
             "<p>Before the inspection, make sure the installed systems match the approved design and work as intended. "
             "A short checklist helps:</p>"
             "<ul>"
             "<li>Detectors and sounders are tested and zoned correctly.</li>"
             "<li>Sprinkler and hose-reel systems are commissioned.</li>"
             "<li>Emergency lighting and exit signs work and are in the right places.</li>"
             "<li>Fire doors close properly and escape routes are clear.</li>"
             "<li>Installers’ test and commissioning certificates are ready to show.</li>"
             "</ul>"
             "<p>A failed inspection means a re-inspection and delay, so it is worth walking the building against the "
             "approved drawings first. Al Ain Approval coordinates with the contractors and the inspector so that your "
             'project is ready. Explore our wider <a href="services.html#civil-defense">Civil Defence approval '
             "services</a>.</p>")},
    ],
    "faq": [
        ("What does ADCD stand for?",
         "ADCD stands for the Abu Dhabi Civil Defence Authority, which regulates fire and life safety in buildings across Abu Dhabi emirate, including Al Ain."),
        ("Is Civil Defence approval required for a villa in Al Ain?",
         "Fire and life safety requirements apply to residential buildings as well as commercial and industrial ones. The systems required depend on the type and size of the building, so confirm them at the design stage."),
        ("Who submits to Civil Defence?",
         "Submissions are made through the authority’s electronic services by a consultant or contractor registered with Civil Defence."),
        ("When is the Civil Defence completion certificate issued?",
         "After construction, the installed systems are inspected. Once they pass, the completion certificate is issued. It is needed before the building can be occupied."),
        ("Can I use any fire safety products?",
         "No. Fire safety systems must use products approved for use, and the submission should show which products will be installed."),
        ("What if the final inspection fails?",
         "The defects must be corrected and a re-inspection requested. To avoid delay, check the installed systems against the approved design before you request the inspection."),
    ],
})
