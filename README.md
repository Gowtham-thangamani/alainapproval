# alainapproval.com

Static marketing site for Al Ain Approval (DAS and Partners network). Redesigned November 2026 to the crimson / gold /
charcoal / ivory reference concept. Design spec and build plan live in `docs/superpowers/`.

## How the site is built

The HTML pages at the repo root (and in `blog/`, plus `admin/index.html`) are **generated**. The source of truth is the
Python generator in `build/` (standard library only, Python 3.10+):

```bash
python build/build.py            # regenerate every page + sitemap.xml, then run the link/HTML checker
python -m unittest discover      # run the test suite (components, pages, checker, assets)
```

The build fails if any internal link or anchor is broken, an image lacks `alt`/`width`/`height`, an `id` is duplicated,
a page has more or fewer than one `<h1>`, JSON-LD does not parse, or a forbidden string appears.

Folder map:

| Path | What it is |
|---|---|
| `build/site.py` | Business facts (phones, offices, socials, network) and the 21-service registry |
| `build/components.py` | Shared HTML components: head, header, footer, hero, cards, steps, FAQ, CTA band, forms |
| `build/schema.py` | JSON-LD builders |
| `build/content/*.py` | One module per page (home, about, services_page, contact, insights, legal, sitemap_page, admin_login) |
| `build/content/services/` | The ten engineering service pages + `common.py` toolkit |
| `build/content/articles/` | Insights articles (`register()` metadata + content); `trade-license-body.html` is carried-over text |
| `build/content/legal/` | Privacy / terms text carried over from the previous site |
| `build/check.py` | Build-time checker |
| `build/assets.py` | One-off image pipeline (needs Pillow): reference pack → `images/` |
| `css/style.css`, `js/main.js` | The only stylesheet and script (hand-written) |
| `contact-handler.php`, `subscribe-handler.php` | Lead and newsletter forwarders to the DAS central admin |

## Editing content

- **Copy on a page**: edit the matching module in `build/content/`, then run `python build/build.py`.
- **Business facts** (phone, offices, hours): `build/site.py`.
- **Add an article**: copy `build/content/articles/environmental.py`, change the metadata and sections, import it in
  `build/content/articles/__init__.py`. The Insights listing, related-article blocks, sitemap page, `sitemap.xml` and
  `llms.txt` (manual) pick it up.
- **Add a service**: add it to `build/site.py`, create a module in `build/content/services/` modelled on `idas.py`, and
  register it in `build/build.py`.
- **Images**: photos are WebP (`images/photos/<name>-1600.webp` + `-800.webp`) with 1200×630 JPEG OG crops in
  `images/og/`. Regenerate from the reference pack with
  `python build/assets.py "<reference pack root>" .` using a Python that has Pillow installed.

Do not hand-edit the generated `*.html` files; the next build overwrites them.

## Forms

All lead forms post `multipart/form-data` to `contact-handler.php` (fields `name, email, phone, company, service,
subject, message, attachment[]`), which forwards to the central admin `/api/contact` with `source: alain-approval`. The
newsletter box posts to `subscribe-handler.php` → `/api/subscribers`. Both report success only on a 2xx from the central
admin and the page shows an inline error with the phone and WhatsApp numbers otherwise.

## Deploying

Upload the repo root to cPanel **excluding** `build/`, `docs/`, `.git/`, `.superpowers/` and `README.md`. Do not
overwrite server-side state: `uploads/`, `admin/data/`, and the server's `email-config.php` if it differs from the repo.
