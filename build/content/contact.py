"""Contact page — reference 05-contact."""
from urllib.parse import quote_plus

from .. import schema, site
from ..components import (Page, button, cta_band, esc, eyebrow, faq, headline, hero, icon, illustration, section)

TITLE = "Contact Us | Al Ain Approval Services - Get Expert Consultation Today"
DESCRIPTION = ("Contact Al Ain Approval for Municipality, Civil Defense & NOC approvals. Abu Dhabi office: +971 2 546 4741. "
               "Mobile/WhatsApp: +971 50 351 2542. Email info@alainapproval.com.")

FAQ = [
    ("What types of approvals do you handle?",
     "Municipality, Civil Defense, environmental, traffic and transport, electricity and water, sewerage, urban planning, "
     "utilities, telecom and construction permits, plus NOCs from the relevant authorities. We also provide the "
     "engineering design services that support those approvals."),
    ("Do you work on projects in both Abu Dhabi and Al Ain?",
     "Yes. We specialise in Al Ain and the wider Abu Dhabi emirate, and our offices in Abu Dhabi, Dubai and Sharjah mean "
     "we can support projects elsewhere in the UAE through the DAS and Partners network."),
    ("What information do you need to start?",
     "Typically a trade licence copy, Emirates ID or passport copies, property documents such as a title deed or tenancy "
     "contract and, for construction-related approvals, the architectural and MEP drawings. We provide a checklist "
     "tailored to your specific application during the initial consultation."),
    ("How long does the approval process take?",
     "It depends on the approval type, the authority and how complete the submission is. We give you a realistic "
     "estimate at the initial consultation, prepare the submission to minimise technical comments, and keep you "
     "informed throughout."),
    ("Can you assist with existing projects or only new ones?",
     "Both. We regularly take over applications that have stalled or been rejected: we review the authority’s comments, "
     "prepare the responses and any additional documentation, and resubmit on your behalf."),
    ("How can I get a quote?",
     "Send us the form above, call, or message us on WhatsApp. After a short consultation to understand your scope we "
     "provide a written quotation that separates government fees from our service fees, so you know exactly what you "
     "are paying for."),
]


def contact_tiles(p: Page) -> str:
    c = site.CONTACT
    tiles = [
        ("phone", "Call Us", c["phone"], f'tel:{c["phone_tel"]}', ""),
        ("mobile", "WhatsApp / Mobile", c["mobile"], f'https://wa.me/{c["whatsapp_digits"]}', ' target="_blank" rel="noopener"'),
        ("mail", "Email Us", c["email"], f'mailto:{c["email"]}', ""),
    ]
    return '<div class="contact-tiles">' + "".join(
        f'<a class="tile" href="{href}"{extra}>{icon(p, ic, 28)}<span><small>{label}</small><strong>{value}</strong></span>'
        f'{icon(p, "arrow-right", 20, "tile__arrow")}</a>' for ic, label, value, href, extra in tiles) + "</div>"


def office_cards(p: Page) -> str:
    cards = []
    for o in site.OFFICES:
        q = quote_plus(", ".join(o["lines"]) + ", United Arab Emirates")
        lines = "<br>".join(o["lines"])
        cards.append(
            f'<a class="office-card" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">'
            f'{illustration(p, o["illustration"])}<div><h3>{icon(p, "location", 20)}{o["city"]}</h3><p>{lines}</p></div>'
            f'{icon(p, "arrow-right", 22, "card__arrow")}</a>')
    hours = (f'<div class="hours-card">{icon(p, "clock", 40)}<div><h3>Office Hours</h3>'
             f'<p>{site.CONTACT["hours"].replace(", ", "<br>")}<br>{site.CONTACT["hours_note"]}</p></div>'
             f'{illustration(p, "building")}</div>')
    return f'<div class="office-list-cards">{"".join(cards)}{hours}</div>'


def contact_form(p: Page) -> str:
    options = '<option value="">Select a service</option>' + "".join(
        f'<option value="{esc(s["title"])}" data-slug="{s["slug"]}">{s["title"]}</option>' for s in site.ALL_SERVICES
    ) + '<option value="General consultation">General consultation</option><option value="Other">Other</option>'
    return (
        '<form class="form" id="contact-form" data-lead-form action="contact-handler.php" method="post" enctype="multipart/form-data" novalidate>'
        '<input type="hidden" name="subject" value="Website enquiry">'
        '<div class="form-grid">'
        '<div class="field"><label for="c-name">Full Name <abbr title="required">*</abbr></label><input id="c-name" type="text" name="name" required autocomplete="name"></div>'
        '<div class="field"><label for="c-email">Email Address <abbr title="required">*</abbr></label><input id="c-email" type="email" name="email" required autocomplete="email"></div>'
        '<div class="field"><label for="c-phone">Phone Number <abbr title="required">*</abbr></label><input id="c-phone" type="tel" name="phone" required autocomplete="tel"></div>'
        '<div class="field"><label for="c-company">Company Name</label><input id="c-company" type="text" name="company" autocomplete="organization"></div>'
        f'<div class="field field--full"><label for="c-service">Service Required <abbr title="required">*</abbr></label><select id="c-service" name="service" required>{options}</select></div>'
        '<div class="field field--full"><label for="c-message">Project Details <abbr title="required">*</abbr></label>'
        '<textarea id="c-message" name="message" rows="5" required placeholder="Please share a brief overview of your project, site location and requirements."></textarea></div>'
        f'<label class="field-file" for="c-files">{icon(p, "attachment", 24)}<span><strong>Attach Documents (Optional)</strong>'
        '<span>Upload relevant plans, drawings or documents (PDF, JPG, PNG, DOC)</span></span><span class="field-file__names"></span>'
        f'{icon(p, "upload", 24)}<input id="c-files" type="file" name="attachment[]" multiple accept=".pdf,.jpg,.jpeg,.png,.doc,.docx"></label>'
        '</div>'
        '<label class="consent"><input type="checkbox" name="consent" required><span>I agree to the processing of my personal data in '
        f'accordance with the <a href="{p.root}privacy.html">Privacy Policy</a> for the purpose of responding to my inquiry. <abbr title="required">*</abbr></span></label>'
        '<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>'
        '<div class="alert" role="status" aria-live="polite" hidden></div>'
        f'<button class="btn btn-primary" type="submit"><span>Send Inquiry</span>{icon(p, "arrow-right", 18)}</button>'
        '</form>')


def build():
    p = Page(
        path="contact.html", title=TITLE, description=DESCRIPTION, active="Contact", og_image="abu-dhabi-skyline",
        schema=[schema.breadcrumbs([("Home", "index.html"), ("Contact", "contact.html")]), schema.professional_service(),
                schema.faq_schema(FAQ)],
        body_class="page-contact",
    )
    body = [hero(
        p, "Contact us", headline("Let’s talk about", "your project.", tag="h1"),
        "Get expert guidance for authority approvals, permits and compliance in Al Ain and Abu Dhabi.",
        [], "abu-dhabi-skyline", "Abu Dhabi waterfront skyline with a palm-lined promenade", meta=contact_tiles(p),
    )]
    body.append(section(
        f'<div class="grid-2"><div id="enquiry">{eyebrow("Send us an inquiry")}{headline("Tell us about your project.")}'
        f'<p class="section-text" style="margin-bottom:26px">Our team will get back to you with expert guidance.</p>{contact_form(p)}</div>'
        f'<div id="offices">{eyebrow("Our offices")}{headline("Visit us at our offices.")}'
        f'<p class="section-text" style="margin-bottom:26px">We’re here to discuss your project in person.</p>{office_cards(p)}</div></div>',
        tone="white", id="contact"))
    body.append(section(
        faq(p, FAQ, headline("Common questions.", "Quick answers."), layout="split", link=None,
            intro_extra='<p class="section-text">Find answers to common questions about our services, process and getting started.</p>'
                        f'<div class="faq-link">{button("Contact Our Team", "#enquiry", "outline", p=p)}</div>'),
        tone="ivory", id="faq"))
    body.append(cta_band(
        p, "Ready to get started?", "Let’s move your project forward.",
        "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation", "#enquiry"))
    return [(p, "".join(body))]
