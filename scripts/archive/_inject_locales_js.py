# -*- coding: utf-8 -*-
from pathlib import Path

root = Path(__file__).resolve().parent
old = '<script src="assets/js/i18n.js"></script>'
new = (
    '<script src="assets/i18n/locales.js"></script>\n'
    '    <script src="assets/js/i18n.js"></script>'
)
for p in sorted(root.glob("*.html")):
    t = p.read_text(encoding="utf-8")
    if "assets/i18n/locales.js" in t:
        print("skip", p.name)
        continue
    if old not in t:
        print("missing i18n.js", p.name)
        continue
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok", p.name)
