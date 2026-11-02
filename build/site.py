"""Site-wide facts and the service registry. Copy business facts exactly (spec §3)."""

SITE_URL = "https://www.alainapproval.com"
BRAND = "Al Ain Approval"
BRAND_LONG = "Al Ain Approval Services"
GA_ID = "G-RE90M6GF4S"
TOPBAR = "Authority approval consultancy - Al Ain & Abu Dhabi"
TAGLINE = "Authority approval consultancy in Al Ain and Abu Dhabi. Expert guidance for permits, NOCs and engineering approvals."
COPYRIGHT_YEAR = 2026

CONTACT = {
    "phone": "+971 2 546 4741",
    "phone_tel": "+97125464741",
    "mobile": "+971 50 351 2542",
    "mobile_tel": "+971503512542",
    "whatsapp_digits": "971503512542",
    "email": "info@alainapproval.com",
    "hours": "Monday – Friday, 8:00 AM – 6:00 PM",
    "hours_note": "(Excluding public holidays)",
}

OFFICES = [
    {
        "city": "Abu Dhabi",
        "lines": ["Office 1303 - 1304, 13th Floor", "Addax Tower", "Reem Island, Abu Dhabi"],
        "phone": "+971 2 546 4741",
        "tel": "+97125464741",
        "illustration": "building",
    },
    {
        "city": "Dubai",
        "lines": ["Office 3409, 34th Floor", "The Citadel Tower", "Business Bay, Dubai"],
        "phone": "+971 4 285 1590",
        "tel": "+97142851590",
        "illustration": "urban-planning",
    },
    {
        "city": "Sharjah",
        "lines": ["10th Floor, City Gate Tower", "Al Ittihad Street", "Sharjah"],
        "phone": "+971 6 561 0096",
        "tel": "+97165610096",
        "illustration": "municipality",
    },
]

USA_OFFICE = {
    "name": "DAS International Consulting Group LLC",
    "lines": ["1712 Pioneer Ave, Suite 101", "Cheyenne, WY 82001, United States"],
    "url": "https://www.dasinternationalconsulting.com",
}

SOCIALS = [
    {"name": "LinkedIn", "url": "https://www.linkedin.com/company/al-ain-approval", "icon": "linkedin"},
    {"name": "Instagram", "url": "https://www.instagram.com/alainapprovals", "icon": "instagram"},
    {"name": "Facebook", "url": "https://www.facebook.com/alainapproval", "icon": "facebook"},
    {"name": "X", "url": "https://x.com/alainapproval", "icon": "x"},
    {"name": "YouTube", "url": "http://www.youtube.com/@alainapprovals", "icon": "youtube"},
]

NETWORK = [
    ("DAS & Partners", "https://www.dasandpartners.com"),
    ("DAS Engineering", "https://www.dasandpartnersengineering.com"),
    ("Energy Talks Middle East", "https://www.energytalksmiddleeast.com"),
    ("Infrastructure Talks", "https://www.infrastructuretalks.com"),
    ("Luxury Architecture Designs", "https://www.luxuryarchitecturedesigns.com"),
    ("Middle East Structural", "https://www.middleeaststructural.com"),
    ("UAE BIM Services", "https://www.uaebim.com"),
    ("Dubai Approval Services", "https://www.dubaiapprovalservices.com"),
    ("Abu Dhabi Approval", "https://www.abudhabi-approval.com"),
    ("Sharjah Approval", "https://www.sharjahapproval.com"),
]

PARENT = {"name": "DAS and Partners Engineering Consultancy", "url": "https://www.dasandpartnersengineering.com"}

NAV = [
    ("Home", "index.html"),
    ("About", "about.html"),
    ("Services", "services.html"),
    ("Insights", "blog.html"),
    ("Contact", "contact.html"),
]

CLIENTS = ["Emaar", "Damac", "Danube Group", "Omniyat", "Hilton", "SRTA", "SRTPI"]


def _auth(slug, title, blurb, illustration, icon):
    return {"slug": slug, "title": title, "blurb": blurb, "illustration": illustration, "icon": icon,
            "href": f"services.html#{slug}", "category": "authority"}


def _eng(slug, title, blurb, illustration, icon):
    return {"slug": slug, "title": title, "blurb": blurb, "illustration": illustration, "icon": icon,
            "href": f"{slug}.html", "category": "engineering"}


AUTHORITY_SERVICES = [
    _auth("municipality", "Municipality Approvals", "Building, land and development-related approvals.", "municipality", "municipality"),
    _auth("civil-defense", "Civil Defense Approvals", "Civil defense requirements and submissions.", "civil-defense", "fire"),
    _auth("environmental", "Environmental Approvals", "Environmental clearances and related submissions.", "environmental", "leaf"),
    _auth("traffic", "Traffic & Transport Approvals", "Roads, access, traffic and transportation-related approvals.", "traffic-transport", "road"),
    _auth("electricity-water", "Electricity & Water Approvals", "Power and water connection approvals.", "electricity-water", "electricity"),
    _auth("sewerage", "Sewerage Approvals", "Sewerage and wastewater network approvals.", "sewerage", "water"),
    _auth("urban-planning", "Urban Planning Approvals", "Land use, master planning and zoning approvals.", "urban-planning", "planning"),
    _auth("utilities", "Utilities & Connections", "Coordination for all utility connections.", "utilities", "pipe"),
    _auth("telecom", "Telecom Approvals", "Telecommunications infrastructure approvals.", "telecom", "telecom"),
    _auth("construction", "Construction & Demolition Permits", "Construction, demolition and site-related approvals.", "construction-demolition", "crane"),
    _auth("noc", "NOC Services", "NOCs from relevant authorities and stakeholders.", "noc", "documents"),
]

ENGINEERING_SERVICES = [
    _eng("idas-approval", "IDAS Approval", "Support for IDAS design approval submissions.", "idas", "layers"),
    _eng("storm-water-network-design", "Storm Water Network Design", "Stormwater drainage design and calculations.", "storm-water", "water"),
    _eng("road-design-and-traffic-diversions", "Road Design & Traffic Diversions", "Road design and temporary traffic diversion plans.", "road-design", "road"),
    _eng("district-cooling-design", "District Cooling Design", "District cooling network design and coordination.", "district-cooling", "cooling"),
    _eng("pipeline-design", "Pipeline Design", "Pipeline network design and compliance support.", "pipeline", "pipe"),
    _eng("parking-design", "Parking Design", "Parking layout and design as per standards.", "parking", "parking"),
    _eng("building-entrance-approval", "Building Entrance Approval", "Building entrance design and approval support.", "building-entrance", "entrance"),
    _eng("villa-design", "Villa Design", "Architectural and engineering design for villas.", "villa", "villa"),
    _eng("building-design", "Building Design", "Concept and detailed building design.", "building", "building"),
    _eng("buildings-structural-evaluation", "Buildings Structural Evaluation", "Structural assessment and evaluation reports.", "structural-evaluation", "structure"),
]

ALL_SERVICES = AUTHORITY_SERVICES + ENGINEERING_SERVICES

# Cards that link to a section rather than a dedicated service page.
LINK_CARDS = {
    "engineering-design": {
        "slug": "engineering-design", "title": "Engineering Design",
        "blurb": "Architectural and engineering design support aligned with authority requirements.",
        "illustration": "building", "icon": "building", "href": "services.html#engineering", "category": "engineering",
    },
}

_INDEX = {s["slug"]: s for s in ALL_SERVICES}
_INDEX.update(LINK_CARDS)


def service(slug: str) -> dict:
    """Look up a service (or link card) by slug. Raises KeyError for unknown slugs."""
    return _INDEX[slug]


# Options for the "Service required" select on lead forms.
FORM_SERVICE_OPTIONS = [s["title"] for s in ALL_SERVICES] + ["General consultation", "Other"]
