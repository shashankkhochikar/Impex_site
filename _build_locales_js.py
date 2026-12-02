# -*- coding: utf-8 -*-
"""Build assets/i18n/locales.js from en.json + mr.json for sync loading."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent / "assets" / "i18n"
en = json.loads((root / "en.json").read_text(encoding="utf-8"))
mr = json.loads((root / "mr.json").read_text(encoding="utf-8"))
out = root / "locales.js"
payload = {"en": en, "mr": mr}
js = (
    "/* Auto-generated — do not edit by hand; rebuild via _build_locales_js.py */\n"
    "window.IMPEX_I18N = "
    + json.dumps(payload, ensure_ascii=False)
    + ";\n"
)
out.write_text(js, encoding="utf-8")
print(f"Wrote {out} ({out.stat().st_size} bytes)")
