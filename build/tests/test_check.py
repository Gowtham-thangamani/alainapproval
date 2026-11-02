import tempfile
import unittest
from pathlib import Path

from build.check import check_site

GOOD = (
    '<!doctype html><html lang="en"><head><title>t</title>'
    '<script type="application/ld+json">{"@type": "Thing"}</script></head>'
    '<body><h1>x</h1><a href="about.html">a</a><a href="#top">t</a><div id="top"></div>'
    '<img src="img/a.png" alt="" width="1" height="1"></body></html>'
)


class CheckSite(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "img").mkdir()
        (self.root / "img" / "a.png").write_bytes(b"x")
        self.write("about.html", GOOD)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, body):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")

    def problems(self, *pages):
        return check_site(self.root, list(pages))

    def test_clean_site_passes(self):
        self.write("index.html", GOOD)
        self.assertEqual(self.problems("index.html", "about.html"), [])

    def test_detects_broken_link_and_anchor(self):
        self.write("index.html", GOOD.replace('href="about.html"', 'href="missing.html"').replace('href="#top"', 'href="#nope"'))
        probs = "\n".join(self.problems("index.html", "about.html"))
        self.assertIn("missing.html", probs)
        self.assertIn("#nope", probs)

    def test_resolves_relative_to_subfolder_and_ignores_external(self):
        self.write("blog/post.html", GOOD.replace('href="about.html"', 'href="../about.html"')
                   .replace('src="img/a.png"', 'src="../img/a.png"')
                   + '<a href="https://example.com/x">e</a><a href="mailto:a@b.c">m</a><a href="tel:+1">t</a>'
                   + '<a href="../contact.html?service=noc#form">q</a>')
        self.write("contact.html", GOOD.replace('id="top"', 'id="form"').replace('href="#top"', 'href="#form"'))
        self.assertEqual(self.problems("blog/post.html", "about.html", "contact.html"), [])

    def test_detects_img_without_dimensions(self):
        self.write("index.html", GOOD.replace('<img src="img/a.png" alt="" width="1" height="1">', '<img src="img/a.png" alt="x">'))
        probs = "\n".join(self.problems("index.html", "about.html"))
        self.assertIn("width/height", probs)

    def test_detects_duplicate_id_and_h1_count(self):
        self.write("index.html", GOOD.replace("<h1>x</h1>", "").replace('<div id="top"></div>', '<div id="top"></div><p id="top"></p>'))
        probs = "\n".join(self.problems("index.html", "about.html"))
        self.assertIn("duplicate id", probs)
        self.assertIn("h1", probs)

    def test_detects_invalid_jsonld_and_forbidden_strings(self):
        self.write("index.html", GOOD.replace('{"@type": "Thing"}', "{bad").replace("<h1>x</h1>", "<h1>gcee layout concept</h1>"))
        probs = "\n".join(self.problems("index.html", "about.html"))
        self.assertIn("JSON-LD", probs)
        self.assertIn("gcee", probs)
        self.assertIn("layout concept", probs)


if __name__ == "__main__":
    unittest.main()
