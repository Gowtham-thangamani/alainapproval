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
        for sid in ("hero", "trust", "expertise", "process", "clients", "cta"):
            self.assertIn(f'id="{sid}"', html, sid)
        self.assertIn("From application to approval", html)
        self.assertIn("Approvals simplified.", html)
        self.assertIn('aria-current="page"', html)
        for claim in FORBIDDEN_CLAIMS:
            self.assertNotIn(claim, html, claim)
        self.assertIn('"@type": "ProfessionalService"', html)


if __name__ == "__main__":
    unittest.main()
