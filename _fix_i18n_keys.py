# -*- coding: utf-8 -*-
"""Fix i18n key collisions and untagged split nav labels across HTML pages."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HTML_FILES = list(ROOT.glob("*.html"))

# Global wrong-key remaps (safe sitewide)
KEY_FIXES = [
    ('data-i18n="script.servicesMobileLabel"', 'data-i18n="nav.services"'),
]

# After first pass, pricing cards still need package titles — restore only inside pricing section
# We'll handle pricing package titles with a more specific second pass on index.html

PREFERRED_TEXT_KEYS = {
    "Home": "nav.home",
    "Portfolio": "nav.portfolio",
    "About": "nav.about",
    "Services": "nav.services",
    "Contact": "nav.contact",
    "All Services": "nav.allServices",
    "Menu": "footer.menu",
    "Want to talk to us?": "footer.wantToTalk",
    "Visit Us": "footer.visitUs",
    "Email us": "footer.emailUs",
    "Call us": "footer.callUs",
}


def fix_split_nav_spans(html: str) -> str:
    """Tag <span>Label</span broken across lines without data-i18n."""

    def repl(m: re.Match) -> str:
        label = m.group("label").strip()
        key = PREFERRED_TEXT_KEYS.get(label)
        if not key:
            return m.group(0)
        if "data-i18n" in m.group(0):
            return m.group(0)
        return f'<span data-i18n="{key}">{label}</span'

    # <span>Portfolio</span  OR  <span>\n  Portfolio\n</span>
    html = re.sub(
        r"<span(?P<attrs>[^>]*)>(?P<label>Home|Portfolio|About|Services|Contact)</span\s*>",
        lambda m: m.group(0)
        if "data-i18n" in m.group("attrs")
        else f'<span{m.group("attrs")} data-i18n="{PREFERRED_TEXT_KEYS[m.group("label")]}">{m.group("label")}</span>',
        html,
    )
    # Split closing: <span>Portfolio</span\n          >
    html = re.sub(
        r"<span(?P<attrs>[^>]*)>(?P<label>Home|Portfolio|About|Services|Contact)</span\s*\n\s*>",
        lambda m: m.group(0)
        if "data-i18n" in m.group("attrs")
        else f'<span{m.group("attrs")} data-i18n="{PREFERRED_TEXT_KEYS[m.group("label")]}">{m.group("label")}</span>',
        html,
    )
    return html


def force_preferred_keys_on_text(html: str) -> str:
    """Rewrite data-i18n on elements whose text is a preferred chrome label."""
    for label, key in PREFERRED_TEXT_KEYS.items():
        # elements already with some data-i18n and exact text
        pattern = re.compile(
            rf'(<(?:span|a|button|p|h[1-6]|label)\b[^>]*?)\sdata-i18n="[^"]+"([^>]*>)(\s*{re.escape(label)}\s*)(</(?:span|a|button|p|h[1-6]|label)>)',
            re.I,
        )

        def repl(m: re.Match, k=key) -> str:
            return f'{m.group(1)} data-i18n="{k}"{m.group(2)}{m.group(3)}{m.group(4)}'

        html = pattern.sub(repl, html)

        # elements without data-i18n
        pattern2 = re.compile(
            rf'(<(?:span|a|button)\b)((?:(?!data-i18n)[^>])*)(>)(\s*{re.escape(label)}\s*)(</(?:span|a|button)>)',
            re.I,
        )

        def repl2(m: re.Match, k=key) -> str:
            return f'{m.group(1)}{m.group(2)} data-i18n="{k}"{m.group(3)}{m.group(4)}{m.group(5)}'

        html = pattern2.sub(repl2, html)
    return html


def fix_index_sections(html: str) -> str:
    """Correct hero-strip, services-list, and pricing keys on index.html."""
    # Hero dock strip (absolute bottom-6 grid)
    html = re.sub(
        r'(absolute bottom-6[\s\S]*?</section>)',
        lambda m: (
            m.group(1)
            .replace(
                'data-i18n="index.servicesSection.items.branding.title"',
                'data-i18n="common.heroStrip.branding"',
            )
            .replace(
                'data-i18n="index.pricingSection.packages.consulting.title"',
                'data-i18n="common.heroStrip.consulting"',
            )
            .replace(
                'data-i18n="index.servicesSection.items.software.title"',
                'data-i18n="common.heroStrip.software"',
            )
            .replace(
                'data-i18n="index.servicesSection.items.consulting.title"',
                'data-i18n="common.heroStrip.consulting"',
            )
        ),
        html,
        count=1,
    )

    # Services list (#services): use items.*.title
    def services_block(m: re.Match) -> str:
        block = m.group(1)
        for pkg, item in (
            ("tvAdvertising", "tvAdvertising"),
            ("digitalMarketing", "digitalMarketing"),
            ("consulting", "consulting"),
            ("softwareDevelopment", "software"),
        ):
            block = block.replace(
                f'data-i18n="index.pricingSection.packages.{pkg}.title"',
                f'data-i18n="index.servicesSection.items.{item}.title"',
            )
        return block

    html = re.sub(
        r'(id="services"[\s\S]*?id="scroll-stack-section")',
        services_block,
        html,
        count=1,
    )

    # Pricing section: use packages.*.title
    mapping = {
        "TV Advertising": "index.pricingSection.packages.tvAdvertising.title",
        "Digital Marketing": "index.pricingSection.packages.digitalMarketing.title",
        "Branding &amp; Print": "index.pricingSection.packages.brandingPrint.title",
        "Branding & Print": "index.pricingSection.packages.brandingPrint.title",
        "Consulting": "index.pricingSection.packages.consulting.title",
        "Software Development": "index.pricingSection.packages.softwareDevelopment.title",
    }

    def pricing_block(m: re.Match) -> str:
        section = m.group(1)
        for label, key in mapping.items():
            section = re.sub(
                rf'(<h3\b[^>]*?)\sdata-i18n="[^"]+"([^>]*>\s*){re.escape(label)}(\s*</h3>)',
                rf'\1 data-i18n="{key}"\2{label}\3',
                section,
            )
        return section

    html = re.sub(
        r'(<!-- 05 Pricing[\s\S]*?</main>)',
        pricing_block,
        html,
        count=1,
    )
    return html


def fix_footer_services_heading(html: str) -> str:
    # Footer column heading "Services" should be footer.servicesHeading not nav.services
    # Pattern: tracking-widest text-gray-500 ... >Services
    html = re.sub(
        r'(text-gray-500[^>]*>[\s\n]*)(?:<[^>]+>)?\s*(?:data-i18n="[^"]+")?',
        lambda m: m.group(0),
        html,
        count=0,
    )
    # More direct: spans that are only Services under footer Services column
    html = re.sub(
        r'(<!-- (?:Right: Links|Social|Menu).*?Services.*?<span[^>]*)\sdata-i18n="nav\.services"([^>]*>\s*Services\s*</span>)',
        r'\1 data-i18n="footer.servicesHeading"\2',
        html,
        flags=re.S,
    )
    # Generic: in footer, heading spans with Services
    def footer_pass(m: re.Match) -> str:
        block = m.group(0)
        # First occurrence of Services as column heading after Menu nav is servicesHeading
        block = re.sub(
            r'(<span\b[^>]*text-gray-500[^>]*)\sdata-i18n="nav\.services"([^>]*>)\s*Services\s*(</span>)',
            r'\1 data-i18n="footer.servicesHeading"\2Services\3',
            block,
            count=1,
        )
        # Contact heading in footer
        block = re.sub(
            r'(<span\b[^>]*text-gray-500[^>]*)\sdata-i18n="nav\.contact"([^>]*>)\s*Contact\s*(</span>)',
            r'\1 data-i18n="footer.contactHeading"\2Contact\3',
            block,
            count=1,
        )
        return block

    html = re.sub(r"<footer\b[\s\S]*?</footer>", footer_pass, html, flags=re.I)
    return html


def fix_breadcrumb_current(html: str, page: str) -> str:
    """Restore page-specific breadcrumb current keys."""
    crumb_keys = {
        "about.html": ("About", "about.breadcrumbCurrent"),
        "contact.html": ("Contact", "contact.breadcrumbCurrent"),
        "services.html": ("Services", "servicesPage.breadcrumbCurrent"),
        "portfolio.html": ("Portfolio", "portfolio.breadcrumbCurrent"),
        "tv-advertising.html": ("TV Advertising", "tvAdvertising.breadcrumbCurrent"),
        "branding.html": ("Branding", "branding.breadcrumbCurrent"),
        "digital-marketing.html": ("Digital Marketing", "digitalMarketing.breadcrumbCurrent"),
        "printing.html": ("Printing", "printing.breadcrumbCurrent"),
        "consulting.html": ("Consulting", "consulting.breadcrumbCurrent"),
        "software-development.html": ("Software Development", "softwareDevelopment.breadcrumbCurrent"),
    }
    if page not in crumb_keys:
        return html
    label, key = crumb_keys[page]

    def crumb_repl(m: re.Match) -> str:
        block = m.group(0)
        block = re.sub(
            rf'(aria-current="page"[^>]*|[^>]*aria-current="page")\s*(?:data-i18n="[^"]*")?',
            lambda mm: mm.group(0),
            block,
        )
        block = re.sub(
            rf'(<span\b)([^>]*aria-current="page"[^>]*)\sdata-i18n="[^"]*"([^>]*>)\s*{re.escape(label)}\s*(</span>)',
            rf'\1\2 data-i18n="{key}"\3{label}\4',
            block,
        )
        block = re.sub(
            rf'(<span\b)([^>]*aria-current="page"(?:(?!data-i18n)[^>])*)(>)\s*{re.escape(label)}\s*(</span>)',
            rf'\1\2 data-i18n="{key}"\3{label}\4',
            block,
        )
        return block

    return re.sub(r'<nav\b[^>]*site-breadcrumb[\s\S]*?</nav>', crumb_repl, html, flags=re.I)


def process(path: Path) -> None:
    html = path.read_text(encoding="utf-8")
    original = html

    for old, new in KEY_FIXES:
        html = html.replace(old, new)

    html = fix_split_nav_spans(html)
    html = force_preferred_keys_on_text(html)
    html = fix_footer_services_heading(html)
    html = fix_breadcrumb_current(html, path.name)

    if path.name == "index.html":
        html = fix_index_sections(html)

    # Footer services links should use services.* keys
    svc_map = {
        "TV Advertising": "services.tvAdvertising",
        "Digital Marketing": "services.digitalMarketing",
        "Branding": "services.branding",
        "Printing": "services.printing",
        "Consulting": "services.consulting",
        "Software Development": "services.softwareDevelopment",
    }

    def footer_svc(m: re.Match) -> str:
        block = m.group(0)
        for label, key in svc_map.items():
            block = re.sub(
                rf'(href="[^"]+\.html"[^>]*)\sdata-i18n="[^"]+"([^>]*>)\s*{re.escape(label)}\s*(</a>)',
                rf'\1 data-i18n="{key}"\2{label}\3',
                block,
            )
            block = re.sub(
                rf'(href="(?:tv-advertising|digital-marketing|branding|printing|consulting|software-development)\.html")((?:(?!data-i18n)[^>])*)(>)\s*{re.escape(label)}\s*(</a>)',
                rf'\1\2 data-i18n="{key}"\3{label}\4',
                block,
            )
        return block

    html = re.sub(r"<footer\b[\s\S]*?</footer>", footer_svc, html, flags=re.I)

    if html != original:
        path.write_text(html, encoding="utf-8", newline="\n")
        print(f"fixed {path.name}")
    else:
        print(f"ok    {path.name}")


def main():
    for f in sorted(HTML_FILES):
        if f.name.startswith("_"):
            continue
        process(f)


if __name__ == "__main__":
    main()
