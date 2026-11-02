import re
import tempfile
import unittest
from pathlib import Path

from build import build as b
from build.check import check_site

REPO = Path(__file__).resolve().parents[2]


class AdminLogin(unittest.TestCase):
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

    def test_admin_login_restyled_with_legacy_script(self):
        self.assertIn("admin/index.html", self.paths)
        html = (self.out / "admin/index.html").read_text(encoding="utf-8")
        for el in ("loginForm", "email", "password", "successAlert", "errorAlert", "passwordIcon"):
            self.assertIn(f'id="{el}"', html, el)
        self.assertIn('name="robots" content="noindex,nofollow"', html)
        self.assertIn('href="../index.html"', html)
        self.assertIn("sessionStorage.setItem('adminLoggedIn'", html)
        self.assertIn("window.location.href = 'dashboard.html'", html)
        self.assertIn("Administrator", html)
        self.assertEqual(len(re.findall(r"<h1[^>]*>", html)), 1)
        self.assertNotIn("font-awesome", html)
        self.assertNotIn("s3.amazonaws", html)
        self.assertEqual(self.problems, [])
        xml = (self.out / "sitemap.xml").read_text(encoding="utf-8")
        self.assertNotIn("admin/", xml)


if __name__ == "__main__":
    unittest.main()
