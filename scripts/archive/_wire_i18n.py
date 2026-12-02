# -*- coding: utf-8 -*-
"""Wire EN/MR i18n: fonts, FOUC boot, lang toggle, data-i18n attrs, i18n.js."""
from __future__ import annotations

import html as html_lib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EN = json.loads((ROOT / "assets" / "i18n" / "en.json").read_text(encoding="utf-8"))

PAGES = {
    "index.html": "index",
    "about.html": "about",
    "contact.html": "contact",
    "services.html": "services",
    "portfolio.html": "portfolio",
    "tv-advertising.html": "tvAdvertising",
    "branding.html": "branding",
    "digital-marketing.html": "digitalMarketing",
    "printing.html": "printing",
    "consulting.html": "consulting",
    "software-development.html": "softwareDevelopment",
}

META_TITLE_KEY = {
    "index": "meta.index",
    "about": "meta.about",
    "contact": "meta.contact",
    "services": "meta.services",
    "portfolio": "meta.portfolio",
    "tvAdvertising": "meta.tvAdvertising",
    "branding": "meta.branding",
    "digitalMarketing": "meta.digitalMarketing",
    "printing": "meta.printing",
    "consulting": "meta.consulting",
    "softwareDevelopment": "meta.softwareDevelopment",
}

LANG_TOGGLE = """
        <div class="lang-toggle" data-lang-toggle role="group" aria-label="Language" tabindex="0">
          <span class="lang-toggle__thumb" data-lang="en" aria-hidden="true"></span>
          <button type="button" class="lang-toggle__option is-active" data-lang-option="en" aria-pressed="true">English</button>
          <button type="button" class="lang-toggle__option" data-lang-option="mr" aria-pressed="false">मराठी</button>
        </div>""".rstrip()

BOOT_SCRIPT = """
    <script>
      (function () {
        try {
          var lang = localStorage.getItem("impex-lang");
          if (lang !== "en" && lang !== "mr") lang = "en";
          document.documentElement.lang = lang;
          document.documentElement.setAttribute("data-lang", lang);
          document.documentElement.classList.add(lang === "mr" ? "lang-mr" : "lang-en");
          if (lang === "mr") document.documentElement.classList.add("i18n-pending");
        } catch (e) {}
      })();
    </script>""".rstrip()

FONT_LINK = (
    'href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700'
    '&family=Noto+Sans+Devanagari:wght@400;500;600;700&display=swap"'
)

LIVE_REGION = (
    '    <div id="i18n-live" class="sr-only" aria-live="polite"></div>\n'
)


def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{prefix}.{k}" if prefix else k
            out.update(flatten(v, p))
    else:
        if isinstance(obj, str):
            out[prefix] = obj
    return out


FLAT = flatten(EN)


def norm(s: str) -> str:
    s = html_lib.unescape(s)
    s = s.replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s


# Prefer longer strings first so partial matches don't steal
def build_lookup(page_key: str) -> list[tuple[str, str]]:
    """Return list of (normalized_text, i18n_key) for page + shared chrome."""
    items: dict[str, str] = {}

    def add_prefix(prefix: str):
        for k, v in FLAT.items():
            if k == prefix or k.startswith(prefix + "."):
                n = norm(v)
                if len(n) < 2:
                    continue
                # Prefer more specific / longer keys when colliding
                if n not in items or len(k) > len(items[n]):
                    items[n] = k

    # Shared
    for p in (
        "nav",
        "services",
        "footer",
        "aria",
        "common",
        "alt",
        "iframe",
        "script",
        "meta",
    ):
        add_prefix(p)
    add_prefix(page_key)

    # Sort by length descending
    pairs = [(text, key) for text, key in items.items()]
    pairs.sort(key=lambda x: len(x[0]), reverse=True)
    return pairs


TAG_SKIP = {
    "script",
    "style",
    "svg",
    "path",
    "noscript",
    "code",
    "pre",
}


def add_attr_to_open_tag(tag_html: str, attr: str, value: str) -> str:
    """Insert attribute into an opening tag string if missing."""
    if re.search(rf'\b{re.escape(attr)}\s*=', tag_html, re.I):
        return tag_html
    # Insert before final >
    if tag_html.endswith("/>"):
        return tag_html[:-2] + f' {attr}="{value}" />'
    return tag_html[:-1] + f' {attr}="{value}">'


def wire_text_nodes(html: str, lookup: list[tuple[str, str]]) -> str:
    """
    Find elements whose full text content (no nested element tags in the middle
    of the match span for simple cases) equals a dictionary value and attach data-i18n.
    Handles both pretty and compact HTML.
    """
    # Match simple elements: <tag ...>TEXT</tag> where TEXT has no tags
    pattern = re.compile(
        r"(<(?P<tag>[a-zA-Z][a-zA-Z0-9]*)\b(?P<attrs>[^>]*)>)(?P<text>[^<]+)(</(?P=tag)>)",
        re.S,
    )

    lookup_map = {t: k for t, k in lookup}

    def repl(m: re.Match) -> str:
        tag = m.group("tag").lower()
        if tag in TAG_SKIP:
            return m.group(0)
        attrs = m.group("attrs")
        text_raw = m.group("text")
        text = norm(text_raw)
        if not text or text not in lookup_map:
            return m.group(0)
        key = lookup_map[text]

        # Choose attribute type
        if tag == "img":
            return m.group(0)  # handled separately
        if "data-i18n" in attrs or "data-i18n-html" in attrs:
            return m.group(0)

        # Keep original text (English source of truth); only add attr
        open_tag = f"<{m.group('tag')}{attrs}>"
        # aria-label on this element?
        if re.search(r'\baria-label\s*=', attrs, re.I) and key.startswith("aria."):
            open_tag = add_attr_to_open_tag(open_tag, "data-i18n-aria", key)
            return open_tag + text_raw + f"</{m.group('tag')}>"

        open_tag = add_attr_to_open_tag(open_tag, "data-i18n", key)
        return open_tag + text_raw + f"</{m.group('tag')}>"

    return pattern.sub(repl, html)


def wire_alts(html: str, lookup: list[tuple[str, str]]) -> str:
    lookup_map = {t: k for t, k in lookup if k.startswith("alt.") or k.startswith("aria.")}

    def repl(m: re.Match) -> str:
        tag = m.group(0)
        if "data-i18n-alt" in tag:
            return tag
        alt_m = re.search(r'\balt\s*=\s*"([^"]*)"', tag)
        if not alt_m:
            return tag
        alt = norm(alt_m.group(1))
        if not alt or alt not in lookup_map:
            # try aria
            return tag
        key = lookup_map[alt]
        attr = "data-i18n-alt" if key.startswith("alt.") else "data-i18n-aria"
        return add_attr_to_open_tag(tag if tag.endswith(">") else tag, attr, key) if False else (
            tag[:-1] + f' {attr}="{key}">' if tag.endswith(">") and not tag.endswith("/>") else
            (tag[:-2] + f' {attr}="{key}" />' if tag.endswith("/>") else tag)
        )

    # Simpler: process img tags
    def img_repl(m: re.Match) -> str:
        tag = m.group(0)
        if "data-i18n-alt" in tag:
            return tag
        alt_m = re.search(r'\balt\s*=\s*"([^"]*)"', tag)
        if not alt_m:
            return tag
        alt = norm(html_lib.unescape(alt_m.group(1)))
        if not alt:
            return tag
        key = None
        for text, k in lookup:
            if k.startswith("alt.") and norm(text) == alt:
                key = k
                break
        if not key:
            return tag
        if tag.rstrip().endswith("/>"):
            return tag.rstrip()[:-2] + f' data-i18n-alt="{key}" />'
        if tag.endswith(">"):
            return tag[:-1] + f' data-i18n-alt="{key}">'
        return tag

    html = re.sub(r"<img\b[^>]*>", img_repl, html, flags=re.I)

    def aria_repl(m: re.Match) -> str:
        tag = m.group(0)
        if "data-i18n-aria" in tag:
            return tag
        am = re.search(r'\baria-label\s*=\s*"([^"]*)"', tag, re.I)
        if not am:
            return tag
        label = norm(html_lib.unescape(am.group(1)))
        key = None
        for text, k in lookup:
            if (k.startswith("aria.") or k.startswith("iframe.")) and norm(text) == label:
                key = k
                break
        # iframe title
        if not key:
            tm = re.search(r'\btitle\s*=\s*"([^"]*)"', tag, re.I)
            if tm:
                title = norm(html_lib.unescape(tm.group(1)))
                for text, k in lookup:
                    if k.startswith("iframe.") and norm(text) == title:
                        key = k
                        if tag.endswith(">"):
                            return tag[:-1] + f' data-i18n-title="{key}">'
        if not key:
            return tag
        if tag.endswith(">"):
            return tag[:-1] + f' data-i18n-aria="{key}">'
        return tag

    html = re.sub(r"<(?:a|nav|button|iframe)\b[^>]*>", aria_repl, html, flags=re.I)
    return html


def inject_fonts(html: str) -> str:
    # Expand Montserrat-only font link
    html = re.sub(
        r'href="https://fonts\.googleapis\.com/css2\?family=Montserrat:wght@400;500;600;700&display=swap"',
        FONT_LINK,
        html,
    )
    # Theme font stack
    html = html.replace(
        '--font-sans: "Montserrat", sans-serif;',
        '--font-sans: "Montserrat", "Noto Sans Devanagari", sans-serif;',
    )
    return html


def inject_boot(html: str) -> str:
    if "impex-lang" in html and "i18n-pending" in html:
        return html
    # After <head> or after charset meta
    if re.search(r"<head[^>]*>", html, re.I):
        html = re.sub(
            r"(<head[^>]*>)",
            r"\1\n" + BOOT_SCRIPT,
            html,
            count=1,
            flags=re.I,
        )
    return html


def inject_title_key(html: str, page_key: str) -> str:
    key = META_TITLE_KEY[page_key]
    html = re.sub(
        r"<title([^>]*)>",
        lambda m: m.group(0)
        if "data-i18n" in m.group(0)
        else f'<title{m.group(1)} data-i18n="{key}">',
        html,
        count=1,
        flags=re.I,
    )
    # software meta description
    if page_key == "softwareDevelopment":
        html = re.sub(
            r'(<meta\s+name="description"\s+content="[^"]*")(\s*/?>)',
            r'\1 data-i18n="meta.softwareDevelopmentDescription"\2',
            html,
            count=1,
            flags=re.I,
        )
    return html


def inject_toggle(html: str) -> str:
    if "data-lang-toggle" in html:
        return html

    # Pretty header: insert before Contact CTA or before mobile-menu-btn inside the right cluster
    # Pattern: <div class="flex items-center gap-4 z-[60]">
    def insert_in_cluster(m: re.Match) -> str:
        block = m.group(0)
        if "data-lang-toggle" in block:
            return block
        # Insert toggle as first child after opening div
        return block.replace(
            m.group(1),
            m.group(1) + "\n" + LANG_TOGGLE,
            1,
        )

    html2, n = re.subn(
        r'(<div class="flex items-center gap-4 z-\[60\]">)',
        lambda m: m.group(1) + "\n" + LANG_TOGGLE,
        html,
        count=1,
    )
    if n:
        return html2

    # Compact: <div class="flex items-center gap-4 z-[60]">
    html2, n = re.subn(
        r'(<div class="flex items-center gap-4 z-\[60\]">\s*)',
        lambda m: m.group(1) + LANG_TOGGLE + "\n            ",
        html,
        count=1,
    )
    return html2 if n else html


def inject_scripts(html: str) -> str:
    if 'src="assets/js/i18n.js"' in html or "src='assets/js/i18n.js'" in html:
        # ensure order before script.js
        pass
    else:
        html = html.replace(
            '<script src="assets/js/script.js"></script>',
            '<script src="assets/js/i18n.js"></script>\n    <script src="assets/js/script.js"></script>',
        )
    if 'id="i18n-live"' not in html:
        html = html.replace("<body", "<body", 1)
        # insert live region after body open
        html = re.sub(
            r"(<body\b[^>]*>)",
            r"\1\n" + LIVE_REGION,
            html,
            count=1,
            flags=re.I,
        )
    return html


def force_nav_footer_keys(html: str) -> str:
    """Ensure logo alts are keyed when the generic walker missed them."""

    def logo_repl(m: re.Match) -> str:
        tag = m.group(0)
        if "data-i18n-alt" in tag:
            return tag
        if 'alt="Impex Multiservices"' not in tag and "alt='Impex Multiservices'" not in tag:
            return tag
        if tag.rstrip().endswith("/>"):
            return tag.rstrip()[:-2] + ' data-i18n-alt="alt.impexMultiservices" />'
        return tag[:-1] + ' data-i18n-alt="alt.impexMultiservices">'

    return re.sub(r"<img\b[^>]*>", logo_repl, html, flags=re.I)


def process_file(path: Path, page_key: str) -> None:
    original = path.read_text(encoding="utf-8")
    html = original

    html = inject_boot(html)
    html = inject_fonts(html)
    html = inject_title_key(html, page_key)
    html = inject_toggle(html)
    html = inject_scripts(html)

    lookup = build_lookup(page_key)
    html = wire_text_nodes(html, lookup)
    html = wire_alts(html, lookup)
    html = force_nav_footer_keys(html)

    # Option elements in contact form
    if page_key == "contact":
        option_map = {
            "Select a Category": "contact.form.selectCategory",
            "TV Advertising": "contact.form.categoryTvAdvertising",
            "Digital Marketing": "contact.form.categoryDigitalMarketing",
            "Branding": "contact.form.categoryBranding",
            "Printing": "contact.form.categoryPrinting",
            "Consulting": "contact.form.categoryConsulting",
            "Software Development": "contact.form.categorySoftwareDevelopment",
            "Other": "contact.form.categoryOther",
        }

        def opt_repl(m: re.Match) -> str:
            open_t, text, close = m.group(1), m.group(2), m.group(3)
            key = option_map.get(norm(text))
            if not key or "data-i18n" in open_t:
                return m.group(0)
            open_t = add_attr_to_open_tag(open_t, "data-i18n", key)
            return open_t + text + close

        html = re.sub(
            r"(<option\b[^>]*>)([^<]*)(</option>)",
            opt_repl,
            html,
            flags=re.I,
        )

    if html != original:
        path.write_text(html, encoding="utf-8", newline="\n")
        print(f"OK  {path.name}")
    else:
        print(f"--  {path.name} (no change?)")


def main():
    for name, key in PAGES.items():
        process_file(ROOT / name, key)
    print("Done.")


if __name__ == "__main__":
    main()
