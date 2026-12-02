# -*- coding: utf-8 -*-
"""Inject shared chrome partials into root *.html pages.

Usage (from repo root):
  python scripts/inject_partials.py

Edit files under partials/, then re-run this script.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTIALS = ROOT / "partials"

PAGE_FILES = sorted(ROOT.glob("*.html"))


def read_partial(name: str) -> str:
    return (PARTIALS / name).read_text(encoding="utf-8").strip() + "\n"


def replace_between(html: str, start_pat: str, end_pat: str, replacement: str) -> str:
    """Replace from first start_pat match through end_pat with replacement."""
    start = re.search(start_pat, html, flags=re.I | re.S)
    if not start:
        return html
    end = re.search(end_pat, html[start.start() :], flags=re.I | re.S)
    if not end:
        return html
    abs_end = start.start() + end.end()
    return html[: start.start()] + replacement + html[abs_end:]


def inject_page(html: str) -> str:
    header = read_partial("header.html")
    mobile = read_partial("mobile-menu.html")
    footer = read_partial("footer.html")
    json_ld = read_partial("json-ld-local-business.html")
    skip = read_partial("skip-and-live.html")

    # Bootstrap placeholders used by new thin pages
    if "<!-- PLACEHOLDER_CHROME -->" in html:
        html = html.replace(
            "<!-- PLACEHOLDER_CHROME -->",
            skip + header + mobile,
            1,
        )
    if "<!-- PLACEHOLDER_FOOTER -->" in html:
        html = html.replace("<!-- PLACEHOLDER_FOOTER -->", footer, 1)

    # JSON-LD: replace existing LocalBusiness block or insert before </head>
    if "INJECT:JSON_LD" in html:
        html = re.sub(
            r"<!-- INJECT:JSON_LD -->[\s\S]*?<!-- /INJECT:JSON_LD -->\n?",
            json_ld,
            html,
            count=1,
        )
    elif 'type="application/ld+json"' in html:
        html = re.sub(
            r"\s*<script type=\"application/ld\+json\">[\s\S]*?</script>\s*",
            "\n" + json_ld + "\n",
            html,
            count=1,
        )
    else:
        html = html.replace("</head>", json_ld + "</head>", 1)

    # Skip + live region right after <body...> (idempotent if already injected)
    if 'class="skip-to-content"' not in html:
        html = re.sub(
            r"(<body[^>]*>)\s*",
            r"\1\n" + skip,
            html,
            count=1,
            flags=re.I,
        )

    # Header: from first <header to matching </header>
    if "INJECT:HEADER" in html:
        html = re.sub(
            r"<!-- INJECT:HEADER -->[\s\S]*?<!-- /INJECT:HEADER -->\n?",
            header,
            html,
            count=1,
        )
    else:
        html = re.sub(
            r"\s*<!-- Navbar -->\s*<header[\s\S]*?</header>",
            "\n" + header.rstrip() + "\n",
            html,
            count=1,
            flags=re.I,
        )
        if "INJECT:HEADER" not in html:
            html = re.sub(
                r"\s*<header[\s\S]*?</header>",
                "\n" + header.rstrip() + "\n",
                html,
                count=1,
                flags=re.I,
            )

    # Mobile menu
    if "INJECT:MOBILE_MENU" in html:
        html = re.sub(
            r"<!-- INJECT:MOBILE_MENU -->[\s\S]*?<!-- /INJECT:MOBILE_MENU -->\n?",
            mobile,
            html,
            count=1,
        )
    else:
        html = re.sub(
            r"\s*<!-- Mobile Dropdown Menu -->\s*<div[^>]*id=\"mobile-menu-overlay\"[\s\S]*?</div>",
            "\n" + mobile.rstrip() + "\n",
            html,
            count=1,
            flags=re.I,
        )
        if "INJECT:MOBILE_MENU" not in html:
            html = re.sub(
                r"\s*<div[^>]*id=\"mobile-menu-overlay\"[\s\S]*?</div>",
                "\n" + mobile.rstrip() + "\n",
                html,
                count=1,
                flags=re.I,
            )

    # Footer
    if "INJECT:FOOTER" in html:
        html = re.sub(
            r"<!-- INJECT:FOOTER -->[\s\S]*?<!-- /INJECT:FOOTER -->\n?",
            footer,
            html,
            count=1,
        )
    else:
        html = re.sub(
            r"\s*(?:<!-- Footer -->\s*)?<footer[\s\S]*?</footer>",
            "\n" + footer.rstrip() + "\n",
            html,
            count=1,
            flags=re.I,
        )

    return html


def main() -> None:
    for path in PAGE_FILES:
        # Skip generated privacy/404 until created; still process existing
        html = path.read_text(encoding="utf-8")
        updated = inject_page(html)
        path.write_text(updated, encoding="utf-8")
        print("injected", path.name)


if __name__ == "__main__":
    main()
