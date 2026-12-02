from pathlib import Path
import re

root = Path(__file__).resolve().parent
keys = [
    "index.aboutSection.labelLeft",
    "index.servicesSection.label",
    "common.pricing.pricingSection",
    "about.process.sectionLabel",
    "about.capabilities.sectionLabel",
    "about.whyPartner.sectionLabel",
    "about.channelPartnersSectionLabel",
    "contact.sectionLabel",
    "contact.faq.sectionLabel",
    "servicesPage.heroLabels.capabilities",
    "servicesPage.gridSectionLabel",
    "servicesPage.rates.sectionLabel",
    "portfolio.heroLabels.formats",
    "portfolio.partners.labels.partners",
]

changed = []
for path in root.glob("*.html"):
    text = path.read_text(encoding="utf-8")
    original = text

    # About hero uses nav.about — only enlarge that section label wrapper
    if path.name == "about.html":
        text = text.replace(
            'class="flex justify-between items-start text-[10px]  font-semibold uppercase tracking-widest text-gray-500 fade-up"',
            'class="flex justify-between items-start text-lg font-semibold uppercase tracking-widest text-gray-500 fade-up"',
            1,
        )

    for key in keys:
        pattern = re.compile(
            r'(class="[^"]*text-\[10px\][^"]*")([^>]*>\s*(?:<[^>]+>\s*)*<span[^>]*data-i18n="'
            + re.escape(key)
            + r'")',
            re.DOTALL,
        )

        def repl(m, _key=key):
            return m.group(1).replace("text-[10px]", "text-lg") + m.group(2)

        text, n = pattern.subn(repl, text, count=1)
        if n:
            changed.append(f"{path.name}:{key}")

    if text != original:
        path.write_text(text, encoding="utf-8")
        print("updated", path.name)
    else:
        print("no change", path.name)

print("---")
print("changed:", len(changed))
for c in changed:
    print(" ", c)
