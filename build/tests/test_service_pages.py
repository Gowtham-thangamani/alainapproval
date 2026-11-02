import re
import tempfile
import unittest
from pathlib import Path

from build import build as b
from build import site
from build.check import check_site
from build.tests.test_build import FORBIDDEN_CLAIMS

REPO = Path(__file__).resolve().parents[2]


class ServicePages(unittest.TestCase):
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

    def test_idas(self):
        self.assertIn("idas-approval.html", self.paths)
        html = self.read("idas-approval.html")
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)
        self.assertEqual(len(h1), 1)
        self.assertIn("IDAS Approval", h1[0])
        for sid in ("overview", "scope", "requirements", "consult", "process", "faq", "related", "cta"):
            self.assertIn(f'id="{sid}"', html, sid)
        self.assertIn("data-lead-form", html)
        self.assertIn('name="service" value="IDAS Approval"', html)
        self.assertIn('"@type": "Service"', html)
        self.assertIn('"name": "IDAS Approval"', html)
        self.assertIn('"@type": "FAQPage"', html)
        self.assertGreaterEqual(html.count('class="faq-item"'), 3)
        self.assertEqual(self.real, [])
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)

    def test_all_ten(self):
        for svc in site.ENGINEERING_SERVICES:
            path = svc["href"]
            with self.subTest(page=path):
                self.assertIn(path, self.paths, f"{path} not built")
                html = self.read(path)
                h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)
                self.assertEqual(len(h1), 1, "exactly one h1")
                h1_text = re.sub(r"<[^>]+>", " ", h1[0])
                for word in svc["title"].replace("&", "&amp;").split()[:2]:
                    self.assertIn(word.replace("&amp;", "&"), re.sub(r"&amp;", "&", h1_text), f"h1 contains {word}")
                self.assertIn('id="faq"', html)
                self.assertGreaterEqual(html.count('class="faq-item"'), 3)
                self.assertIn('"@type": "Service"', html)
                self.assertIn(f'"name": "{svc["title"].replace("&", "&")}"', html.replace("\u0026", "&"))
                self.assertIn('"@type": "BreadcrumbList"', html)
                self.assertIn('id="related"', html)
                for claim in FORBIDDEN_CLAIMS:
                    self.assertNotIn(claim, html, claim)
        self.assertEqual(self.real, [])


if __name__ == "__main__":
    unittest.main()
