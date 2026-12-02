from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")

# Service detail pages: FAQ section labeled "FAQ"
SERVICE_FAQ = re.compile(
    r'\s*<section class="w-full px-6 py-16 md:py-24 bg-brand-dark border-t border-brand-border">\s*'
    r'<div class="max-w-4xl mx-auto flex flex-col gap-8">\s*'
    r'<div class="text-\[10px\] font-semibold uppercase tracking-widest text-gray-500 fade-up">FAQ</div>.*?'
    r'</div>\s*</div>\s*</section>',
    re.S,
)

# Index FAQ block
INDEX_FAQ = re.compile(
    r'\s*<!-- 06 FAQ Section \(NEW\) -->\s*'
    r'<section class="w-full px-6 py-20 md:py-32 border-t border-brand-border bg-brand-dark">.*?'
    r'</section>',
    re.S,
)

# Portfolio FAQ
PORTFOLIO_FAQ = re.compile(
    r'\s*<!-- FAQ Section -->\s*'
    r'<section class="w-full px-6 py-20 md:py-32 border-t border-brand-border bg-brand-dark">.*?'
    r'</section>',
    re.S,
)

files = [
    "tv-advertising.html",
    "digital-marketing.html",
    "branding.html",
    "printing.html",
    "consulting.html",
    "software-development.html",
]

for name in files:
    path = ROOT / name
    html = path.read_text(encoding="utf-8")
    new, n = SERVICE_FAQ.subn("\n", html, count=1)
    if n:
        path.write_text(new, encoding="utf-8", newline="\n")
        print("removed FAQ", name)
    else:
        print("MISS service FAQ", name)

# index
ip = ROOT / "index.html"
ih = ip.read_text(encoding="utf-8")
new, n = INDEX_FAQ.subn("\n", ih, count=1)
if n:
    ip.write_text(new, encoding="utf-8", newline="\n")
    print("removed FAQ index.html")
else:
    print("MISS index FAQ")

# portfolio
pp = ROOT / "portfolio.html"
ph = pp.read_text(encoding="utf-8")
new, n = PORTFOLIO_FAQ.subn("\n", ph, count=1)
if n:
    pp.write_text(new, encoding="utf-8", newline="\n")
    print("removed FAQ portfolio.html")
else:
    print("MISS portfolio FAQ")
