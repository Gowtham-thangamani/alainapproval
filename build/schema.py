"""JSON-LD builders. Every function returns a dict; components.head() serialises them."""
from . import site

CTX = "https://schema.org"
LOGO = f"{site.SITE_URL}/images/brand/logo.png"
DEFAULT_IMAGE = f"{site.SITE_URL}/images/og/al-ain-architecture.jpg"
SAME_AS = [s["url"] for s in site.SOCIALS]


def _address():
    return {
        "@type": "PostalAddress",
        "streetAddress": "Office 1303 - 1304, 13th Floor, Addax Tower, Reem Island",
        "addressLocality": "Abu Dhabi",
        "addressCountry": "AE",
    }


def organization():
    return {
        "@context": CTX,
        "@type": "Organization",
        "name": site.BRAND_LONG,
        "alternateName": site.BRAND,
        "url": site.SITE_URL,
        "logo": LOGO,
        "parentOrganization": {"@type": "Organization", "name": site.PARENT["name"], "url": site.PARENT["url"]},
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": site.CONTACT["phone_tel"],
            "email": site.CONTACT["email"],
            "contactType": "customer service",
            "areaServed": "AE",
            "availableLanguage": ["English", "Arabic"],
        },
        "sameAs": SAME_AS,
    }


def professional_service():
    return {
        "@context": CTX,
        "@type": "ProfessionalService",
        "name": site.BRAND_LONG,
        "alternateName": site.BRAND,
        "url": site.SITE_URL,
        "logo": LOGO,
        "image": DEFAULT_IMAGE,
        "description": "Authority approval consultancy in Al Ain and Abu Dhabi: Municipality, Civil Defence, Environmental, Traffic & Transport, utilities and NOC approvals, plus engineering design services.",
        "telephone": site.CONTACT["phone_tel"],
        "email": site.CONTACT["email"],
        "address": _address(),
        "geo": {"@type": "GeoCoordinates", "latitude": "24.4876", "longitude": "54.3568"},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "08:00",
            "closes": "18:00",
        }],
        "areaServed": [{"@type": "City", "name": "Al Ain"}, {"@type": "City", "name": "Abu Dhabi"}],
        "serviceType": [s["title"] for s in site.AUTHORITY_SERVICES],
        "sameAs": SAME_AS,
    }


def website():
    return {
        "@context": CTX,
        "@type": "WebSite",
        "name": site.BRAND_LONG,
        "url": site.SITE_URL,
        "potentialAction": {
            "@type": "SearchAction",
            "target": {"@type": "EntryPoint", "urlTemplate": f"{site.SITE_URL}/blog.html?q={{search_term_string}}"},
            "query-input": "required name=search_term_string",
        },
    }


def breadcrumbs(items):
    """items: list of (name, absolute-or-relative url). Relative urls are made absolute."""
    out = []
    for i, (name, url) in enumerate(items, 1):
        if not url.startswith("http"):
            url = f"{site.SITE_URL}/{url}" if url != "index.html" else f"{site.SITE_URL}/"
        out.append({"@type": "ListItem", "position": i, "name": name, "item": url})
    return {"@context": CTX, "@type": "BreadcrumbList", "itemListElement": out}


def faq_schema(items):
    return {
        "@context": CTX,
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }


def service_schema(name, description, url):
    return {
        "@context": CTX,
        "@type": "Service",
        "serviceType": name,
        "name": name,
        "description": description,
        "url": url if url.startswith("http") else f"{site.SITE_URL}/{url}",
        "areaServed": [{"@type": "City", "name": "Al Ain"}, {"@type": "City", "name": "Abu Dhabi"}],
        "provider": {
            "@type": "ProfessionalService",
            "name": site.BRAND_LONG,
            "url": site.SITE_URL,
            "telephone": site.CONTACT["phone_tel"],
        },
    }


def article_schema(headline, description, url, image, date_published, date_modified, section):
    return {
        "@context": CTX,
        "@type": "Article",
        "headline": headline,
        "description": description,
        "url": url if url.startswith("http") else f"{site.SITE_URL}/{url}",
        "image": image if image.startswith("http") else f"{site.SITE_URL}/{image}",
        "datePublished": date_published,
        "dateModified": date_modified,
        "articleSection": section,
        "author": {"@type": "Organization", "name": site.BRAND_LONG, "url": site.SITE_URL},
        "publisher": {"@type": "Organization", "name": site.BRAND_LONG, "logo": {"@type": "ImageObject", "url": LOGO}},
        "mainEntityOfPage": url if url.startswith("http") else f"{site.SITE_URL}/{url}",
    }


def collection_page(name, url, description=""):
    return {
        "@context": CTX,
        "@type": "CollectionPage",
        "name": name,
        "description": description,
        "url": url if url.startswith("http") else f"{site.SITE_URL}/{url}",
        "isPartOf": {"@type": "WebSite", "name": site.BRAND_LONG, "url": site.SITE_URL},
    }


def item_list(items):
    """items: list of dicts with title + href (relative)."""
    return {
        "@context": CTX,
        "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": it["title"], "url": f"{site.SITE_URL}/{it['href']}"}
            for i, it in enumerate(items, 1)
        ],
    }
