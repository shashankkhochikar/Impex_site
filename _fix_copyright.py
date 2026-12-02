# -*- coding: utf-8 -*-
"""Normalize footer copyright paragraphs to use data-i18n."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Match common copyright paragraph variants
PATTERNS = [
    (
        re.compile(
            r"<p>\s*(?:&copy;|©)\s*2026\s*<strong[^>]*>Impex Multiservices</strong>\s*All Rights Reserved\.\s*</p>",
            re.I,
        ),
        '<p data-i18n="footer.copyrightIndex">&copy; 2026 Impex Multiservices All Rights Reserved.</p>',
    ),
    (
        re.compile(
            r"<p>\s*Copyright\s*(?:&copy;|©)\s*2026\s*(?:<strong[^>]*>)?Impex Multiservices(?:</strong>)?\s*All Rights Reserved\.\s*</p>",
            re.I,
        ),
        '<p data-i18n="footer.copyrightAbout">Copyright © 2026 Impex Multiservices All Rights Reserved.</p>',
    ),
    (
        re.compile(
            r"<p[^>]*>\s*(?:&copy;|©)\s*2026\s*Impex Multiservices\s*All Rights Reserved\.\s*</p>",
            re.I,
        ),
        '<p data-i18n="footer.copyrightIndex">&copy; 2026 Impex Multiservices All Rights Reserved.</p>',
    ),
]

for path in sorted(ROOT.glob("*.html")):
    html = path.read_text(encoding="utf-8")
    orig = html
    for pat, repl in PATTERNS:
        html = pat.sub(repl, html)
    if html != orig:
        path.write_text(html, encoding="utf-8", newline="\n")
        print("fixed", path.name)
    else:
        print("skip ", path.name)
