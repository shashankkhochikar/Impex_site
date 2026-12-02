# -*- coding: utf-8 -*-
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
en = json.loads((ROOT / "assets/i18n/en.json").read_text(encoding="utf-8"))
mr = json.loads((ROOT / "assets/i18n/mr.json").read_text(encoding="utf-8"))


def get(o, p):
    cur = o
    for part in p.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


attr_re = re.compile(r'data-i18n(?:-alt|-aria|-title|-html|-placeholder)?="([^"]+)"')

all_missing_en = []
all_missing_mr = []
for html_path in sorted(ROOT.glob("*.html")):
    html = html_path.read_text(encoding="utf-8")
    keys = attr_re.findall(html)
    missing_en = sorted({k for k in keys if get(en, k) is None})
    missing_mr = sorted({k for k in keys if get(mr, k) is None})
    print(
        f"{html_path.name:30} attrs={len(keys):4} unique={len(set(keys)):4} "
        f"miss_en={len(missing_en)} miss_mr={len(missing_mr)}"
    )
    all_missing_en.extend((html_path.name, k) for k in missing_en)
    all_missing_mr.extend((html_path.name, k) for k in missing_mr)

print("\nMissing EN:")
for item in all_missing_en[:30]:
    print(" ", item)
print("\nMissing MR:")
for item in all_missing_mr[:30]:
    print(" ", item)

print("\nSample MR nav:", mr["nav"])
print("viewServices:", get(mr, "common.cta.viewServices"))

# Check toggle + scripts present
for name in ("index.html", "contact.html", "about.html"):
    h = (ROOT / name).read_text(encoding="utf-8")
    ok = all(
        x in h
        for x in (
            "data-lang-toggle",
            "assets/js/i18n.js",
            "Noto+Sans+Devanagari",
            "i18n-pending",
            "i18n-live",
        )
    )
    print(f"infra {name}: {'OK' if ok else 'MISSING'}")
