# -*- coding: utf-8 -*-
"""Tag remaining untagged / split-line chrome strings with data-i18n."""
from __future__ import annotations

import json
import re
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EN = json.loads((ROOT / "assets" / "i18n" / "en.json").read_text(encoding="utf-8"))

PREFERRED = {
    "Home": "nav.home",
    "Portfolio": "nav.portfolio",
    "About": "nav.about",
    "Services": "nav.services",
    "Contact": "nav.contact",
    "View Services": "common.cta.viewServices",
    "About Impex": "common.cta.aboutImpex",
    "See all services": "common.cta.seeAllServices",
    "Create With Us": "common.cta.createWithUs",
    "See all Portfolio": "common.cta.seeAllPortfolio",
    "Get a Quote": "common.getAQuote",
    "View scope": "common.viewScope",
    "Contact for rates": "common.pricing.contactForRates",
    "Scope": "common.pricing.scope",
    "Pricing": "common.pricing.pricing",
    "Want to talk to us?": "footer.wantToTalk",
    "Visit Us": "footer.visitUs",
    "Menu": "footer.menu",
    "All Services": "nav.allServices",
    "Submit Request": "common.cta.submitRequest",
    "Get in touch": "common.cta.getInTouch",
    "Open in Google Maps": "common.cta.openInGoogleMaps",
    "Back to services": "common.cta.backToServices",
    "Contact Impex": "common.cta.contactImpex",
}


def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{prefix}.{k}" if prefix else k
            out.update(flatten(v, p))
    elif isinstance(obj, str):
        out[prefix] = obj
    return out


FLAT = flatten(EN)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", unescape(s)).strip()


def resolve_key(text: str) -> str | None:
    if text in PREFERRED:
        return PREFERRED[text]
    matches = [k for k, v in FLAT.items() if norm(v) == text]
    if not matches:
        return None
    for pref in (
        "nav.",
        "footer.",
        "common.cta.",
        "common.pricing.",
        "common.get",
        "services.",
        "common.",
    ):
        for k in matches:
            if k.startswith(pref):
                return k
    for k in matches:
        if not k.startswith(("meta.", "alt.", "iframe.")):
            return k
    return matches[0]


def process(path: Path) -> None:
    html = path.read_text(encoding="utf-8")
    orig = html

    # Normal simple elements (possibly with whitespace inside)
    pat = re.compile(
        r"(<(?P<tag>a|span|p|h[1-6]|button|label)\b(?P<attrs>(?:(?!>).)*)>)"
        r"(?P<ws1>\s*)(?P<text>[^<]+?)(?P<ws2>\s*)(</(?P=tag)\s*>)",
        re.S | re.I,
    )

    def repl(m: re.Match) -> str:
        attrs = m.group("attrs")
        if "data-i18n" in attrs:
            return m.group(0)
        text = norm(m.group("text"))
        if len(text) < 2:
            return m.group(0)
        if "@" in text or text.startswith("+91") or "impexservices" in text.lower():
            return m.group(0)
        key = resolve_key(text)
        if not key or key.startswith(("meta.", "alt.", "iframe.")):
            return m.group(0)
        # Avoid remapping section markers only
        open_tag = f'<{m.group("tag")}{attrs} data-i18n="{key}">'
        return open_tag + m.group("ws1") + m.group("text") + m.group("ws2") + f'</{m.group("tag")}>'

    html = pat.sub(repl, html)

    # Broken closing tags: </a\n        >
    labels = "|".join(re.escape(k) for k in sorted(PREFERRED.keys(), key=len, reverse=True))
    pat2 = re.compile(
        rf"(<(?P<tag>a|span)\b(?P<attrs>(?:(?!>).)*)>)(?P<ws1>\s*)(?P<text>{labels})(?P<ws2>\s*)(</(?P=tag)\s*\n\s*>)",
        re.S,
    )

    def repl2(m: re.Match) -> str:
        attrs = m.group("attrs")
        if "data-i18n" in attrs:
            return m.group(0)
        text = m.group("text").strip()
        key = PREFERRED.get(text)
        if not key:
            return m.group(0)
        return (
            f'<{m.group("tag")}{attrs} data-i18n="{key}">'
            f'{m.group("ws1")}{m.group("text")}{m.group("ws2")}'
            f'</{m.group("tag")}>'
        )

    html = pat2.sub(repl2, html)

    # Footer headings Contact / Services after preferred nav remap
    def footer_fix(m: re.Match) -> str:
        block = m.group(0)
        block = re.sub(
            r'(<span\b[^>]*text-gray-500[^>]*)\sdata-i18n="nav\.services"([^>]*>\s*Services\s*</span>)',
            r'\1 data-i18n="footer.servicesHeading"\2',
            block,
            count=1,
        )
        block = re.sub(
            r'(<span\b[^>]*text-gray-500[^>]*)\sdata-i18n="nav\.contact"([^>]*>\s*Contact\s*</span>)',
            r'\1 data-i18n="footer.contactHeading"\2',
            block,
            count=1,
        )
        return block

    html = re.sub(r"<footer\b[\s\S]*?</footer>", footer_fix, html, flags=re.I)

    if html != orig:
        path.write_text(html, encoding="utf-8", newline="\n")
        print(f"updated {path.name}")
    else:
        print(f"same    {path.name}")


def main():
    for f in sorted(ROOT.glob("*.html")):
        process(f)


if __name__ == "__main__":
    main()
