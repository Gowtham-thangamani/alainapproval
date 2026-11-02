import tempfile
import unittest
from pathlib import Path

from build import build as b
from build.check import check_site

REPO = Path(__file__).resolve().parents[2]
FORBIDDEN_CLAIMS = ("95%", "500+", "10K", "150+", "Money Back", "24/7", "3-5 times", "guarantee")


class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.pages = b.render_all(cls.out)
        b.write_sitemap(cls.out, cls.pages, today="2026-11-02")
        cls.paths = [p.path for p in cls.pages]
        cls.problems = check_site(cls.out, cls.paths, asset_root=REPO)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def read(self, path):
        return (self.out / path).read_text(encoding="utf-8")

    def test_site_checks_pass(self):
        real, pending = b.split_problems(self.problems)
        self.assertEqual(real, [])
        for pr in pending:
            self.assertTrue(any(t in pr for t in b.TRANSITIONAL), pr)

    def test_home_renders_sections(self):
        self.assertIn("index.html", self.paths)
        html = self.read("index.html")
        for sid in ("hero", "trust", "expertise", "engineering", "process", "clients", "cta"):
            self.assertIn(f'id="{sid}"', html, sid)
        # Every service in the catalogue is linked from the home page (owner request, 2026-11-02).
        for slug in ("municipality", "civil-defense", "environmental", "traffic", "electricity-water", "sewerage",
                     "urban-planning", "utilities", "telecom", "construction", "noc"):
            self.assertIn(f'href="services.html#{slug}"', html, slug)
        for page in ("idas-approval", "storm-water-network-design", "road-design-and-traffic-diversions",
                     "district-cooling-design", "pipeline-design", "parking-design", "building-entrance-approval",
                     "villa-design", "building-design", "buildings-structural-evaluation"):
            self.assertIn(f'href="{page}.html"', html, page)
        self.assertEqual(html.count('data-category="authority"'), 11)
        self.assertEqual(html.count('data-category="engineering"'), 10)
        self.assertIn("From application to approval", html)
        self.assertIn("Approvals simplified.", html)
        self.assertIn('aria-current="page"', html)
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)
        self.assertIn('"@type": "ProfessionalService"', html)

    def test_about_sections(self):
        self.assertIn("about.html", self.paths)
        html = self.read("about.html")
        for sid in ("hero", "story", "values", "disciplines", "approach", "cta"):
            self.assertIn(f'id="{sid}"', html, sid)
        self.assertIn("Our mission", html)
        self.assertIn("Our vision", html)
        self.assertIn("Clear direction.", html)
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)
        self.assertIn('"@type": "BreadcrumbList"', html)

    def test_services_anchors_and_detail(self):
        self.assertIn("services.html", self.paths)
        html = self.read("services.html")
        for slug in ("municipality", "civil-defense", "environmental", "traffic", "electricity-water", "sewerage",
                     "urban-planning", "utilities", "telecom", "construction", "noc"):
            self.assertIn(f'id="{slug}"', html, slug)
        self.assertIn('id="engineering"', html)
        self.assertIn("Fire Safety Certificates", html)
        self.assertIn("Grease Trap Approvals", html)
        for href in ("idas-approval.html", "villa-design.html", "buildings-structural-evaluation.html"):
            self.assertIn(f'href="{href}"', html)
        self.assertEqual(html.count('data-category="authority"'), 11)
        self.assertEqual(html.count('data-category="engineering"'), 10)
        self.assertIn("Our NOC services include:", html)  # acronym keeps its case, suffix not repeated
        self.assertIn("Our Municipality services include:", html)
        self.assertNotIn("services services include", html)
        self.assertIn('data-filter="authority"', html)
        self.assertIn('"@type": "ItemList"', html)
        self.assertIn('"@type": "FAQPage"', html)
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)
        for phrase in ("relationships with", "expedite", "unmatched", "minimize processing times", "faster"):
            self.assertNotIn(phrase, html.lower(), phrase)

    def test_contact_form_contract(self):
        self.assertIn("contact.html", self.paths)
        html = self.read("contact.html")
        import re
        form = re.search(r'<form[^>]*id="contact-form"[^>]*>(.*?)</form>', html, re.S)
        self.assertIsNotNone(form, "contact form present")
        tag = re.search(r'<form[^>]*id="contact-form"[^>]*>', html).group(0)
        for attr in ('data-lead-form', 'action="contact-handler.php"', 'method="post"', 'enctype="multipart/form-data"'):
            self.assertIn(attr, tag, attr)
        names = sorted(set(re.findall(r'name="([^"]+)"', form.group(1))))
        self.assertEqual(names, ["attachment[]", "company", "consent", "email", "message", "name", "phone", "service", "subject", "website"])
        self.assertEqual(len(re.findall(r"<option", form.group(1))), 24)  # placeholder + 21 services + general + other
        for city in ("Abu Dhabi", "Dubai", "Sharjah"):
            self.assertIn(f"<h3>{city}" if False else city, html)
        self.assertIn("Monday – Friday", html)
        self.assertIn('id="faq"', html)
        self.assertIn("wa.me/971503512542", html)
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)


if __name__ == "__main__":
    unittest.main()
