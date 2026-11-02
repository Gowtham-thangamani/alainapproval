import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSS = ROOT / "css" / "style.css"
JS = ROOT / "js" / "main.js"

TOKENS = {
    "--red": "#B51E29", "--red-deep": "#971320", "--gold": "#AD7E2D", "--charcoal": "#202124",
    "--ivory": "#F8F5EF", "--white": "#FFFFFF", "--ink": "#1f1f1f", "--ink-2": "#4a4a4a",
    "--ink-3": "#6a6a6a",  # darkened from the spec's #777777 for WCAG AA (ruling)
    "--line": "#e8e2d8", "--blush": "#faf0f0",
}


class Stylesheet(unittest.TestCase):
    def setUp(self):
        self.css = CSS.read_text(encoding="utf-8")

    def test_css_tokens_present(self):
        for name, value in TOKENS.items():
            self.assertRegex(self.css, rf"{re.escape(name)}\s*:\s*{re.escape(value)}\s*;", name)

    def test_css_braces_balanced(self):
        body = re.sub(r"/\*.*?\*/", "", self.css, flags=re.S)
        self.assertEqual(body.count("{"), body.count("}"))

    def test_css_accessibility_fixes(self):
        self.assertIn("--gold-text", self.css)
        self.assertIn(".search-box:focus-within", self.css)
        self.assertRegex(self.css, r"\.primary-nav \{[^}]*visibility: hidden")
        self.assertNotIn(".site-header.is-stuck ~ * .primary-nav", self.css)

    def test_css_fonts_and_contract_classes(self):
        for needle in ("Newsreader", "Manrope", ".site-header", ".hero", ".cta-band", ".faq-item", ".steps-row",
                       ".card-illustrated", ".whatsapp-float", ".skip-link", "prefers-reduced-motion", "@media (max-width: 1023px)"):
            self.assertIn(needle, self.css, needle)
        self.assertNotIn("font-awesome", self.css.lower())


class Script(unittest.TestCase):
    def setUp(self):
        self.js = JS.read_text(encoding="utf-8")

    def test_js_parses(self):
        res = subprocess.run(["node", "--check", str(JS)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_js_has_no_legacy_widgets(self):
        for bad in ("chatbot", "handleLogin", "Admin@123", "Available 24/7", "translations", "contactMessages"):
            self.assertNotIn(bad, self.js, bad)

    def test_js_drawer_is_inert_when_closed(self):
        self.assertIn("inert", self.js)
        self.assertIn("getBoundingClientRect().bottom", self.js)

    def test_js_binds_contract_hooks(self):
        for hook in ("data-nav-toggle", "data-lead-form", "data-accordion", "data-tabs", "data-filter", "data-search",
                     "data-reveal", "data-toc", "aria-expanded", "contact-handler.php", "+971 2 546 4741", "WhatsApp",
                     "name=\"website\"", "project_type"):
            self.assertIn(hook, self.js, hook)


if __name__ == "__main__":
    unittest.main()
