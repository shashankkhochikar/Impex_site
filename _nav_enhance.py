# One-shot HTML navigation enhancements for Impex static site
from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")

FOOTER_SERVICES = """
                    <div class="flex flex-col gap-6">
                        <span class="text-[10px] font-semibold uppercase tracking-widest text-gray-500">Services</span>
                        <nav class="flex flex-col gap-3 text-sm font-medium">
                            <a href="tv-advertising.html" class="hover:opacity-50 transition-opacity">TV Advertising</a>
                            <a href="digital-marketing.html" class="hover:opacity-50 transition-opacity">Digital Marketing</a>
                            <a href="branding.html" class="hover:opacity-50 transition-opacity">Branding</a>
                            <a href="printing.html" class="hover:opacity-50 transition-opacity">Printing</a>
                            <a href="consulting.html" class="hover:opacity-50 transition-opacity">Consulting</a>
                        </nav>
                    </div>
"""

FOOTER_SERVICES_ABOUT = """
                    <div class="flex flex-col gap-6">
                      <span
                        class="text-[10px] font-semibold uppercase tracking-widest text-gray-500"
                        >Services</span
                      >
                      <nav class="flex flex-col gap-3 text-sm font-medium">
                        <a href="tv-advertising.html" class="hover:opacity-50 transition-opacity">TV Advertising</a>
                        <a href="digital-marketing.html" class="hover:opacity-50 transition-opacity">Digital Marketing</a>
                        <a href="branding.html" class="hover:opacity-50 transition-opacity">Branding</a>
                        <a href="printing.html" class="hover:opacity-50 transition-opacity">Printing</a>
                        <a href="consulting.html" class="hover:opacity-50 transition-opacity">Consulting</a>
                      </nav>
                    </div>
"""

BREADCRUMBS = {
    "about.html": ("About", None),
    "portfolio.html": ("Portfolio", None),
    "services.html": ("Services", None),
    "contact.html": ("Contact", None),
    "tv-advertising.html": ("TV Advertising", "services.html"),
    "digital-marketing.html": ("Digital Marketing", "services.html"),
    "branding.html": ("Branding", "services.html"),
    "printing.html": ("Printing", "services.html"),
    "consulting.html": ("Consulting", "services.html"),
}


def breadcrumb_html(label, parent=None):
    parts = ['<nav class="site-breadcrumb fade-up" aria-label="Breadcrumb">',
             '<a href="index.html">Home</a>',
             '<span aria-hidden="true">/</span>']
    if parent == "services.html":
        parts += ['<a href="services.html">Services</a>',
                  '<span aria-hidden="true">/</span>',
                  f'<span aria-current="page">{label}</span>']
    else:
        parts.append(f'<span aria-current="page">{label}</span>')
    parts.append("</nav>")
    return "\n                        ".join(parts)


def add_footer_services(html: str, about_style=False) -> str:
    if "TV Advertising</a>" in html and ">Services</span" in html and "flex flex-col gap-6\">\n                        <span class=\"text-[10px] font-semibold uppercase tracking-widest text-gray-500\">Services</span>" in html:
        return html  # already
    if 'href="tv-advertising.html" class="hover:opacity-50 transition-opacity">TV Advertising</a>' in html and "Services</span" in html.split("Menu")[-1][:800] if "Menu" in html else "":
        # check for services column more simply
        pass
    if re.search(r'>Services</span>\s*<nav class="flex flex-col gap-3[^>]*>\s*<a href="tv-advertising', html):
        return html

    block = FOOTER_SERVICES_ABOUT if about_style else FOOTER_SERVICES

    # Insert Services column before Contact column in footer
    patterns = [
        # compact
        (r'(<!-- Social -->|<!-- Contact -->|<div class="flex flex-col gap-6">\s*<span class="text-\[10px\] font-semibold uppercase tracking-widest text-gray-500">Contact</span>)',
         block + r'\n                    \1'),
    ]

    # Prefer inserting after Menu block closing </div> before Contact/Social
    m = re.search(
        r'(href="contact\.html" class="hover:opacity-50 transition-opacity">Contact</a>\s*</nav>\s*</div>)(\s*)(<!-- Social -->|<!-- Contact -->|<div class="flex flex-col gap-6">)',
        html,
    )
    if m:
        return html[: m.end(1)] + "\n" + block + m.group(2) + html[m.start(3) :]

    # about / index multiline Contact link
    m2 = re.search(
        r'(href="contact\.html"\s+class="hover:opacity-50 transition-opacity"\s*>\s*Contact</a\s*>\s*)(\s*</nav>\s*</div>)(\s*)(<div class="flex flex-col gap-6">)',
        html,
        re.S,
    )
    if m2:
        return html[: m2.end(2)] + "\n" + (FOOTER_SERVICES_ABOUT if about_style else FOOTER_SERVICES) + m2.group(3) + html[m2.start(4) :]

    print("  WARN: footer services not inserted")
    return html


def fix_portfolio(html: str) -> str:
    html = html.replace('href="#"', 'href="tv-advertising.html"', 4)
    old = """                    <div class="flex flex-wrap gap-6 text-sm font-semibold uppercase tracking-widest">
                        <a href="digital-marketing.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Digital Marketing</a>
                        <a href="branding.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Branding</a>
                        <a href="printing.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Printing</a>
                    </div>"""
    new = """                    <div class="flex flex-wrap gap-6 text-sm font-semibold uppercase tracking-widest">
                        <a href="tv-advertising.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">TV Advertising</a>
                        <a href="digital-marketing.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Digital Marketing</a>
                        <a href="branding.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Branding</a>
                        <a href="printing.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Printing</a>
                        <a href="consulting.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Consulting</a>
                        <a href="services.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">All Services</a>
                    </div>"""
    html = html.replace(old, new)
    # partners section id
    html = html.replace(
        '<!-- Channel Partners -->\n            <section class="w-full px-6 py-16 md:py-20 border-t border-brand-border bg-brand-dark">',
        '<!-- Channel Partners -->\n            <section id="partners" class="w-full px-6 py-16 md:py-20 border-t border-brand-border bg-brand-dark">',
    )
    return html


def wrap_partner_logos(html: str) -> str:
    # Wrap partner image blocks as links to tv advertising partners
    def repl(m):
        img = m.group(0)
        if "href=" in img or "<a " in img:
            return img
        # extract alt for label
        alt_m = re.search(r'alt="([^"]+)"', img)
        alt = alt_m.group(1) if alt_m else "Partner"
        return f'<a href="tv-advertising.html#partners" class="flex flex-col items-center gap-3 text-center hover:opacity-80 transition-opacity" aria-label="{alt}">{img}</a>'

    # Only transform standalone partner divs that contain partners/ images
    pattern = re.compile(
        r'<div class="flex flex-col items-center gap-3 text-center">\s*'
        r'(<img src="assets/images/partners/[^"]+"[^>]*>\s*'
        r'<span class="[^"]*">[^<]+</span>)\s*'
        r'</div>',
        re.S,
    )

    def repl_block(m):
        inner = m.group(1)
        alt_m = re.search(r'alt="([^"]+)"', inner)
        alt = alt_m.group(1) if alt_m else "Partner"
        return (
            f'<a href="tv-advertising.html#partners" class="flex flex-col items-center gap-3 text-center hover:opacity-80 transition-opacity" aria-label="{alt}">'
            f"{inner}</a>"
        )

    return pattern.sub(repl_block, html)


def fix_about(html: str) -> str:
    html = html.replace(
        'class="h-10 md:h-12 w-auto object-contain"',
        'class="h-9 md:h-10 w-auto object-contain"',
        1,
    )
    caps = [
        ("TV Advertising", "tv-advertising.html"),
        ("Digital Marketing", "digital-marketing.html"),
        ("Branding", "branding.html"),
        ("Printing", "printing.html"),
        ("Consulting", "consulting.html"),
    ]
    for label, href in caps:
        # Replace h3 text-only with linked heading + explore
        old_h3 = f"""                  <h3
                    class="break-words text-2xl font-medium uppercase tracking-tight"
                  >
                    {label}
                  </h3>"""
        new_h3 = f"""                  <h3
                    class="break-words text-2xl font-medium uppercase tracking-tight"
                  >
                    <a href="{href}" class="hover:opacity-60 transition-opacity">{label}</a>
                  </h3>
                  <a href="{href}" class="text-[10px] font-semibold uppercase tracking-widest text-gray-400 hover:text-white transition-colors w-fit">Explore →</a>"""
        if old_h3 in html:
            html = html.replace(old_h3, new_h3)
    return html


def fix_index(html: str) -> str:
    # About CTA
    marker = """                <div class="grid grid-cols-1 md:grid-cols-2 fade-up gap-5">
                  <div>
                    <p class="text-gray-400 text-md leading-relaxed font-light">
                      Impex Multiservices is based in Kolhapur"""
    if 'href="about.html"' not in html[html.find("(About Us)"):html.find("(About Us)") + 2500] if "(About Us)" in html else True:
        insert_cta = """
                <a href="about.html" class="inline-flex items-center gap-3 text-[10px] font-semibold uppercase tracking-widest border-b border-brand-border pb-1 hover:opacity-50 transition-opacity w-fit fade-up">
                  <span>About Impex</span>
                  <span aria-hidden="true">→</span>
                </a>
"""
        # Insert after the two-column about paragraphs block closing
        needle = """                </div>
              </div>

              <div
                class="lg:col-span-5 relative h-[500px] w-full overflow-hidden rounded-lg image-reveal-container"
              >"""
        replacement = """                </div>
                <a href="about.html" class="inline-flex items-center gap-3 text-[10px] font-semibold uppercase tracking-widest border-b border-brand-border pb-1 hover:opacity-50 transition-opacity w-fit fade-up">
                  <span>About Impex</span>
                  <span aria-hidden="true">→</span>
                </a>
              </div>

              <div
                class="lg:col-span-5 relative h-[500px] w-full overflow-hidden rounded-lg image-reveal-container"
              >"""
        if needle in html:
            html = html.replace(needle, replacement, 1)

    # Hero pillars
    old_pillars = """          <div
            class="absolute bottom-6 left-6 right-6 grid grid-cols-5 gap-2 items-end text-[10px] font-semibold uppercase tracking-widest text-gray-400 z-10 hidden md:grid fade-up"
          >
            <div class="flex flex-col gap-1">
              <span>01/</span><span>TV Ads</span>
            </div>
            <div class="flex flex-col gap-1">
              <span>Digital</span>
            </div>
            <div class="flex flex-col gap-1 text-center">
              <span>Branding</span>
            </div>
            <div class="flex flex-col gap-1 text-center">
              <span>Print</span>
            </div>
            <div class="flex flex-col gap-1 text-right">
              <span>Consulting</span><span>&copy; 2026</span>
            </div>
          </div>"""
    new_pillars = """          <div
            class="absolute bottom-6 left-6 right-6 grid grid-cols-5 gap-2 items-end text-[10px] font-semibold uppercase tracking-widest text-gray-400 z-10 hidden md:grid fade-up"
          >
            <a href="tv-advertising.html" class="flex flex-col gap-1 hover:text-white transition-colors">
              <span>01/</span><span>TV Ads</span>
            </a>
            <a href="digital-marketing.html" class="flex flex-col gap-1 hover:text-white transition-colors">
              <span>Digital</span>
            </a>
            <a href="branding.html" class="flex flex-col gap-1 text-center hover:text-white transition-colors">
              <span>Branding</span>
            </a>
            <a href="printing.html" class="flex flex-col gap-1 text-center hover:text-white transition-colors">
              <span>Print</span>
            </a>
            <a href="consulting.html" class="flex flex-col gap-1 text-right hover:text-white transition-colors">
              <span>Consulting</span><span>&copy; 2026</span>
            </a>
          </div>"""
    html = html.replace(old_pillars, new_pillars)
    return html


def fix_services_rates(html: str) -> str:
    mapping = [
        ("TV Advertising", "tv-advertising.html"),
        ("Digital Marketing", "digital-marketing.html"),
        ("Branding &amp; Print", "branding.html"),
        ("Consulting", "consulting.html"),
    ]
    for title, href in mapping:
        # Add View scope before Get a Quote in each card that has this title
        pattern = (
            rf'(<h3 class="break-words text-xl font-medium tracking-tight">{re.escape(title)}</h3>.*?'
            rf'<a href="contact\.html" class="w-full py-4 text-center border border-brand-border rounded-full text-\[10px\] font-semibold uppercase tracking-widest hover:bg-brand-light hover:text-brand-dark transition-colors">\s*'
            rf'Get a Quote\s*</a>)'
        )

        def repl(m, href=href):
            block = m.group(1)
            if "View scope" in block:
                return block
            return block.replace(
                '<a href="contact.html"',
                f'<a href="{href}" class="w-full py-3 text-center text-[10px] font-semibold uppercase tracking-widest text-gray-400 hover:text-white transition-colors">View scope</a>\n                                <a href="contact.html"',
                1,
            )

        html = re.sub(pattern, repl, html, count=1, flags=re.S)
    return html


def inject_breadcrumb(html: str, filename: str) -> str:
    if filename not in BREADCRUMBS:
        return html
    label, parent = BREADCRUMBS[filename]
    crumb = breadcrumb_html(label, parent)

    # Service detail pages already have a simple breadcrumb - replace it
    old_simple = re.search(
        r'<div class="flex gap-2 text-\[10px\][^"]*tracking-widest text-gray-500[^"]*"[^>]*>\s*'
        r'<a href="services\.html"[^>]*>Services</a><span>/</span><span>[^<]+</span>\s*</div>',
        html,
    )
    if old_simple:
        return html[: old_simple.start()] + crumb + html[old_simple.end() :]

    # For hub pages, insert after hero section opening content / first max-w-7xl
    # Look for first fade-up label row and prepend breadcrumb before it inside hero
    if filename in ("about.html", "portfolio.html", "services.html", "contact.html"):
        if 'aria-label="Breadcrumb"' in html:
            return html
        # Insert near start of main hero
        patterns = [
            r'(<section class="w-full pt-\d+[^"]*"[^>]*>\s*<div class="max-w-7xl mx-auto[^"]*"[^>]*>)',
            r'(<section\s+class="w-full pt-\d+[^"]*px-6 bg-brand-dark"[^>]*>\s*<div class="max-w-7xl mx-auto[^"]*"[^>]*>)',
        ]
        for p in patterns:
            m = re.search(p, html)
            if m:
                return html[: m.end()] + "\n                    " + crumb + "\n                    " + html[m.end() :]
    return html


def add_tv_partners_id(html: str) -> str:
    html = html.replace(
        '<div class="flex gap-4 text-[10px] font-semibold uppercase tracking-widest text-gray-500">Channel partners</div>',
        '<div id="partners" class="flex gap-4 text-[10px] font-semibold uppercase tracking-widest text-gray-500">Channel partners</div>',
        1,
    )
    return html


def main():
    for path in sorted(ROOT.glob("*.html")):
        name = path.name
        html = path.read_text(encoding="utf-8")
        original = html
        about_style = name in ("about.html", "index.html")

        html = add_footer_services(html, about_style=about_style)
        html = inject_breadcrumb(html, name)
        html = wrap_partner_logos(html)

        if name == "portfolio.html":
            html = fix_portfolio(html)
        if name == "about.html":
            html = fix_about(html)
        if name == "index.html":
            html = fix_index(html)
        if name == "services.html":
            html = fix_services_rates(html)
        if name == "tv-advertising.html":
            html = add_tv_partners_id(html)

        if html != original:
            path.write_text(html, encoding="utf-8", newline="\n")
            print(f"OK {name}")
        else:
            print(f"-- {name} (no change / partial)")


if __name__ == "__main__":
    main()
