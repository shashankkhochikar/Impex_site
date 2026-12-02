# Impex Multiservices website

Static multi-page site for Impex Multiservices (Kolhapur) — TV, digital, branding, print, consulting, and software.

## Local preview

Serve the repo root with any static server, for example:

```bash
npx serve .
```

Or open HTML files directly (`file://`). i18n works offline via `assets/i18n/locales.js`.

## Build commands

```bash
npm install
npm run build:css      # Tailwind → assets/css/tailwind.css
python _build_locales_js.py   # or: npm run build:i18n
python scripts/inject_partials.py   # or: npm run inject
```

Full pipeline: `npm run build`

## Shared chrome (partials)

Edit these, then run inject:

- `partials/header.html`
- `partials/mobile-menu.html`
- `partials/footer.html`
- `partials/json-ld-local-business.html`
- `partials/skip-and-live.html`

Do **not** hand-edit header/footer blocks inside page HTML; they are replaced on inject.

## i18n

Source of truth: `assets/i18n/en.json` and `assets/i18n/mr.json`.  
Rebuild the embedded bundle with `_build_locales_js.py` after locale edits.

Language is client-toggled (same URL). `hreflang` alternates point at the same canonical URL.

## Contact form

The form opens the visitor’s email client (`mailto:impexkop@gmail.com`) or WhatsApp (`wa.me/919503008804`) with a pre-filled message. Nothing is stored on the site server.

## Deploy

Upload the static files (HTML, `assets/`, `robots.txt`, `sitemap.xml`). Point the host’s 404 to `404.html` when supported (Netlify `_redirects` / Apache `ErrorDocument` / nginx `error_page`).

Canonical host: `https://www.impexservices.co.in`
