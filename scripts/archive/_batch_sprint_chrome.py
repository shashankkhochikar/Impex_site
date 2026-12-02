# -*- coding: utf-8 -*-
"""One-shot batch updater: SEO meta, WhatsApp header, JSON-LD, footer rel, skip link.
Run from repo root: python scripts/_batch_sprint_chrome.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PAGE_META = {
    "index.html": ("meta.index", "meta.indexDescription", "https://www.impexservices.co.in/", "index.html"),
    "about.html": ("meta.about", "meta.aboutDescription", "https://www.impexservices.co.in/about.html", "about.html"),
    "contact.html": ("meta.contact", "meta.contactDescription", "https://www.impexservices.co.in/contact.html", "contact.html"),
    "services.html": ("meta.services", "meta.servicesDescription", "https://www.impexservices.co.in/services.html", "services.html"),
    "portfolio.html": ("meta.portfolio", "meta.portfolioDescription", "https://www.impexservices.co.in/portfolio.html", "portfolio.html"),
    "tv-advertising.html": ("meta.tvAdvertising", "meta.tvAdvertisingDescription", "https://www.impexservices.co.in/tv-advertising.html", "tv-advertising.html"),
    "branding.html": ("meta.branding", "meta.brandingDescription", "https://www.impexservices.co.in/branding.html", "branding.html"),
    "digital-marketing.html": ("meta.digitalMarketing", "meta.digitalMarketingDescription", "https://www.impexservices.co.in/digital-marketing.html", "digital-marketing.html"),
    "printing.html": ("meta.printing", "meta.printingDescription", "https://www.impexservices.co.in/printing.html", "printing.html"),
    "consulting.html": ("meta.consulting", "meta.consultingDescription", "https://www.impexservices.co.in/consulting.html", "consulting.html"),
    "software-development.html": ("meta.softwareDevelopment", "meta.softwareDevelopmentDescription", "https://www.impexservices.co.in/software-development.html", "software-development.html"),
}

OG_IMAGE = "https://www.impexservices.co.in/assets/images/impex/hero-tv-reach.jpg"

JSON_LD = """
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "LocalBusiness",
      "name": "Impex Multiservices",
      "url": "https://www.impexservices.co.in",
      "email": "impexkop@gmail.com",
      "telephone": ["+91-95030-08804", "+91-98229-12267"],
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "1813 A Ward, Shiv Shakti Apt, Nivrutti Chowk",
        "addressLocality": "Kolhapur",
        "addressRegion": "Maharashtra",
        "postalCode": "416012",
        "addressCountry": "IN"
      },
      "areaServed": ["Kolhapur", "Maharashtra"],
      "sameAs": ["https://www.impexservices.co.in"]
    }
    </script>
"""

WHATSAPP_HEADER = """
        <a
          href="https://wa.me/919503008804?text=Hi%20Impex%2C%20I%27d%20like%20to%20discuss%20a%20project."
          class="header-whatsapp inline-flex items-center justify-center w-10 h-10 rounded-full border border-white/20 hover:bg-white hover:text-black transition-colors"
          target="_blank"
          rel="noopener noreferrer"
          aria-label="Chat on WhatsApp"
          data-i18n-aria="aria.whatsapp"
          data-whatsapp-link
        >
          <svg class="w-4 h-4" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.435 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
        </a>
"""

WHATSAPP_MOBILE = """
            <a href="https://wa.me/919503008804?text=Hi%20Impex%2C%20I%27d%20like%20to%20discuss%20a%20project." target="_blank" rel="noopener noreferrer" class="text-xs font-semibold uppercase tracking-widest hover:text-gray-400 transition-colors py-1" data-i18n="common.cta.chatWhatsApp" data-whatsapp-link>WhatsApp</a>
"""

SKIP_LINK = """    <a href="#smooth-content" class="skip-to-content" data-i18n="common.skipToContent">Skip to content</a>
"""

DESC_FALLBACKS = {
    "index.html": "Kolhapur full-service media partner for Maharashtra TV advertising, digital marketing, branding, print, consulting, and software.",
    "about.html": "About Impex Multiservices: Kolhapur team for TV placement, digital, branding, print, consulting, and software.",
    "contact.html": "Contact Impex Multiservices in Kolhapur for TV ads, digital, branding, print, consulting, or software.",
    "services.html": "Explore Impex services: TV advertising, digital marketing, branding, printing, consulting, and software development.",
    "portfolio.html": "TV format examples and on-air styles Impex places on Maharashtra news channels.",
    "tv-advertising.html": "Plan and place TV ads on Maharashtra news partners—spots, scrolls, bands, and more.",
    "branding.html": "Brand identity, guidelines, and campaign kits for TV, digital, and print.",
    "digital-marketing.html": "Social, Meta & Google ads, content, and reporting aligned with TV flights.",
    "printing.html": "Brochures, flex, POS, and outdoor print timed to media flights.",
    "consulting.html": "Media mix and go-to-market consulting for Maharashtra brands.",
    "software-development.html": "Impex software development: business websites, practical AI assistants, and mobile apps paired with TV, digital, and branding campaigns.",
}


def ensure_seo(html: str, page: str) -> str:
    title_key, desc_key, canonical, _ = PAGE_META[page]
    desc = DESC_FALLBACKS[page]

    # Remove existing description / og / twitter / canonical we may re-add (idempotent-ish)
    html = re.sub(r'\s*<meta\s+name="description"[^>]*>', "", html, flags=re.I)
    html = re.sub(r'\s*<meta\s+property="og:[^"]+"[^>]*>', "", html, flags=re.I)
    html = re.sub(r'\s*<meta\s+name="twitter:[^"]+"[^>]*>', "", html, flags=re.I)
    html = re.sub(r'\s*<link\s+rel="canonical"[^>]*>', "", html, flags=re.I)
    html = re.sub(
        r'\s*<script type="application/ld\+json">[\s\S]*?</script>',
        "",
        html,
        count=1,
    )

    block = f"""
    <meta name="description" content="{desc}" data-i18n="{desc_key}">
    <link rel="canonical" href="{canonical}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="" data-i18n="{title_key}">
    <meta property="og:description" content="{desc}" data-i18n="{desc_key}">
    <meta property="og:image" content="{OG_IMAGE}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="" data-i18n="{title_key}">
    <meta name="twitter:description" content="{desc}" data-i18n="{desc_key}">
    <link rel="alternate" hreflang="en" href="{canonical}">
    <link rel="alternate" hreflang="mr" href="{canonical}">
    <link rel="alternate" hreflang="x-default" href="{canonical}">
"""

    # Insert after <title>...</title>
    html = re.sub(
        r"(<title[^>]*>[\s\S]*?</title>)",
        r"\1" + block,
        html,
        count=1,
        flags=re.I,
    )

    if "application/ld+json" not in html:
        html = html.replace("</head>", JSON_LD + "\n</head>", 1)

    return html


def ensure_whatsapp_header(html: str) -> str:
    if "data-whatsapp-link" in html and "header-whatsapp" in html:
        return html

    # Insert WhatsApp before mobile-menu-btn inside header actions
    pattern = re.compile(
        r'(<div class="flex items-center gap-4 z-\[60\]">\s*)'
        r'([\s\S]*?)'
        r'(<button[^>]*id="mobile-menu-btn")',
        re.I,
    )

    def repl(m: re.Match) -> str:
        block = m.group(2)
        if "header-whatsapp" in block or "data-whatsapp-link" in block:
            return m.group(0)
        return m.group(1) + block + WHATSAPP_HEADER + "\n" + m.group(3)

    new_html, n = pattern.subn(repl, html, count=1)
    if n == 0:
        # Fallback: before mobile-menu-btn anywhere
        new_html = re.sub(
            r'(<button[^>]*id="mobile-menu-btn")',
            WHATSAPP_HEADER + r"\n\1",
            html,
            count=1,
        )
    else:
        html = new_html

    # Mobile menu WhatsApp before contact CTA
    if 'data-i18n="common.cta.chatWhatsApp"' not in html:
        html = re.sub(
            r'(id="mobile-menu-overlay"[^>]*>)([\s\S]*?)(<a[^>]*href="contact\.html"[^>]*data-i18n="nav\.contact")',
            lambda m: m.group(1) + m.group(2) + WHATSAPP_MOBILE + "\n" + m.group(3),
            html,
            count=1,
            flags=re.I,
        )
    return html


def ensure_skip(html: str) -> str:
    if "skip-to-content" in html:
        return html
    html = re.sub(
        r'(<body[^>]*>\s*)',
        r"\1" + SKIP_LINK,
        html,
        count=1,
        flags=re.I,
    )
    return html


def fix_footer_maps(html: str) -> str:
    # Add rel to google maps links missing it
    def fix_a(m: re.Match) -> str:
        tag = m.group(0)
        if "rel=" in tag:
            return tag
        return tag[:-1] + ' rel="noopener noreferrer">'

    return re.sub(
        r'<a[^>]+google\.com/maps[^>]+target="_blank"[^>]*>',
        fix_a,
        html,
        flags=re.I,
    )


def main() -> None:
    for page in PAGE_META:
        path = ROOT / page
        if not path.exists():
            print("skip missing", page)
            continue
        html = path.read_text(encoding="utf-8")
        html = ensure_seo(html, page)
        html = ensure_whatsapp_header(html)
        html = ensure_skip(html)
        html = fix_footer_maps(html)
        path.write_text(html, encoding="utf-8")
        print("updated", page)


if __name__ == "__main__":
    main()
