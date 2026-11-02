import re
import unittest

from build.components import Page, document, faq, footer, head, header, icon, illustration, photo


def page(**kw):
    base = dict(path="index.html", title="Title", description="Desc")
    base.update(kw)
    return Page(**base)


class Head(unittest.TestCase):
    def test_head_has_canonical_og_ga(self):
        h = head(page(path="about.html", title="About", description="D", active="About"))
        self.assertIn('rel="canonical" href="https://www.alainapproval.com/about.html"', h)
        self.assertIn('property="og:image" content="https://www.alainapproval.com/images/og/al-ain-architecture.jpg"', h)
        self.assertIn("G-RE90M6GF4S", h)
        self.assertIn("Newsreader", h)
        self.assertIn("Manrope", h)
        self.assertIn("<title>About</title>", h)
        self.assertIn('name="description" content="D"', h)
        self.assertIn('href="css/style.css"', h)
        self.assertIn('href="images/favicon/favicon-32.png"', h)
        self.assertNotIn("hreflang", h)

    def test_head_roots_and_noindex(self):
        h = head(page(path="blog/x.html", root="../", noindex=True))
        self.assertIn('href="../css/style.css"', h)
        self.assertIn('rel="canonical" href="https://www.alainapproval.com/blog/x.html"', h)
        self.assertIn('name="robots" content="noindex,nofollow"', h)


class HeaderFooter(unittest.TestCase):
    def test_header_marks_active_and_roots(self):
        h = header(page(path="blog/x.html", active="Insights", root="../"))
        self.assertIn('href="../blog.html"', h)
        self.assertRegex(h, r'<a[^>]*href="\.\./blog\.html"[^>]*aria-current="page"')
        self.assertIn('src="../images/brand/mark.png"', h)
        self.assertIn("عربي", h)
        self.assertIn("Get a Consultation", h)
        self.assertIn('aria-controls="primary-nav"', h)
        self.assertIn("Authority approval consultancy - Al Ain &amp; Abu Dhabi", h)

    def test_footer_facts(self):
        f = footer(page())
        for city in ("Abu Dhabi", "Dubai", "Sharjah"):
            self.assertIn(city, f)
        self.assertIn("Powered by", f)
        self.assertIn("© 2026", f)
        self.assertIn('href="sitemap.html"', f)
        self.assertNotIn('admin/index.html', f)  # no public link to the demo-auth admin login (review finding)
        self.assertNotIn("Admin Login", f)
        self.assertIn("+971 2 546 4741", f)
        self.assertIn("info@alainapproval.com", f)
        self.assertIn("https://www.dasandpartnersengineering.com", f)
        self.assertIn("linkedin.com/company/al-ain-approval", f)


class Blocks(unittest.TestCase):
    def test_faq_aria(self):
        out = faq(page(), [("Q1", "A1"), ("Q2", "A2")], "<h2>FAQ</h2>")
        self.assertEqual(out.count('aria-expanded="false"'), 2)
        controls = re.findall(r'aria-controls="([^"]+)"', out)
        self.assertEqual(len(controls), 2)
        for cid in controls:
            self.assertIn(f'id="{cid}"', out)
        self.assertNotIn("is-open", out)
        self.assertIn("<h2>FAQ</h2>", out)

    def test_photo_srcset(self):
        s = photo(page(), "villa-design", "Villa")
        self.assertIn("images/photos/villa-design-800.webp 800w", s)
        self.assertIn("images/photos/villa-design-1600.webp 1600w", s)
        self.assertIn('width="1600"', s)
        self.assertIn('height="900"', s)
        self.assertIn('loading="lazy"', s)
        self.assertIn('alt="Villa"', s)
        e = photo(page(), "villa-design", "Villa", eager=True)
        self.assertNotIn("loading=", e)
        self.assertIn('fetchpriority="high"', e)

    def test_icon_and_illustration_roots(self):
        i = icon(page(root="../"), "phone")
        self.assertIn('href="../images/icons/sprite.svg#phone"', i)
        self.assertIn('aria-hidden="true"', i)
        il = illustration(page(), "villa")
        self.assertIn('src="images/illustrations/villa.svg"', il)
        self.assertIn('width="320"', il)
        self.assertIn('height="160"', il)

    def test_document_structure(self):
        d = document(page(), "<h1>Hi</h1>")
        self.assertTrue(d.lower().startswith("<!doctype html>"))
        self.assertIn('lang="en"', d)
        self.assertIn('href="#main"', d)
        self.assertIn('<main id="main"', d)
        self.assertEqual(d.count("<header"), 1)
        self.assertEqual(d.count("<footer"), 1)
        self.assertIn("<h1>Hi</h1>", d)
        self.assertIn('src="js/main.js"', d)
        self.assertIn("wa.me/971503512542", d)


if __name__ == "__main__":
    unittest.main()
