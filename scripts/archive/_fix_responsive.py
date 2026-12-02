"""Apply shared mobile/tablet responsive shell + content patches across HTML pages."""
from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")
PAGES = [
    "index.html",
    "about.html",
    "portfolio.html",
    "services.html",
    "contact.html",
    "tv-advertising.html",
    "digital-marketing.html",
    "branding.html",
    "printing.html",
    "consulting.html",
    "software-development.html",
]


def patch_header_nav(html: str) -> str:
    # Desktop nav: md -> lg
    html = html.replace(
        'class="hidden md:flex items-center gap-8 text-[10px] font-semibold uppercase tracking-widest"',
        'class="hidden lg:flex items-center gap-8 text-[10px] font-semibold uppercase tracking-widest"',
    )
    # Burger: md -> lg
    html = html.replace(
        'class="md:hidden flex flex-col justify-center items-center gap-[6px] w-10 h-10 z-[60] focus:outline-none"',
        'class="lg:hidden flex flex-col justify-center items-center gap-[6px] w-10 h-10 z-[60] focus:outline-none"',
    )
    return html


def patch_mobile_overlay(html: str) -> str:
    # Common overlay patterns (with slight whitespace variance)
    patterns = [
        (
            re.compile(
                r'id="mobile-menu-overlay"\s+class="fixed top-24 right-6 w-\[240px\] bg-\[#121212\] border border-\[#2a2a2a\] rounded-2xl flex flex-col items-center gap-6 py-8 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-\[-10px\]"'
            ),
            'id="mobile-menu-overlay" class="site-mobile-menu fixed right-6 bg-[#121212] border border-[#2a2a2a] rounded-2xl flex flex-col items-center gap-5 py-6 px-2 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-[-10px]"',
        ),
        (
            re.compile(
                r'class="fixed top-24 right-6 w-\[240px\] bg-\[#121212\] border border-\[#2a2a2a\] rounded-2xl flex flex-col items-center gap-6 py-8 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-\[-10px\]"\s+id="mobile-menu-overlay"'
            ),
            'id="mobile-menu-overlay" class="site-mobile-menu fixed right-6 bg-[#121212] border border-[#2a2a2a] rounded-2xl flex flex-col items-center gap-5 py-6 px-2 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-[-10px]"',
        ),
        (
            re.compile(
                r'<div id="mobile-menu-overlay" class="fixed top-24 right-6 w-\[240px\] bg-\[#121212\] border border-\[#2a2a2a\] rounded-2xl flex flex-col items-center gap-6 py-8 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-\[-10px\]">'
            ),
            '<div id="mobile-menu-overlay" class="site-mobile-menu fixed right-6 bg-[#121212] border border-[#2a2a2a] rounded-2xl flex flex-col items-center gap-5 py-6 px-2 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-[-10px]">',
        ),
    ]
    for pat, repl in patterns:
        html = pat.sub(repl, html)

    # Fallback: if still has old classes
    if 'id="mobile-menu-overlay"' in html and "site-mobile-menu" not in html:
        html = re.sub(
            r'(id="mobile-menu-overlay"[^>]*class=")([^"]*)(")',
            lambda m: m.group(1)
            + "site-mobile-menu fixed right-6 bg-[#121212] border border-[#2a2a2a] rounded-2xl flex flex-col items-center gap-5 py-6 px-2 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-[-10px]"
            + m.group(3),
            html,
            count=1,
        )
        # also handle class before id
        if "site-mobile-menu" not in html:
            html = re.sub(
                r'(class=")([^"]*top-24 right-6 w-\[240px\][^"]*)("\s+id="mobile-menu-overlay")',
                r'\1site-mobile-menu fixed right-6 bg-[#121212] border border-[#2a2a2a] rounded-2xl flex flex-col items-center gap-5 py-6 px-2 opacity-0 pointer-events-none transition-all duration-300 z-50 shadow-2xl translate-y-[-10px]\3',
                html,
                count=1,
            )
    return html


def patch_footer(html: str) -> str:
    # Footer links row
    html = html.replace(
        'class="flex flex-row gap-12 md:gap-24 lg:w-1/2 justify-between md:justify-end w-full"',
        'class="site-footer-links"',
    )
    # Mailto large email in footer
    html = re.sub(
        r'(href="mailto:info@impexservices\.co\.in" class="text-2xl md:text-3xl font-medium hover:underline underline-offset-8 transition-all")',
        r'href="mailto:info@impexservices.co.in" class="site-footer-email text-xl sm:text-2xl md:text-3xl font-medium hover:underline underline-offset-8 transition-all"',
        html,
    )
    return html


def patch_typography_and_media(name: str, html: str) -> str:
    # Drop lg:text-8xl
    html = html.replace("lg:text-8xl", "lg:text-6xl")
    # Soften md:text-6xl heroes to md:text-5xl where paired with larger lg
    # Only for common hero patterns — careful not to over-replace
    html = html.replace("md:text-6xl lg:text-7xl", "md:text-5xl lg:text-6xl")
    html = html.replace("md:text-6xl lg:text-6xl", "md:text-5xl lg:text-6xl")
    html = html.replace("md:text-5xl lg:text-7xl", "md:text-5xl lg:text-6xl")

    # Duplicate break-words
    html = re.sub(r"\bbreak-words\s+([^\"']*?)\s+break-words\b", r"break-words \1", html)

    # Ultra-wide aspects
    html = html.replace("aspect-[21/9]", "aspect-[16/10] md:aspect-[21/9]")
    # Avoid double-prefix if re-run
    html = html.replace(
        "aspect-[16/10] md:aspect-[16/10] md:aspect-[21/9]",
        "aspect-[16/10] md:aspect-[21/9]",
    )

    # Process / context 3-col early -> lg
    html = html.replace("grid-cols-1 md:grid-cols-3", "grid-cols-1 md:grid-cols-2 lg:grid-cols-3")
    # Avoid double
    html = html.replace(
        "grid-cols-1 md:grid-cols-2 lg:grid-cols-2 lg:grid-cols-3",
        "grid-cols-1 md:grid-cols-2 lg:grid-cols-3",
    )
    html = html.replace(
        "grid-cols-1 md:grid-cols-2 lg:grid-cols-3 lg:grid-cols-3",
        "grid-cols-1 md:grid-cols-2 lg:grid-cols-3",
    )

    # Partner grids tighter gap
    html = html.replace(
        "grid grid-cols-2 md:grid-cols-4 gap-8",
        "grid grid-cols-2 md:grid-cols-4 gap-6 md:gap-8",
    )

    if name == "index.html":
        html = html.replace(
            'class="relative w-full h-screen flex flex-col justify-center items-center lg:items-start overflow-hidden px-6 md:px-16 lg:px-24"',
            'class="relative w-full min-h-[100svh] flex flex-col justify-center items-center lg:items-start overflow-hidden px-6 md:px-16 lg:px-24"',
        )
        # pricing blurb fixed height
        html = html.replace(
            'class="text-gray-400 text-xs mt-2 h-10"',
            'class="text-gray-400 text-xs mt-2"',
        )
        # hero h1 break-words if missing on main hero — add if text-balance present without break-words nearby
        html = re.sub(
            r'(<h1 class=")(?![^"]*break-words)([^"]*text-balance[^"]*")',
            r'\1break-words \2',
            html,
            count=1,
        )

    if name == "portfolio.html":
        html = html.replace(
            'class="flex justify-between items-center mt-4"',
            'class="flex flex-col gap-2 sm:flex-row sm:justify-between sm:items-center mt-4"',
        )

    if name == "contact.html":
        html = html.replace(
            'class="flex justify-between items-center gap-4 font-medium text-lg md:text-2xl list-none hover:text-gray-300 transition-colors"',
            'class="flex justify-between items-start gap-4 font-medium text-base sm:text-lg md:text-2xl list-none hover:text-gray-300 transition-colors"',
        )

    return html


def main():
    for name in PAGES:
        path = ROOT / name
        html = path.read_text(encoding="utf-8")
        orig = html
        html = patch_header_nav(html)
        html = patch_mobile_overlay(html)
        html = patch_footer(html)
        html = patch_typography_and_media(name, html)
        if html != orig:
            path.write_text(html, encoding="utf-8")
            print(f"updated {name}")
        else:
            print(f"no change {name}")


if __name__ == "__main__":
    main()
