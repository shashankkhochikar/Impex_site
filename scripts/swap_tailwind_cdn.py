# -*- coding: utf-8 -*-
"""Replace Tailwind browser CDN + inline @theme with built assets/css/tailwind.css."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = '    <link rel="stylesheet" href="assets/css/tailwind.css" />\n'

CDN_BLOCK = re.compile(
    r'\s*<script src="https://unpkg.com/@tailwindcss/browser@4"></script>\s*'
    r'<style type="text/tailwindcss">[\s\S]*?</style>\s*',
    re.I,
)


def main() -> None:
    for path in sorted(ROOT.glob("*.html")):
        html = path.read_text(encoding="utf-8")
        if "assets/css/tailwind.css" in html and "@tailwindcss/browser" not in html:
            print("ok", path.name)
            continue
        new_html, n = CDN_BLOCK.subn("\n" + LINK, html, count=1)
        if n == 0:
            print("NO MATCH", path.name)
            continue
        path.write_text(new_html, encoding="utf-8")
        print("swapped", path.name)


if __name__ == "__main__":
    main()
