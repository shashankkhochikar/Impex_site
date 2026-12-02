from pathlib import Path

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")
SOFT_LINK = '<a href="software-development.html" class="hover:opacity-50 transition-opacity">Software Development</a>'
FOOTER_NEEDLE = '<a href="consulting.html" class="hover:opacity-50 transition-opacity">Consulting</a>'
FOOTER_INSERT = (
    FOOTER_NEEDLE
    + "\n                            "
    + SOFT_LINK
)

for path in sorted(ROOT.glob("*.html")):
    html = path.read_text(encoding="utf-8")
    original = html
    name = path.name

    # Footer Services column: add after Consulting if missing
    if "software-development.html" not in html or SOFT_LINK not in html:
        # Prefer Services footer nav (appears after consulting in services column)
        if FOOTER_NEEDLE in html and "software-development.html" not in html.split("Services")[-1][:600] if "Services" in html else True:
            # Insert only in footer services blocks: after consulting link that is inside services nav
            # Safer: replace first N consulting footer occurrences that aren't followed by software
            parts = []
            remaining = html
            replaced = 0
            while FOOTER_NEEDLE in remaining:
                idx = remaining.index(FOOTER_NEEDLE)
                after = remaining[idx + len(FOOTER_NEEDLE) : idx + len(FOOTER_NEEDLE) + 120]
                if "software-development.html" not in after:
                    parts.append(remaining[:idx])
                    parts.append(FOOTER_INSERT)
                    remaining = remaining[idx + len(FOOTER_NEEDLE) :]
                    replaced += 1
                else:
                    parts.append(remaining[: idx + len(FOOTER_NEEDLE)])
                    remaining = remaining[idx + len(FOOTER_NEEDLE) :]
            parts.append(remaining)
            if replaced:
                html = "".join(parts)

    if name == "portfolio.html" and 'href="software-development.html"' not in html.split("Also available")[-1][:800]:
        html = html.replace(
            '<a href="consulting.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Consulting</a>',
            '<a href="consulting.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Consulting</a>\n                        <a href="software-development.html" class="border-b border-brand-dark pb-1 hover:opacity-50 transition-opacity">Software Development</a>',
            1,
        )

    if name == "contact.html" and 'value="software"' not in html and 'value="software-development"' not in html:
        html = html.replace(
            '<option value="consulting" class="bg-brand-dark">Consulting</option>',
            '<option value="consulting" class="bg-brand-dark">Consulting</option>\n                                    <option value="software-development" class="bg-brand-dark">Software Development</option>',
            1,
        )

    if html != original:
        path.write_text(html, encoding="utf-8", newline="\n")
        print("OK", name)
    else:
        print("--", name)
