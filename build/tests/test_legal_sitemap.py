import json
import re
import tempfile
import unittest
from pathlib import Path

from build import build as b
from build import site
from build.check import check_site
from build.tests.test_articles import ARTICLES

REPO = Path(__file__).resolve().parents[2]
ENGINEERING = [s["href"] for s in site.ENGINEERING_SERVICES]
GUIDE_PAGES = ["al-ain-city-municipality-approval.html", "adcd-approval-al-ain.html", "aadc-noc-al-ain.html",
               "tamm-building-permit-al-ain.html", "itc-traffic-approval-al-ain.html", "villa-permit-al-ain.html",
               "completion-certificate-al-ain.html"]
PUBLIC = ["/", "about.html", "services.html", "blog.html", "contact.html", "privacy.html", "terms.html", "sitemap.html"] + ENGINEERING + GUIDE_PAGES + ARTICLES


class LegalAndSitemap(unittest.TestCase):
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

    def test_no_pending_or_real_problems(self):
        self.assertEqual(b.TRANSITIONAL, set(), "all transitional targets must be drained")
        self.assertEqual(self.problems, [])

    def test_privacy_and_terms(self):
        privacy = self.read("privacy.html")
        self.assertIn("Information We Collect", privacy)
        self.assertEqual(len(re.findall(r'<section id="[^"]+" class="legal-section"', privacy)), 11)
        self.assertIn('data-toc', privacy)
        self.assertEqual(len(re.findall(r"<h1[^>]*>", privacy)), 1)
        terms = self.read("terms.html")
        self.assertEqual(len(re.findall(r'<section id="[^"]+" class="legal-section"', terms)), 14)
        self.assertIn("Agreement", terms)
        self.assertIn("No Guarantee of Approval", terms)
        for html in (privacy, terms):
            self.assertNotIn("<i ", html)
            self.assertNotIn("Layout concept", html)

    def test_sitemap_page(self):
        html = self.read("sitemap.html")
        for s in site.ALL_SERVICES:
            self.assertIn(f'href="{s["href"]}"', html, s["slug"])
        for a in ARTICLES:
            self.assertIn(f'href="{a}"', html, a)
        for href in ("privacy.html", "terms.html", "about.html", "contact.html", "blog.html"):
            self.assertIn(f'href="{href}"', html)
        self.assertIn("Find your way.", html)

    def test_sitemap_xml(self):
        xml = (self.out / "sitemap.xml").read_text(encoding="utf-8")
        locs = re.findall(r"<loc>([^<]+)</loc>", xml)
        expected = sorted(f"{site.SITE_URL}/{p}" if p != "/" else f"{site.SITE_URL}/" for p in PUBLIC)
        self.assertEqual(sorted(locs), expected)
        self.assertEqual(xml.count("<lastmod>2026-11-02</lastmod>"), len(PUBLIC))
        self.assertNotIn("admin/", xml)

    def test_manifest_and_llms(self):
        manifest = json.loads((REPO / "site.webmanifest").read_text(encoding="utf-8"))
        srcs = [i["src"] for i in manifest["icons"]]
        self.assertIn("images/favicon/icon-192.png", srcs)
        self.assertIn("images/favicon/icon-512.png", srcs)
        self.assertEqual(manifest["theme_color"], "#B51E29")
        self.assertEqual(manifest["background_color"], "#F8F5EF")
        llms = (REPO / "llms.txt").read_text(encoding="utf-8")
        for a in ARTICLES:
            self.assertIn(f"{site.SITE_URL}/{a}", llms)
        self.assertIn("Monday", llms)
        self.assertNotIn("Saturday", llms)
        self.assertIn("sitemap.html", llms)
        for g in GUIDE_PAGES:
            self.assertIn(f"{site.SITE_URL}/{g}", llms)


if __name__ == "__main__":
    unittest.main()
