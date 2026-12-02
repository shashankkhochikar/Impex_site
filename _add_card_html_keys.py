# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(__file__).resolve().parent / "assets" / "i18n"
for name in ("en.json", "mr.json"):
    p = root / name
    d = json.loads(p.read_text(encoding="utf-8"))
    cards = d["index"]["portfolioSection"]["cards"]
    for key, val in cards.items():
        val["html"] = f"{val['line1']}<br />{val['line2']}"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(name, cards["videoAd"]["html"])
