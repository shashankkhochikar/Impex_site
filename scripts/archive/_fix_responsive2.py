from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")
PAGES = [
    "index.html",
    "about.html",
    "portfolio.html",
    "services.html",
    "contact.html",
    "tv-advertising.html",
    "digital-marketing.html",
    "branding.html",
    "printing.html",
    "consulting.html",
    "software-development.html",
]

# portfolio meta
p = ROOT / "portfolio.html"
t = p.read_text(encoding="utf-8")
t2 = t.replace(
    'class="flex justify-between items-center"',
    'class="flex flex-col gap-2 sm:flex-row sm:justify-between sm:items-center"',
)
p.write_text(t2, encoding="utf-8")
print("portfolio meta", t != t2)

# index hero + email
p = ROOT / "index.html"
t = p.read_text(encoding="utf-8")
t2 = t.replace(
    'class="text-4xl md:text-5xl lg:text-6xl font-medium uppercase tracking-tight leading-[1.1] text-reveal text-balance"',
    'class="break-words text-4xl md:text-5xl lg:text-6xl font-medium uppercase tracking-tight leading-[1.1] text-reveal text-balance"',
)
t2 = re.sub(
    r'(href="mailto:info@impexservices\.co\.in"\s*\n\s*class=")(text-2xl md:text-3xl font-medium)',
    r"\1site-footer-email text-xl sm:text-2xl md:text-3xl font-medium",
    t2,
    count=1,
)
p.write_text(t2, encoding="utf-8")
print("index patched")

# about email
p = ROOT / "about.html"
t = p.read_text(encoding="utf-8")
t2 = re.sub(
    r'(href="mailto:info@impexservices\.co\.in"\s*\n\s*class=")(text-2xl md:text-3xl font-medium)',
    r"\1site-footer-email text-xl sm:text-2xl md:text-3xl font-medium",
    t,
    count=1,
)
p.write_text(t2, encoding="utf-8")
print("about email", t != t2)

# bump static mobile menu links
old = 'class="text-[11px] font-semibold uppercase tracking-widest hover:text-gray-400 transition-colors"'
new = 'class="text-xs font-semibold uppercase tracking-widest hover:text-gray-400 transition-colors py-1"'
for name in PAGES:
    path = ROOT / name
    html = path.read_text(encoding="utf-8")
    html2 = html.replace(old, new)
    path.write_text(html2, encoding="utf-8")
    print(name, "menu", html != html2)
