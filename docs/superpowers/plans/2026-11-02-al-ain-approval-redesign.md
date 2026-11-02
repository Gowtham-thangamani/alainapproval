# Al Ain Approval Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild all public pages of alainapproval.com (plus the admin login screen) to match the 22 supplied page-design references, preserving URLs, SEO and the lead pipeline.

**Architecture:** A stdlib-only Python generator under `build/` renders every page from shared components (`components.py`) and per-page content modules (`build/content/**`) into committed static HTML at the repo root; one hand-written `css/style.css` and one `js/main.js` carry the design system and behaviour; `contact-handler.php` is untouched. A one-off Pillow script converts the reference pack's assets into `images/`. A build-time checker fails the build on broken links, missing anchors, bad images or invalid JSON-LD.

**Tech Stack:** Python 3.14 (stdlib; Pillow only for the asset pipeline, in a scratchpad venv), HTML5/CSS3 (custom properties, grid), vanilla ES2020 JS, Google Fonts (Newsreader, Manrope), SVG sprite; Playwright (Node 24, `channel: "chrome"`, installed in the scratchpad, not the repo) for screenshots and interaction checks.

**Spec:** `docs/superpowers/specs/2026-11-02-al-ain-approval-redesign-design.md`

Reference pack root (read-only): `C:\Users\gowth\Documents\Codex\2026-10-31\nee\outputs\al-ain-pagewise-assets` — referred to below as `$REF`.
Legacy text extracts of the current pages (visible copy, one file per page): `C:\Users\gowth\AppData\Local\Temp\claude\c--Users-gowth-OneDrive-Desktop-DAS-Projects-9-Domains-Websites-EnergyTalks\0920e0b4-1d02-4c3a-b05a-736d9b1c2acb\scratchpad\content\*.txt` — referred to as `$LEGACY`. If missing, regenerate from `git show main:<page>.html`.
Scratchpad venv with Pillow: `...\scratchpad\venv\Scripts\python.exe` — referred to as `$PY_PIL`.

## Global Constraints

- Public URLs unchanged: `/`, `about.html`, `services.html` (+ anchors `#municipality #civil-defense #environmental #traffic #utilities #noc`), `blog.html`, `contact.html`, `privacy.html`, `terms.html`, the ten engineering pages, `blog/trade-license-renewal-guide-2026.html`. New: `sitemap.html`, `blog/complete-guide-municipality-approvals.html`, `blog/civil-defense-fire-safety-requirements.html`, `blog/environmental-impact-assessment-guide.html`.
- Every lead form posts `multipart/form-data` to `contact-handler.php` with fields `name, email, phone, company, service, subject, message, attachment[]`; the JSON response `{success, message}` is shown inline. Never change `contact-handler.php` / `email-config.php`.
- GA4 snippet for `G-RE90M6GF4S` in every `<head>` (copy from current `index.html`).
- Palette tokens exactly: `--red #B51E29; --red-deep #971320; --gold #AD7E2D; --charcoal #202124; --ivory #F8F5EF; --white #FFFFFF; --ink #1f1f1f; --ink-2 #4a4a4a; --ink-3 #777777; --line #e8e2d8; --blush #faf0f0`.
- Fonts: `"Newsreader", Georgia, serif` for headings; `"Manrope", Arial, sans-serif` for body.
- Business facts, hours, offices, socials, network list: copy verbatim from spec §3. Copyright year 2026. Never mention `gcee`.
- Omit: numeric stats, success/guarantee/speed claims, testimonials, chatbot, client-login modal, `aggregateRating`, fake blog metadata, S3-hosted images.
- Every `<img>` has `alt`, `width`, `height`; below-the-fold images `loading="lazy"`; hero image `fetchpriority="high"`.
- One `<h1>` per page; landmarks `<header> <main> <footer>`; skip link; visible focus styles; accordion/tabs operable by keyboard with ARIA.
- British spelling in new copy; headlines end with a full stop; the red accent is the second line of a headline (`<span class="accent">`).

## Review Focus

1. **390px phone viewport** — hero image stacks under text with no horizontal scroll; nav collapses to a drawer; service filter tabs wrap; contact form fields stack. Pinned by Task 4 step 7 and Task 13 step 2 (390px screenshots of every page, `document.documentElement.scrollWidth <= 390`).
2. **Lead form when the server fails** (network error, HTML/500 response, non-JSON) — inline error, submit button re-enabled, phone + WhatsApp fallback shown, no silent loss. Pinned by Task 7 steps 6–8 (Playwright route mocks).
3. **Deep links to services anchors** (`services.html#civil-defense` from other DAS sites and search) — the matching card is expanded and scrolled into view. Pinned by Task 6 step 6.
4. **Keyboard-only use** — skip link, tabs/accordion reachable and operable with Enter/Space, focus ring visible on red buttons. Pinned by Task 6 step 7 and Task 13 step 3.
5. **Slow or blocked image loading** — no layout shift (explicit dimensions), WebP only where supported is fine (all evergreen browsers), illustrations are SVG. Pinned by `check.py` image rule (Task 2 step 5) and Lighthouse CLS in Task 13 step 4.

---

### Task 1: Branch and asset pipeline

**Files:**
- Create: `build/assets.py`, `build/tests/test_assets.py`, `images/brand/`, `images/photos/`, `images/illustrations/`, `images/icons/sprite.svg`, `images/backgrounds/`, `images/og/`, `images/favicon/`
- Delete: `images/favicon.svg`, `assets/` (empty legacy dir)

**Interfaces:**
- Produces: `images/photos/<name>-1600.webp` and `<name>-800.webp` (16:9, from the 19 photos in `$REF/shared/images`), `images/og/<name>.jpg` (1200×630 centre crop, q85), `images/brand/logo.png` (trimmed to artwork + 2% padding, 600px wide), `images/brand/logo-light.png` (same, near-black pixels → white), `images/brand/mark.png` (house mark only, square, 512), `images/favicon/favicon-32.png`, `favicon-16.png`, `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png`, `favicon.ico`, `images/illustrations/*.svg` (21), `images/icons/sprite.svg` + `images/icons/*.svg`, `images/backgrounds/footer-background.webp` (2172→1600w, q80), `footer-background.png` (kept for CSS fallback), `gold-arcs.svg`, `hero-crimson-overlay.svg`.

- [ ] **Step 1: Create the branch**

```bash
git checkout -b redesign/2026-reference
```

- [ ] **Step 2: Write the failing test** `build/tests/test_assets.py` (stdlib `unittest`, opens files with `struct` to read PNG/WebP headers or Pillow if importable):

```python
class AssetsExist(unittest.TestCase):
    PHOTOS = ["al-ain-architecture","consultancy-team","planning-documents","municipal-architecture","abu-dhabi-skyline","infrastructure-road","storm-water-drainage","road-and-traffic","district-cooling-development","district-cooling-plant","pipeline-infrastructure","parking-design","building-entrance","villa-design","building-design","structural-inspection","fire-safety-system","construction-site","courtyard-architecture"]
    def test_photos_two_sizes(self): # every name has -1600.webp and -800.webp
    def test_og_crops(self):         # every name has images/og/<name>.jpg of 1200x630
    def test_brand(self):            # logo.png, logo-light.png, mark.png (square), favicon set, favicon.ico
    def test_vectors(self):          # 21 illustrations, sprite.svg contains 'id="municipality"', 3 backgrounds
```

- [ ] **Step 3: Run it to see it fail**: `python -m unittest build.tests.test_assets -v` → FAIL (files missing).

- [ ] **Step 4: Implement `build/assets.py`** with `main(ref_root: Path, out_root: Path) -> None` and helpers `convert_photo(src, name)`, `og_crop(src, name)`, `trim_logo(src) -> Image`, `make_light_variant(img) -> Image` (pixels with max(r,g,b) < 70 and alpha > 0 → white), `crop_mark(img) -> Image` (top 62% of trimmed logo, squared on transparent canvas), `favicons(mark)`, `copy_vectors()`. Use `Image.LANCZOS`, WebP `quality=82, method=6`. CLI: `$PY_PIL build/assets.py "$REF" .`

- [ ] **Step 5: Run the pipeline and the test**: `$PY_PIL build/assets.py "$REF" .` then `python -m unittest build.tests.test_assets -v` → PASS. Check total `images/` size < 12 MB (`du -sh images`).

- [ ] **Step 6: View `images/brand/logo-light.png` and `mark.png`** with the Read tool; confirm white "AL AIN" text and intact red/green/gold, mark cropped cleanly. Adjust thresholds if not.

- [ ] **Step 7: Commit**

```bash
git rm -q images/favicon.svg && rmdir assets 2>/dev/null; git add build images && git commit -m "Add asset pipeline and optimised brand/photo/vector assets from reference pack"
```

### Task 2: Build framework — site registry, components, schema, checker

**Files:**
- Create: `build/__init__.py`, `build/site.py`, `build/components.py`, `build/schema.py`, `build/check.py`, `build/build.py`, `build/content/__init__.py`, `build/tests/__init__.py`, `build/tests/test_components.py`, `build/tests/test_check.py`, `build/tests/test_site.py`

**Interfaces:**
- Produces (used by every later task):
  - `site.py`: constants `SITE_URL, BRAND, GA_ID, CONTACT (dict: phone, phone_tel, mobile, mobile_tel, whatsapp_digits, email, hours)`, `OFFICES (list[dict: city, lines, phone, tel, illustration])`, `SOCIALS (list[dict: name, url, icon])`, `NETWORK (list[tuple[name,url]])`, `NAV (list[tuple[label, href]])`, `AUTHORITY_SERVICES (11 × dict: slug, title, blurb, illustration, icon)`, `ENGINEERING_SERVICES (10 × dict: slug, title, blurb, href, illustration, icon)`, `service(slug) -> dict`, `ALL_SERVICES`.
  - `components.py`: `@dataclass Page(path: str, title: str, description: str, active: str = "", root: str = "", canonical: str | None = None, og_image: str = "al-ain-architecture", schema: list[dict] = field(default_factory=list), body_class: str = "", noindex: bool = False)` (root is `""` for root pages, `"../"` for `blog/` and `admin/`); `esc(s)`, `icon(p, name, size=24, cls="")`, `illustration(p, name, alt="")`, `photo(p, name, alt, sizes="(min-width:1024px) 55vw, 100vw", eager=False, cls="", w=1600, h=900)`, `eyebrow(text)`, `headline(line1, line2=None, tag="h2", cls="")`, `button(label, href, style="primary", arrow=True, attrs="")` (styles: `primary | outline | white | link`), `section(inner, tone="ivory", cls="", id=None)` (tones `ivory | white | blush | charcoal`), `section_intro(eyebrow_text, headline_html, text=None, link=None)`, `hero(p, eyebrow_text, headline_html, lead, buttons, photo_name, photo_alt, fact_card=None, breadcrumb=None, meta=None)`, `trust_strip(p)`, `service_cards(p, items, cols=3, variant="illustrated")` (variants `illustrated | compact | icon`), `process_steps(p, headline_html, steps, variant="row", eyebrow_text="Our process", intro=None)` (`steps: list[dict(icon, title, text)]`; variants `row | band | timeline | split`), `faq(p, items, headline_html, eyebrow_text="Frequently asked questions", layout="split", link=None, icon_style="plus")` (`items: list[tuple[q, a]]`; layouts `split | stack | two-col`), `related_services(p, slugs, headline_html="Related services.", eyebrow_text="Related services", variant="illustrated", link=True)`, `cta_band(p, eyebrow_text, headline, text, label, href, layout="stack")`, `consult_form(p, headline_html, intro, service, variant="card", fields=("name","company","email","phone","message"), button="Send Request")` (variants `card | red | blush | photo`), `header(p)`, `footer(p)`, `head(p)`, `document(p, body_html) -> str`, `whatsapp_float(p)`.
  - `schema.py`: `organization()`, `professional_service()`, `website()`, `breadcrumbs(items: list[tuple[name, url]])`, `faq_schema(items)`, `service_schema(name, description, url)`, `article_schema(headline, description, url, image, date_published, date_modified, section)`, `collection_page(name, url)`.
  - `check.py`: `check_site(out_root: Path, public_paths: list[str]) -> list[str]` (problems: unresolved internal href/src, missing `#anchor` target within the same page, `<img>` without alt/width/height, duplicate `id`, `h1` count ≠ 1, JSON-LD that fails `json.loads`, literal strings `gcee`, `lorem`, `concept`, `to be supplied`, `pending review`).
  - `build.py`: `render_all(out_root: Path) -> list[Page]` iterating `PAGE_MODULES` (each module exposes `build() -> list[tuple[Page, str]]`), writes files, writes `sitemap.xml` (public, non-noindex pages, `lastmod` = today), runs `check_site`, exits 1 on problems. CLI `python build/build.py [--out DIR]`.

- [ ] **Step 1: Write failing tests**

`build/tests/test_site.py`:
```python
def test_twenty_one_services_unique_slugs(self)      # 11 + 10, slugs unique, every engineering href endswith ".html"
def test_authority_anchor_slugs_preserved(self)      # {"municipality","civil-defense","environmental","traffic","utilities","noc"} ⊂ slugs
def test_contact_facts(self)                          # CONTACT["phone"] == "+971 2 546 4741", mobile == "+971 50 351 2542", email == "info@alainapproval.com"
```
`build/tests/test_components.py`:
```python
def test_head_has_canonical_og_ga(self)   # head(Page("about.html", ...)) contains 'rel="canonical" href="https://www.alainapproval.com/about.html"', 'og:image" content="https://www.alainapproval.com/images/og/al-ain-architecture.jpg"', "G-RE90M6GF4S", "Newsreader", "Manrope"
def test_header_marks_active_and_roots(self)  # header(Page("blog/x.html", active="Insights", root="../")) has 'href="../blog.html"' with 'aria-current="page"' and logo src "../images/brand/logo.png"
def test_footer_facts(self)      # footer contains all three office cities, "Powered by", "© 2026", "sitemap.html", no "Admin Login" text in the columns but 'admin/index.html' in the bottom bar
def test_faq_aria(self)          # faq() output has role-less buttons with aria-expanded="false" and aria-controls matching region ids; first item not open
def test_photo_srcset(self)      # photo(p,"villa-design","Villa") has -800.webp 800w, -1600.webp 1600w, width="1600" height="900", loading="lazy"; eager=True → no loading attr, fetchpriority="high"
def test_document_structure(self) # document() has <!doctype html>, lang="en", skip link to #main, <main id="main">, one header/footer
```
`build/tests/test_check.py` (writes a temp dir with two tiny HTML files):
```python
def test_detects_broken_link_and_anchor(self)
def test_detects_img_without_dimensions(self)
def test_detects_duplicate_id_and_h1_count(self)
def test_detects_invalid_jsonld_and_forbidden_strings(self)
def test_clean_site_passes(self)
```

- [ ] **Step 2: Run**: `python -m unittest discover -s build/tests -v` → FAIL (imports).

- [ ] **Step 3: Implement `site.py`** from spec §3 and §5. Authority services (slug / title / illustration / icon): municipality / Municipality Approvals / municipality / municipality; civil-defense / Civil Defense Approvals / civil-defense / fire; environmental / Environmental Approvals / environmental / leaf; traffic / Traffic & Transport Approvals / traffic-transport / road; electricity-water / Electricity & Water Approvals / electricity-water / electricity; sewerage / Sewerage Approvals / sewerage / water; urban-planning / Urban Planning Approvals / urban-planning / planning; utilities / Utilities & Connections / utilities / pipe; telecom / Telecom Approvals / telecom / telecom; construction / Construction & Demolition Permits / construction-demolition / crane; noc / NOC Services / noc / documents. Engineering: idas-approval / IDAS Approval / idas / layers; storm-water-network-design / Storm Water Network Design / storm-water / water; road-design-and-traffic-diversions / Road Design & Traffic Diversions / road-design / road; district-cooling-design / District Cooling Design / district-cooling / cooling; pipeline-design / Pipeline Design / pipeline / pipe; parking-design / Parking Design / parking / parking; building-entrance-approval / Building Entrance Approval / building-entrance / entrance; villa-design / Villa Design / villa / villa; building-design / Building Design / building / building; buildings-structural-evaluation / Buildings Structural Evaluation / structural-evaluation / structure. Blurbs: one line each, from the reference services page (e.g. "Building, land and development-related approvals.").

- [ ] **Step 4: Implement `components.py` and `schema.py`** per the Interfaces block. Header markup: `.topbar` → `<header class="site-header">` with `.brand` (logo `<img>` 180×60 box), `<nav aria-label="Primary">`, `.lang-switch` (`<span class="is-active">EN</span><span class="sep">/</span><span lang="ar" aria-disabled="true" title="Arabic version coming soon">عربي</span>`), `.btn.btn-primary` "Get a Consultation", `.nav-toggle` button (`aria-expanded`, `aria-controls="primary-nav"`). Footer: 5 columns (brand+tagline+socials / Quick links / Our services (6) / Our offices (3 + USA) / Contact) then `.footer-network` line (10 network links) and `.footer-bottom` (© 2026 Al Ain Approval. All rights reserved. · Powered by DAS and Partners Engineering Consultancy · Privacy Policy · Terms of Service · Sitemap · Admin). CTA band background: `background: linear-gradient(90deg,#971320 0%,#B51E29 45%, rgba(181,30,41,.0) 100%), url(images/backgrounds/footer-background.webp) right center / cover`.

- [ ] **Step 5: Implement `check.py` and `build.py`** per Interfaces (`build.py` starts with an empty `PAGE_MODULES` list plus a `--out` option).

- [ ] **Step 6: Run tests**: `python -m unittest discover -s build/tests -v` → all PASS.

- [ ] **Step 7: Commit**: `git add build && git commit -m "Add static-site build framework: registry, components, schema, checker"`

### Task 3: Design system CSS and behaviour JS

**Files:**
- Create: `css/style.css` (overwrite legacy), `js/main.js` (overwrite legacy), `build/tests/test_static.py`
- Create (scratchpad, outside repo): `...\scratchpad\verify\package.json`, `shots.mjs`, `interact.mjs`

**Interfaces:**
- Produces CSS class contract used by components (Task 2) and content tasks: `.topbar .site-header .brand .nav-toggle .lang-switch .btn .btn-primary .btn-outline .btn-white .btn-link .eyebrow .headline .accent .section .tone-ivory .tone-white .tone-blush .tone-charcoal .container .hero .hero-media .fact-card .trust-strip .cards .card .card-illustrated .card-compact .card-icon .steps .steps-row .steps-band .steps-timeline .steps-split .step-num .faq .faq-item .faq-q .faq-a .cta-band .related .form .field .field-file .consent .alert .alert-success .alert-error .site-footer .footer-network .footer-bottom .whatsapp-float .reveal .tabs .tab .is-active .is-open .sticky-nav .article .toc`.
- Produces JS behaviours bound by data attributes: `[data-nav-toggle]`, `.faq-item > .faq-q` (accordion; one open per `.faq`), `[data-tabs]` + `[data-filter]` (show/hide `[data-category]` cards), `[data-search]` (filters `[data-searchable]`), `form[data-lead-form]` (fetch to `contact-handler.php`, shows `.alert`), `[data-reveal]`, `[data-toc]` (IntersectionObserver active section), `[data-expand-target]` (expand card from URL hash on load).

- [ ] **Step 1: Write the failing test** `build/tests/test_static.py`:
```python
def test_css_tokens_present(self)   # all 11 token names from Global Constraints appear in css/style.css with their exact hex values
def test_css_braces_balanced(self)
def test_js_parses(self)            # subprocess node --check js/main.js returns 0
def test_js_has_no_legacy_widgets(self)  # none of: "chatbot", "handleLogin", "Admin@123", "Available 24/7" in js/main.js
```
Run → FAIL.

- [ ] **Step 2: Write `css/style.css`** in this order: tokens; reset; base type (fluid: `h1 clamp(2.4rem, 1.5rem + 3vw, 4rem)`, `h2 clamp(1.9rem, 1.3rem + 2vw, 2.75rem)`); utilities; topbar/header (sticky, `.is-stuck` shadow; drawer under 1024px); buttons; eyebrow/headline; sections; hero (grid `minmax(0,.9fr) minmax(0,1.1fr)`, media `border-radius: 0 0 0 28px` with `28px` top-left, `margin-right: calc(50% - 50vw)` bleed on ≥1024px); trust strip; cards (3 variants); steps (4 variants); faq; cta band; related; forms; footer; whatsapp float; insights/article/legal/sitemap/admin layouts; `.reveal` motion with `prefers-reduced-motion` guard; breakpoints 1024 / 768 / 480.

- [ ] **Step 3: Write `js/main.js`** as one IIFE with the behaviours in Interfaces. Lead form handler: builds `FormData` from the form, appends `subject` = form's `data-subject` (page title) when no subject field exists, validates required + email regex + consent checkbox, disables button with "Sending…", `fetch(form.action, {method:"POST", body})`, parses JSON in try/catch, shows `.alert-success` + `form.reset()` or `.alert-error` with text "We could not send your enquiry. Please call +971 2 546 4741 or WhatsApp +971 50 351 2542." and re-enables the button. Honeypot: hidden `input[name="website"]` → abort silently if filled. Time-trap: reject submit < 2s after load.

- [ ] **Step 4: Run tests**: `python -m unittest build.tests.test_static -v` → PASS.

- [ ] **Step 5: Set up Playwright in the scratchpad** (not the repo): `cd ...\scratchpad\verify && npm init -y && npm i playwright@1.49.1`. Write `shots.mjs` — `node shots.mjs <siteRoot> <out> [page...]`: starts `python -m http.server 8787` in `siteRoot`, launches `chromium.launch({channel:"chrome", headless:true})`, for each page shoots `fullPage` at 1440×900 and 390×844 (`deviceScaleFactor 1`), records console errors and `scrollWidth`, exits non-zero on console errors or `scrollWidth > viewport`. Write `interact.mjs` with named scenarios (`nav-drawer`, `faq`, `tabs`, `hash-expand`, `form-error`, `form-success`, `keyboard`) used by Tasks 6, 7, 13.

- [ ] **Step 6: Commit**: `git add css js build/tests/test_static.py && git commit -m "Add design-system stylesheet and behaviour script"`

### Task 4: Home page

**Files:**
- Create: `build/content/home.py`; Modify: `build/build.py` (register module)

**Interfaces:**
- Consumes: Task 2 components; `site.AUTHORITY_SERVICES` for the six expertise cards (`municipality, civil-defense, noc, utilities, engineering-design*, environmental` — `*engineering-design` is a card linking to `services.html#engineering` with illustration `building`).
- Produces: `index.html`; `Page(path="index.html", active="Home", og_image="al-ain-architecture")`, schema `[organization(), professional_service(), website(), faq_schema(HOME_FAQ)]`.

- [ ] **Step 1: Add the build registration test** to `build/tests/test_build.py`: `test_home_renders_sections` builds to a temp dir and asserts `index.html` contains ids `hero, trust, expertise, process, clients, cta` and the fact-card text "From application to approval", and `check_site` returns `[]`. Run → FAIL.

- [ ] **Step 2: Write `build/content/home.py`** following `$REF/pages/01-home/page-design-reference.png`: hero eyebrow "Authority approval specialists", headline `Your project.<br>Our expertise.` + accent `Approvals simplified.`, lead "Expert guidance for permits, NOCs and engineering approvals in Al Ain and Abu Dhabi.", buttons "Discuss Your Project" → `contact.html` (primary) and "Explore Services" → `services.html` (outline), photo `al-ain-architecture`, fact card (icon `document`, "From application to approval", "Clarity at every step"); `trust_strip`; expertise section (eyebrow "Our expertise", headline "The right approvals." / accent "A smoother way forward.", link "View all services" → services.html, six illustrated cards); `process_steps` (chat / document / send / check-circle: Consultation, Document preparation, Authority submission, Approval coordination — texts from the reference); clients strip (eyebrow "Our client base", one line: Emaar · Damac · Danube Group · Omniyat · Hilton · SRTA · SRTPI, `id="clients"`); `cta_band("Ready to get started?", "Let’s move your project forward.", "Get expert guidance for your authority approvals in Al Ain and Abu Dhabi.", "Book a Consultation", "contact.html")`. Title/description: keep current `<title>` and meta description from `$LEGACY/index.html.head.txt` but remove "Fast NOC and permit processing." claims wording → "Expert NOC and permit support.". Home FAQ schema uses the 5 current home FAQs (text from `$LEGACY/index.html.txt`) even though the FAQ block is not rendered on Home (it is rendered on Services).

- [ ] **Step 3: Register in `build.py`**, run `python build/build.py` → "0 problems", `index.html` written.

- [ ] **Step 4: Run tests**: `python -m unittest discover -s build/tests -v` → PASS.

- [ ] **Step 5: Screenshots**: `node ...\verify\shots.mjs . ...\scratchpad\shots index.html` → view `index-1440.png` and `index-390.png` with the Read tool next to `$REF/pages/01-home/page-design-reference.png`. Fix spacing/type until section-by-section parity.

- [ ] **Step 6: Commit**: `git add build index.html && git commit -m "Rebuild home page to reference design"`

### Task 5: About page

**Files:**
- Create: `build/content/about.py`; Modify: `build/build.py`

**Interfaces:** Consumes Task 2; produces `about.html` (`active="About"`, og `consultancy-team`, schema `[breadcrumbs, organization]`).

- [ ] **Step 1: Test** in `test_build.py`: `test_about_sections` → ids `hero, story, values, disciplines, approach, cta`; "Our mission" and "Our vision" present; none of `"95%", "500+", "10K", "150+"` present. FAIL.
- [ ] **Step 2: Write `about.py`** per `$REF/pages/02-about`: hero (eyebrow "About us", "Local knowledge." / accent "Clear direction.", lead rewritten from "Who We Are" without figures, button "Get a Consultation", photo `consultancy-team`); story section (two-column: eyebrow "Our story", "Built on local insight" / accent "and practical experience.", two paragraphs condensed from "Our Journey" without numbers; right: Mission + Vision cards with illustrations `municipality` and `building`, texts condensed from current Mission/Vision); values 4-up (shield Integrity, layers Expertise, document-check Transparency, team Client focus); disciplines (photo `planning-documents` left, eyebrow "Our disciplines", "A collaborative approach across all disciplines.", paragraph, button "Our Services" outline); `process_steps` variant row with step titles Initial consultation / Documentation support / Authority coordination / Ongoing support; `cta_band("Ready to get started?", "Let’s discuss your project.", …, "Get a Consultation", "contact.html")`. Title: "About Al Ain Approval | Authority Approval Consultancy in Al Ain & Abu Dhabi"; description: rewrite of current without figures.
- [ ] **Step 3: Build + tests PASS; screenshots vs reference 02; fix.**
- [ ] **Step 4: Commit** `"Rebuild about page to reference design"`.

### Task 6: Services directory page

**Files:**
- Create: `build/content/services_page.py`, `build/content/authority_detail.py` (the 11 long descriptions + "services include" lists, verbatim from `$LEGACY/services.html.txt`); Modify: `build/build.py`

**Interfaces:**
- Produces `services.html` with: `#directory` tabs (`All services (21)`, `Authority approvals (11)`, `Engineering design & infrastructure (10)`); `#authority` grid of 11 `.card-compact` elements each `id="<slug>"` with `data-category="authority"` and a `button.card-toggle[aria-expanded]` revealing `.card-detail` (full text + list + "Apply now" → `contact.html?service=<slug>`); `#engineering` grid of 10 `.card-illustrated` linking to pages; process (4-up); FAQ (4 from reference wording answered with current FAQ text); CTA. Schema: `breadcrumbs`, `collection_page`, `faq_schema`, and an `ItemList` of the 21 services via `schema.item_list(items)` (add to `schema.py`).

- [ ] **Step 1: Tests**: `test_services_anchors_and_detail` → all 11 slugs exist as ids; `#civil-defense` card contains "Fire Safety Certificates"; 10 engineering hrefs present; `check_site == []`. FAIL.
- [ ] **Step 2: Write `authority_detail.py`** as `DETAIL = {slug: dict(intro_paragraphs: list[str], includes: list[str])}` copied from `$LEGACY/services.html.txt` (3 paragraphs + 8 bullets each; fix "Al Ain Sewerage Approvals" title to "Sewerage Approvals").
- [ ] **Step 3: Write `services_page.py`** per `$REF/pages/03-services`: hero ("Our services", "Every approval." / accent "One expert team.", lead, photo `municipal-architecture`), tabs, authority section (eyebrow "Authority approval services", "Government approvals made simpler.", sub "Expert support for all major authority approvals in Al Ain and Abu Dhabi."), engineering section (eyebrow "Engineering & infrastructure services", "From concept to approval."), process, FAQ (split layout, headline "Your questions, answered.", link "View all FAQs" → `contact.html#faq`), CTA. Title: keep current; description: remove "Fast processing guaranteed!" → "…permits in Al Ain and Abu Dhabi."
- [ ] **Step 4: Build + unit tests PASS.**
- [ ] **Step 5: Screenshots vs reference 03 at 1440/390; fix.**
- [ ] **Step 6: Interaction check** `node interact.mjs hash-expand http://localhost:8787/services.html#civil-defense` → asserts the card's `aria-expanded="true"` and it is within the viewport after load; `tabs` scenario → clicking "Authority approvals (11)" hides the 10 engineering cards. PASS.
- [ ] **Step 7: Keyboard check** `node interact.mjs keyboard services.html` → Tab reaches first tab, ArrowRight moves, Enter on a card toggle expands. PASS.
- [ ] **Step 8: Commit** `"Rebuild services directory with filter tabs and expandable authority detail"`.

### Task 7: Contact page and lead forms

**Files:**
- Create: `build/content/contact.py`; Modify: `build/build.py`, `js/main.js` (only if a scenario fails)

**Interfaces:** Produces `contact.html` (`active="Contact"`, og `abu-dhabi-skyline`, schema `[breadcrumbs, professional_service(), faq_schema(CONTACT_FAQ)]`). Form `id="contact-form" data-lead-form action="contact-handler.php" method="post" enctype="multipart/form-data"` with fields exactly `name, email, phone, company, service (select of the 21 services + "General consultation" + "Other"), subject (hidden, value "Website enquiry"), message, attachment[] (accept .pdf,.jpg,.jpeg,.png,.doc,.docx, multiple), consent (checkbox, required, not sent), website (honeypot)`. `?service=<slug>` in the URL preselects the service (JS).

- [ ] **Step 1: Tests**: `test_contact_form_contract` → the form has exactly those `name=` attributes and `enctype="multipart/form-data"`; three office cards; "Monday – Friday"; FAIL.
- [ ] **Step 2: Write `contact.py`** per `$REF/pages/05-contact`: hero with three contact tiles (phone / mobile+WhatsApp (`https://wa.me/971503512542`) / mail), section "Send us an inquiry" (form) + "Our offices" (three cards with `building` / `building` / `municipality` illustrations and the exact addresses) + "Office hours" blush card with `clock` icon; FAQ (6 current contact FAQs, two-col layout, headline "Common questions." / accent "Quick answers.", button "Contact Our Team"); CTA. Title current; description: remove "Free consultation available!".
- [ ] **Step 3: Build + tests PASS; screenshots vs reference 05.**
- [ ] **Step 4: Scenario `form-success`** (Playwright route `**/contact-handler.php` → `{"success":true,"message":"Thanks"}`): fills required fields, ticks consent, submits → `.alert-success` visible with "Thanks", fields cleared. PASS.
- [ ] **Step 5: Scenario `form-error`** (route → status 500 HTML): → `.alert-error` contains "+971 2 546 4741" and "WhatsApp", button enabled, field values preserved. PASS.
- [ ] **Step 6: Scenario `form-network`** (route → `route.abort()`): same expectations as step 5. PASS.
- [ ] **Step 7: Scenario `form-validation`**: submit empty → native `:invalid` blocks; consent unticked → inline message. PASS.
- [ ] **Step 8: Commit** `"Rebuild contact page; wire lead form to contact-handler.php with inline feedback"`.

### Task 8: Service-page toolkit and IDAS Approval

**Files:**
- Create: `build/content/services/__init__.py`, `build/content/services/common.py`, `build/content/services/idas.py`; Modify: `build/build.py`

**Interfaces:**
- `common.py` produces: `service_page(slug, *, title_lines: tuple[str, str|None], lead, hero_photo, hero_alt, buttons, sections: list[str], faq_items, og=None, title=None, description=None, fact_card=None) -> tuple[Page, str]` where `sections` is the ordered list of pre-rendered section HTML (so each page controls its order); helpers `overview(p, eyebrow, headline_html, text, aside_html=None, aside_illustration=None)`, `scope_grid(p, headline_html, items: list[dict(icon, title, text)], eyebrow="Scope of work", cols=6, cards=True, intro=None)`, `requirements(p, headline_html, items: list[dict(icon,title,text)], variant="icons|checklist|cards", eyebrow="Requirements", intro=None)`, `deliverables(p, headline_html, items, intro)`, `design_concept(p, eyebrow, headline_lines, text, illustration, callouts=None)`, `service_schema_for(slug, description)`. Breadcrumb schema Home → Services → page. Title/description default to the current page's values from `$LEGACY/<slug>.html.head.txt`.

- [ ] **Step 1: Tests** `test_service_pages.py::test_idas` → `idas-approval.html` has one h1 containing "IDAS Approval", ids `overview, scope, requirements, consult, process, faq, related, cta`, consultation form with `data-lead-form` and hidden `service` = "IDAS Approval"; `check_site == []`. FAIL.
- [ ] **Step 2: Write `common.py`** per Interfaces.
- [ ] **Step 3: Write `idas.py`** per `$REF/pages/06-idas-approval`: hero ("Our services", "IDAS Approval" / accent "Infrastructure design submissions, simplified.", lead from current overview, button "Request a Consultation" → `#consult`, photo `infrastructure-road`); `scope_grid` 6 cards (Design Submissions, Drawing Reviews, Authority Coordination, Comment Responses, Technical Reports, Follow-up & Coordination; icons document / search / building / chat / chart / team; texts from the current "services include" list); two-column: `requirements` variant cards (Design Layouts / Consultant Letter / Studies & Reports with icons layers / document / documents) + `consult_form` variant blush ("Get started", "Request a consultation.", service "IDAS Approval"); process 4-up (Consultation, Document preparation, Submission & coordination, Follow-up to approval); FAQ (3 current, stack layout, photo `infrastructure-road` at right); `related_services(["road-design-and-traffic-diversions","utilities","traffic"], variant="compact")`; `cta_band(…, layout="inline")`.
- [ ] **Step 4: Build + tests PASS; screenshots vs reference 06; fix.**
- [ ] **Step 5: Commit** `"Add service-page toolkit and rebuild IDAS Approval page"`.

### Task 9: Remaining nine engineering pages

**Files:**
- Create: `build/content/services/storm_water.py, road_design.py, district_cooling.py, pipeline.py, parking.py, building_entrance.py, villa.py, building.py, structural.py`; Modify: `build/build.py`

**Interfaces:** Consumes Task 8 toolkit. Each module `build()` returns `[(Page, html)]`. Section orders and variants follow each reference exactly:

| Page | Reference | Section order (after hero) |
|---|---|---|
| storm_water | 07 | overview (text + right paragraph) → scope_grid 5 (no cards: catchment analysis, hydraulic calculations, pipe sizing and design, route planning, drawings & authority coordination; icons survey / water / pipe / route / document) → requirements icons 4 (site survey & levels, catchment data, layout plans, authority requirements) → process variant `band` (Consultation, Analysis and design, Authority submission, Approval support) → faq stack 3 (numbered, chevron icons, link "Have more questions? Get in touch") → related illustrated 3 (utilities, engineering-design→`services.html#engineering`, environmental) → cta inline |
| road_design | 08 | overview with illustration `road-design` right ("Safe, efficient roads." / accent "Designed for what’s next.") → scope_grid 6 cards (Road Geometry, Junction Layouts, Traffic Studies, Temporary Diversions, Road Markings, Submission Drawings; icons route / target / chart / hardhat / road / document) → process variant `timeline` 5 steps (Site Survey, Development Plan, Traffic Information, Review Process, Submission) with right column photo `infrastructure-road` + "Let’s talk" panel (headline "Need support with a road design submission?", button "Book a Consultation") → two-col: faq 3 (chevron) + related compact 3 (municipality, utilities, engineering-design) → footer (no cta band) |
| district_cooling | 09 | hero with photo `district-cooling-development` → overview ("Efficient cooling" / accent "in connected communities.") with right column: design-concept card + `consult_form` variant red ("Get a Consultation", service "District Cooling Design", button "Send Request") → scope_grid 3 (Cooling load analysis, Chilled water networks, Plant interface coordination; icons cooling / pipe / layers) → requirements cards 2 (Project brief and layouts, Load data; icons document / chart) → process 4 (Information review, Analysis, Design development, Submission support; icons document / search / target / document) → two-col: photo `district-cooling-plant` + faq 5 (plus icons) → related illustrated 4 (municipality, civil-defense, utilities, environmental) → cta |
| pipeline | 10 | hero with two buttons → overview with illustration `pipeline` in a bordered panel captioned "Design concept" → scope_grid 5 cards (Network planning, Hydraulic analysis, Routing coordination, Engineering drawings, Authority submissions; icons route / chart / location / layers / documents) → requirements icons 3 (Survey and base data, Project scope, Additional information; icons survey / clipboard / document) → process 4 in a bordered row (Consultation, Design development, Authority submission, Follow up) → two-col: faq 4 + photo `pipeline-infrastructure` → red band "Related services" ("Need support with related approvals?", button "View All Services" white) → footer |
| parking | 11 | overview split: text left, 6 icon items right in a 3×2 grid (Demand Assessment, Surface Parking Layouts, Basement & Multi-storey, Ramp & Access Design, Accessibility Provisions, Authority Coordination; icons search / parking / building / route / accessibility / document-check) → deliverables 4 numbered cards (Site plan, Assignment letter, Parking calculations, Detailed drawings; icons planning / document / calculator / layers) → process 4 → two-col: faq 5 (plus) + related compact list 3 (municipality, engineering-design, environmental) → cta |
| building_entrance | 12 | hero two buttons → scope strip 6 (Access design, Pedestrian flow, Vehicle access, Accessibility, Drawing preparation, NOC coordination; icons entrance / user / parking / accessibility / planning / document) with right intro text → two-col: design-concept panel (illustration `building-entrance`, "Functional. Welcoming. Compliant.") + "Submission checklist" (Site plan, Entrance drawings, Project brief) → process 4 (Consultation, Design preparation, Authority submission, Approval coordination) → two-col: faq 6 + `consult_form` variant photo (`building-entrance`, "Get a consultation", fields name/email/phone/project type select/details, service "Building Entrance Approval") → related illustrated 4 (municipality, civil-defense, noc, utilities) → footer |
| villa | 13 | scope 6 illustrated cards with arrows (Architectural Concept `villa`, Structural Engineering `structural-evaluation`, MEP Design `building`, Landscape Coordination `environmental`, Permit Drawings `urban-planning`, Authority Follow-up `noc`) with intro text right → requirements icons 4 in a blush band (Plot / Site Plan, Title Deed, Client Brief, Consultant Letter) → process 4 → faq 3 in one row (chevron) with "View all FAQs" → related illustrated 3 (municipality, noc, engineering-design) → cta ("Ready to start your villa design?", "Let’s bring your vision to life.") |
| building | 14 | hero → `trust_strip` → overview with large illustration `building` right ("Design concept to" / "permit-ready drawings.") → scope_grid 4 illustrated-icon cards (Architectural Design, Structural Design, MEP Design, Permit Support; icons building / structure / cooling / document-check) → two-col: requirements list 3 (Site information, Development brief, Consultant letter; icons location / document / documents) + `consult_form` variant blush (service "Building Design") → process 4 (Design concept, Coordination, Documentation, Submission; icons lightbulb / layers / document / send) → faq 4 split → related compact 3 (municipality, noc, utilities) in a row with headline "Explore other services." → footer |
| structural | 15 | hero with fact card ("Safe structures. Smoother approvals.", "Technical evaluation with authority alignment.") and photo `structural-inspection` → overview with illustration `structural-evaluation` ("Expert structural evaluation" / accent "for compliance and peace of mind.") → scope_grid 6 cards (Condition Survey, Drawing Review, Structural Analysis, Load Assessment, Defect Identification, Evaluation Report; icons clipboard / planning / structure / search / layers / document) → two-col: requirements checklist 4 (check-circle gold) + process 4 compact (Inspect, Analyse, Report, Advise; icons hardhat / search / document / chat) → faq two-col 6 (plus red) with "View all FAQs" → related illustrated 3 (municipality, utilities, engineering-design) → cta ("Let’s discuss your structural evaluation.") |

Copy sources: each page's `$LEGACY/<slug>.html.txt` (overview paragraphs, "services include", requirements, 3 FAQs). Where the reference has more items than the legacy copy (extra FAQ rows), write short factual answers consistent with the legacy text; never add timelines or guarantees.

- [ ] **Step 1: Tests** `test_service_pages.py::test_all_ten` (parametrised loop): each of the 10 files exists, one h1 equals its title, has `id="faq"`, has ≥ 3 `.faq-item`, has a `Service` JSON-LD with matching `name`, `check_site == []`. FAIL for nine.
- [ ] **Step 2: Write storm_water.py, road_design.py, district_cooling.py**; build; screenshots vs refs 07–09; fix. **Commit** `"Rebuild storm water, road design and district cooling pages"`.
- [ ] **Step 3: Write pipeline.py, parking.py, building_entrance.py**; build; screenshots vs refs 10–12; fix. **Commit** `"Rebuild pipeline, parking and building entrance pages"`.
- [ ] **Step 4: Write villa.py, building.py, structural.py**; build; screenshots vs refs 13–15; fix. Tests PASS. **Commit** `"Rebuild villa, building design and structural evaluation pages"`.

### Task 10: Insights listing and four articles

**Files:**
- Create: `build/content/articles/__init__.py`, `base.py`, `municipality.py`, `civil_defense.py`, `environmental.py`, `trade_license.py`, `build/content/articles/trade-license-body.html`, `build/content/insights.py`, `build/extract_legacy.py`; Modify: `build/build.py`

**Interfaces:**
- `articles/base.py` produces: `ARTICLES: list[dict(slug, path, title, headline_lines, excerpt, category, date (ISO), read_minutes, hero_photo, card_photo)]` registry (populated by each article module via `register(meta)`), `article_layout_a(meta, sections: list[dict(num, eyebrow, headline, body_html, cards=None, illustration=None)], related: list[slug]) -> tuple[Page, str]` (reference 16: breadcrumb hero, sticky "On this page" + red consultation card), `article_layout_b(meta, toc, sections (each with `illustration`), checklist: list[str], related) -> tuple[Page, str]` (references 17–18). Both emit `article_schema(...)` + `breadcrumbs`.
- `insights.py` produces `blog.html`: hero (eyebrow "Blog & insights", "Insights that move" / accent "projects forward.", photo `municipal-architecture`), search box (`data-search`), category chips (`data-filter`: All, Municipality, Civil Defense, Environmental, Guides), featured article (newest), grid of the rest with `card_photo`, sidebar (Categories list, "Stay updated" subscribe form `data-lead-form` with only `email` + hidden `subject="Newsletter subscription"`, `name`="Newsletter", `message`="Subscribe"), CTA band variant inline. No pagination.
- `extract_legacy.py` produces: `python build/extract_legacy.py` writes `build/content/articles/trade-license-body.html` (inner HTML of `<article class="blog-main-content">` from `git show main:blog/trade-license-renewal-guide-2026.html`, with `.post-tags`, comments, author box and share blocks removed) and the two legal fragments for Task 11 (`build/content/legal/privacy.html`, `terms.html` = inner HTML of `.legal-main`, minus `<section class="agreement-notice">` which is kept separately as `terms-agreement.html`).

- [ ] **Step 1: Tests** `test_articles.py`: four article files exist; each has one h1, an `Article` JSON-LD with `datePublished`, `id="toc"`; `blog.html` lists 4 `.post-card`/featured with hrefs to all four; no "Comments", "Admin", "Read More" strings; `check_site == []`. FAIL.
- [ ] **Step 2: Write `extract_legacy.py`** and run it; confirm `trade-license-body.html` starts with `<h2>Why Trade License Renewal Matters</h2>` region content and has no `<h1>`; confirm legal fragments start with `<section id="introduction">` / `<section id="acceptance">`.
- [ ] **Step 3: Write `base.py` and `trade_license.py`** (layout A; sections derived by splitting the body at `<h2>`; headline "Complete guide to UAE" / accent "trade licence renewal in 2026."; date 2026-01-10; category Guides; hero `planning-documents`).
- [ ] **Step 4: Write the three new articles** (layout A for municipality, layout B for civil defence and environmental), 900–1200 words each, four numbered sections, factual and general (name the authorities: Al Ain City Municipality / Department of Municipalities and Transport, Abu Dhabi Civil Defence Authority and the UAE Fire and Life Safety Code of Practice, Environment Agency – Abu Dhabi; describe documents, sequence, coordination; no fees, no durations, no guarantees). Headlines from the references ("A practical guide to municipality approvals.", "Understanding civil defense fire safety requirements.", "Environmental impact assessment: planning your submission."). Dates 2026-10-20, 2026-10-13, 2026-10-06. Mark each module with a top comment `# DRAFT COPY — owner review required`.
- [ ] **Step 5: Write `insights.py`**; register all; build; tests PASS.
- [ ] **Step 6: Screenshots** `blog.html` vs ref 04, three articles vs refs 16–18, trade-licence article; `interact.mjs search` → typing "fire" leaves only the civil-defence card visible. PASS.
- [ ] **Step 7: Commit** `"Rebuild insights listing; add three articles and re-skin trade licence guide"`.

### Task 11: Legal pages, human sitemap, sitemap.xml, manifest, llms.txt

**Files:**
- Create: `build/content/legal.py`, `build/content/legal/privacy.html`, `terms.html`, `terms-agreement.html` (from Task 10 step 2), `build/content/sitemap_page.py`; Modify: `build/build.py`, `site.webmanifest`, `llms.txt`, `robots.txt` (add `Sitemap:` already present — no change unless missing)

**Interfaces:** `legal.py` produces `privacy.html` and `terms.html`: hero (eyebrow "Our policies", h1 "Privacy Policy" in red / "Terms of Service" in charcoal per references, lead, photo `al-ain-architecture`), two-column: sticky `.sticky-nav[data-toc]` listing each `<section id>` + main column rendering the fragment with a gold icon per section (map section ids → icons: introduction document, information-collected user, how-we-use target, information-sharing team, data-security lock, cookies info, your-rights check-circle, third-party external-link, children shield, changes calendar, contact mail; terms: acceptance document-check, services layers, client-obligations team, fees calculator, process route, timeline clock, confidentiality lock, liability shield, cancellation close, intellectual-property folder, disputes globe, termination minus, changes-terms calendar, contact-terms mail) and, on terms, the agreement notice card; CTA ("Have a question?", "We’re here to help." / "Get in touch with our team."). `sitemap_page.py` produces `sitemap.html` (`Page(active="")`, noindex=False): four link groups (Main pages 5; Authority approvals 11 → `services.html#<slug>`; Engineering & infrastructure 10; Resources: 4 articles, Privacy, Terms) + photo `courtyard-architecture`; CTA.

- [ ] **Step 1: Tests**: `privacy.html` contains "2. Information We Collect" and 11 `<section id=`; `terms.html` 14 sections + "Agreement"; `sitemap.html` links to all 21 services, 4 articles, privacy, terms; generated `sitemap.xml` lists exactly the 26 public pages (`index`→`/`, about, services, blog, contact, privacy, terms, sitemap, 10 engineering, 4 articles) with today's `lastmod`; `site.webmanifest` icons point to `images/favicon/icon-192.png` / `icon-512.png`, `theme_color` `#B51E29`, `background_color` `#F8F5EF`; `llms.txt` mentions the four article URLs and "Monday–Friday". FAIL.
- [ ] **Step 2: Write `legal.py`, `sitemap_page.py`**; update manifest and `llms.txt` (hours line → "Monday–Friday 8:00–18:00"; add "## Insights" with the four article links and the sitemap).
- [ ] **Step 3: Build; tests PASS; screenshots vs refs 19, 20, 21.**
- [ ] **Step 4: Commit** `"Rebuild privacy, terms; add human-readable sitemap; regenerate sitemap.xml, manifest, llms.txt"`.

### Task 12: Admin login screen

**Files:**
- Create: `build/content/admin_login.py`; Modify: `build/build.py`

**Interfaces:** Produces `admin/index.html` (`Page(path="admin/index.html", root="../", noindex=True)`, `<meta name="robots" content="noindex,nofollow">`), using `header(p)` and a compact footer; split layout per reference 22: left card (logo, Email address with `mail` icon, Password with `lock` icon + show/hide `eye`/`eye-off` toggle, Remember me, Forgot password? link `mailto:info@alainapproval.com?subject=Admin%20password%20reset`, "Sign in" button, divider, "← Back to website"), right panel photo `al-ain-architecture` under `hero-crimson-overlay.svg` + `gold-arcs.svg`. The existing login `<script>` (from `git show main:admin/index.html`) is copied verbatim into the page (ids `loginForm, email, password, passwordIcon, successAlert, errorAlert` preserved; the `passwordIcon` toggle is adapted to swap sprite `<use>` hrefs instead of Font Awesome classes).

- [ ] **Step 1: Test**: `admin/index.html` has ids `loginForm email password successAlert errorAlert`, `noindex`, links `../index.html`; the legacy script text "sessionStorage.setItem('adminLoggedIn'" present; `check_site` passes (admin path included in check but excluded from sitemap). FAIL.
- [ ] **Step 2: Write `admin_login.py`**; build; test PASS; screenshot vs ref 22.
- [ ] **Step 3: Commit** `"Restyle admin login to reference design, keep existing auth script"`.

### Task 13: Full-site QA, cleanup, docs, merge

**Files:**
- Modify: `README.md` (create: how to build, where content lives, how to add an article/service), `build/build.py` (final page list), delete legacy leftovers (`js/` or `css/` files not referenced, `images/favicon.svg` if still present); Modify: memory file (see step 7)

- [ ] **Step 1: Full build and tests**: `python build/build.py` → 0 problems; `python -m unittest discover -s build/tests -v` → all PASS.
- [ ] **Step 2: Screenshots of all 27 pages at 1440 and 390**: `node shots.mjs . <out>` → exits 0 (no console errors, no horizontal overflow). View each 1440 shot beside its reference; list and fix deviations.
- [ ] **Step 3: Keyboard + ARIA sweep**: `node interact.mjs keyboard index.html services.html contact.html blog.html` → PASS; `interact.mjs nav-drawer index.html` at 390 → drawer opens/closes, `aria-expanded` toggles, body scroll locked.
- [ ] **Step 4: Lighthouse** (Chrome, `npx lighthouse http://localhost:8787/index.html --preset=desktop --quiet --output=json`) on `index.html`, `services.html`, `villa-design.html`: Performance ≥ 90, Accessibility ≥ 90, SEO ≥ 90, CLS < 0.1. Fix regressions (image sizes, font preload, contrast).
- [ ] **Step 5: Grep gates**: `grep -rniE "gcee|lorem|s3.amazonaws|font-awesome|fa-solid|chatbot|Admin@123" --include=*.html . | grep -v "^./admin/(dashboard|messages|blog-manager|services-manager|settings|subscribers|users)"` → only the expected `Admin@123` in `admin/index.html` legacy script.
- [ ] **Step 6: Write `README.md`** (≤ 60 lines): build command, folder map, "to change copy edit `build/content/...` then rebuild", "to add an article copy `build/content/articles/environmental.py`", image pipeline command, deploy = upload repo root (excluding `build/`, `docs/`, `.git`) to cPanel.
- [ ] **Step 7: Commit, merge, record**:
```bash
git add -A && git commit -m "Finalize redesign: QA fixes, README"
git checkout main && git merge --no-ff redesign/2026-reference -m "Merge redesign to October 2026 reference design"
```
Then update memory: new `project` memory `al-ain-redesign-2026` (build-from-`build/` workflow, what was intentionally omitted, Arabic pending) and add its index line to `MEMORY.md`.
