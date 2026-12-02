from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")
pages = {
    "tv-advertising.html": "TV Advertising",
    "digital-marketing.html": "Digital Marketing",
    "branding.html": "Branding",
    "printing.html": "Printing",
    "consulting.html": "Consulting",
}
pat = re.compile(
    r'<div class="flex gap-4 text-\[10px\] font-semibold uppercase tracking-widest text-gray-500 fade-up">\s*'
    r'<a href="services\.html"[^>]*>Services</a><span>/</span><span>[^<]+</span>\s*</div>',
    re.S,
)
for name, label in pages.items():
    p = ROOT / name
    html = p.read_text(encoding="utf-8")
    crumb = f"""<nav class="site-breadcrumb fade-up" aria-label="Breadcrumb">
                        <a href="index.html">Home</a>
                        <span aria-hidden="true">/</span>
                        <a href="services.html">Services</a>
                        <span aria-hidden="true">/</span>
                        <span aria-current="page">{label}</span>
                    </nav>"""
    new, n = pat.subn(crumb, html, count=1)
    if n:
        p.write_text(new, encoding="utf-8", newline="\n")
        print("crumb OK", name)
    else:
        print("crumb MISS", name)

cp = ROOT / "contact.html"
ch = cp.read_text(encoding="utf-8")
if 'aria-label="Breadcrumb"' not in ch:
    old = """                    <div class="lg:w-1/2 flex flex-col gap-12">
                        <div class="flex gap-4 text-[10px] font-semibold uppercase tracking-widest text-gray-500 fade-up">
                            <span>(04)</span><span>(Contact)</span>
                        </div>"""
    new = """                    <div class="lg:w-1/2 flex flex-col gap-12">
                        <nav class="site-breadcrumb fade-up" aria-label="Breadcrumb">
                            <a href="index.html">Home</a>
                            <span aria-hidden="true">/</span>
                            <span aria-current="page">Contact</span>
                        </nav>
                        <div class="flex gap-4 text-[10px] font-semibold uppercase tracking-widest text-gray-500 fade-up">
                            <span>(04)</span><span>(Contact)</span>
                        </div>"""
    if old in ch:
        cp.write_text(ch.replace(old, new, 1), encoding="utf-8", newline="\n")
        print("crumb OK contact.html")
    else:
        print("crumb MISS contact.html")
else:
    print("crumb already contact.html")
