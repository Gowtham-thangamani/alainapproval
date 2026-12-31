import re
import tempfile
import unittest
from pathlib import Path

from build import build as b
from build.check import check_site
from build.tests.test_build import FORBIDDEN_CLAIMS

REPO = Path(__file__).resolve().parents[2]
ARTICLES = [
    "blog/al-ain-aviation-noc-guide.html",
    "blog/al-ain-heritage-approval-guide.html",
    "blog/al-ain-business-licence-guide.html",
    "blog/al-ain-pest-control-permit-guide.html",
    "blog/al-ain-farm-licence-economic-activities-guide.html",
    "blog/al-ain-holiday-home-licence-guide.html",
    "blog/al-ain-padel-court-permit-guide.html",
    "blog/al-ain-shop-sign-permit-guide.html",
    "blog/al-ain-livestock-farm-permit-guide.html",
    "blog/al-ain-ramadan-tent-permit-2027-guide.html",
    "blog/al-ain-urban-plan-2040-guide.html",
    "blog/emirate-dna-al-ain-architecture-guide.html",
    "blog/abu-dhabi-circular-9-2026-al-ain-construction.html",
    "blog/complete-guide-municipality-approvals.html",
    "blog/civil-defense-fire-safety-requirements.html",
    "blog/environmental-impact-assessment-guide.html",
    "blog/trade-license-renewal-guide-2026.html",
]


class Articles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.pages = b.render_all(cls.out)
        cls.paths = [p.path for p in cls.pages]
        cls.real, cls.pending = b.split_problems(check_site(cls.out, cls.paths, asset_root=REPO))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def read(self, path):
        return (self.out / path).read_text(encoding="utf-8")

    def test_articles_built(self):
        for path in ARTICLES:
            with self.subTest(page=path):
                self.assertIn(path, self.paths, f"{path} not built")
                html = self.read(path)
                self.assertEqual(len(re.findall(r"<h1[^>]*>", html)), 1)
                self.assertIn('"@type": "Article"', html)
                self.assertIn('"datePublished"', html)
                self.assertIn('id="toc"', html)
                self.assertIn('href="../blog.html"', html)
                for bad in ("Comments (", "Read More", "Ahmed Al Mansouri", "unsplash", "fa-", "Leave a Comment"):
                    self.assertNotIn(bad, html, bad)
                for claim in FORBIDDEN_CLAIMS:
                    self.assertNotIn(claim, html, claim)
        self.assertEqual(self.real, [])

    def test_insights_lists_four(self):
        self.assertIn("blog.html", self.paths)
        html = self.read("blog.html")
        for path in ARTICLES:
            self.assertIn(f'href="{path}"', html, path)
        self.assertIn("data-search", html)
        self.assertIn('data-chip="all"', html)
        self.assertEqual(html.count("data-searchable="), len(ARTICLES))
        self.assertIn('action="subscribe-handler.php"', html)
        self.assertIn("Insights that move", html)
        self.assertNotIn("Unsubscribe any time", html)
        for bad in ("12 Comments", "Admin</span>", "pagination", "Read More"):
            self.assertNotIn(bad, html, bad)

    def test_subscribe_handler(self):
        php = (REPO / "subscribe-handler.php").read_text(encoding="utf-8")
        self.assertIn("/api/subscribers", php)
        self.assertIn("alain-approval", php)
        self.assertIn("FILTER_VALIDATE_EMAIL", php)

    def test_legacy_fragments(self):
        body = (REPO / "build/content/articles/trade-license-body.html").read_text(encoding="utf-8")
        self.assertIn('<h2 id="why-renewal">', body)
        self.assertNotIn("<h1", body)
        for bad in ("unsplash", "author-box", "fa-", "post-tags", "comments-section", "cta-box"):
            self.assertNotIn(bad, body, bad)
        privacy = (REPO / "build/content/legal/privacy.html").read_text(encoding="utf-8")
        terms = (REPO / "build/content/legal/terms.html").read_text(encoding="utf-8")
        agreement = (REPO / "build/content/legal/terms-agreement.html").read_text(encoding="utf-8")
        self.assertTrue(privacy.lstrip().startswith('<section id="introduction">'), privacy[:80])
        self.assertTrue(terms.lstrip().startswith('<section id="acceptance">'), terms[:80])
        self.assertEqual(privacy.count("<section "), 11)
        self.assertEqual(terms.count("<section "), 14)
        self.assertIn("Agreement", agreement)
        self.assertNotIn("agreement-notice", terms)
        for frag in (privacy, terms):
            self.assertNotIn("<i ", frag)


if __name__ == "__main__":
    unittest.main()
