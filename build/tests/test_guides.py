import json
import re
import tempfile
import unittest
from pathlib import Path

from build import build as b
from build import site
from build.content.guides import GUIDES
from build.tests.test_build import FORBIDDEN_CLAIMS

REPO = Path(__file__).resolve().parents[2]


class Guides(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.pages = b.render_all(cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def read(self, path):
        return (self.out / path).read_text(encoding="utf-8")

    def test_seven_guides(self):
        self.assertEqual(len(GUIDES), 7)

    def test_guide_pages(self):
        heroes = set()
        for g in GUIDES:
            with self.subTest(page=g["path"]):
                html = self.read(g["path"])
                self.assertLessEqual(len(g["title"]), 60)
                self.assertLessEqual(len(g["description"]), 155)
                self.assertEqual(len(re.findall(r"<h1[^>]*>", html)), 1)
                for kind in ("FAQPage", "Service", "BreadcrumbList"):
                    self.assertIn(f'"@type": "{kind}"', html)
                self.assertIn('href="contact.html', html)
                self.assertEqual(len(g["faq"]), 6)
                raw = (g["short"] + " " + " ".join(s["h2"] + " " + s["html"] for s in g["sections"]) + " "
                       + " ".join(q + " " + a for q, a in g["faq"]))
                words = len(re.sub(r"<[^>]+>", " ", raw).split())
                self.assertTrue(900 <= words <= 1300, words)
                self.assertNotIn("Defense", html)
                for claim in FORBIDDEN_CLAIMS:
                    self.assertNotIn(claim, html, claim)
                self.assertNotIn(g["photo"], heroes, "hero photo reused")
                heroes.add(g["photo"])
                for other in GUIDES:
                    if other is not g:
                        self.assertIn(f'href="{other["path"]}"', html)

    def test_home_alt_and_nap(self):
        html = self.read("index.html")
        self.assertEqual(re.findall(r'<img[^>]*alt=""', html), [])
        self.assertTrue(html.startswith("<!DOCTYPE html>") or "<title>Al Ain Approvals" in html)
        self.assertIn("Al Ain Approvals", html)
        self.assertIn("Al Ain Approval ", html)
        tel = site.CONTACT["phone_tel"]
        for page in ("index.html", "contact.html", "about.html"):
            h = self.read(page)
            self.assertIn(f"tel:{tel}", h, page)
            ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
            phones = {d.get("telephone") for d in ld if d.get("telephone")}
            self.assertTrue(phones <= {tel}, (page, phones))


if __name__ == "__main__":
    unittest.main()
