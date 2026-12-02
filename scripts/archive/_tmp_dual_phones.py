from pathlib import Path
import re

root = Path(r"d:\PersonalWorkspace\Impex_site")

PRIMARY_DISPLAY = "+91 95030 08804"
SECONDARY_DISPLAY = "+91 98229 12267"
PRIMARY_TEL = "tel:+919503008804"
SECONDARY_TEL = "tel:+919822912267"

# --- contact.html Call Us block ---
contact = root / "contact.html"
text = contact.read_text(encoding="utf-8")
text = text.replace(
    f'<a href="tel:+919822912267" class="text-xl font-medium hover:text-gray-300 transition-colors" data-i18n="footer.phone">+91 98229 12267</a>',
    f'''<div class="flex flex-col gap-2">
                                <a href="{PRIMARY_TEL}" class="text-xl font-medium hover:text-gray-300 transition-colors" data-i18n="footer.phone">{PRIMARY_DISPLAY}</a>
                                <a href="{SECONDARY_TEL}" class="text-xl font-medium hover:text-gray-300 transition-colors" data-i18n="footer.phoneSecondary">{SECONDARY_DISPLAY}</a>
                            </div>''',
)
text = text.replace(
    "call +91 98229 12267 if you need to move quickly.",
    "call +91 95030 08804 or +91 98229 12267 if you need to move quickly.",
)
contact.write_text(text, encoding="utf-8", newline="\n")
print("contact Call Us + FAQ")

# --- index.html footer phone row ---
index = root / "index.html"
text = index.read_text(encoding="utf-8")
old_index_phone = re.compile(
    r'<a\s*\n\s*href="tel:\+919822912267"\s*\n\s*aria-label="Phone"\s*\n\s*class="flex items-center gap-3 hover:opacity-50 transition-all group"\s*\n\s*data-i18n-aria="aria\.phone">[\s\S]*?<span class="text-sm font-medium" data-i18n="footer\.phone">\+91 98229 12267</span>\s*\n\s*</a>',
    re.M,
)
new_index_phone = f'''<div class="flex items-start gap-3">
                  <span
                    class="w-8 h-8 flex items-center justify-center border border-brand-dark/20 rounded-full shrink-0 mt-0.5"
                  >
                    <svg
                      class="w-3.5 h-3.5"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="1.5"
                      viewBox="0 0 24 24"
                    >
                      <path
                        stroke-linecap="round"
                        stroke-linejoin="round"
                        d="M2.25 6.75c0 8.284 6.716 15 15 15h2.25a2.25 2.25 0 002.25-2.25v-1.372c0-.516-.351-.966-.852-1.091l-4.423-1.106c-.44-.11-.902.055-1.173.417l-.97 1.293c-.282.376-.769.542-1.21.38a12.035 12.035 0 01-7.143-7.143c-.162-.441.004-.928.38-1.21l1.293-.97c.363-.271.527-.734.417-1.173L6.963 3.102a1.125 1.125 0 00-1.091-.852H4.5A2.25 2.25 0 002.25 4.5v2.25z"
                      />
                    </svg>
                  </span>
                  <div class="flex flex-col gap-1">
                    <a href="{PRIMARY_TEL}" class="text-sm font-medium hover:opacity-50 transition-opacity" data-i18n="footer.phone">{PRIMARY_DISPLAY}</a>
                    <a href="{SECONDARY_TEL}" class="text-sm font-medium hover:opacity-50 transition-opacity" data-i18n="footer.phoneSecondary">{SECONDARY_DISPLAY}</a>
                  </div>
                </div>'''
text2, n = old_index_phone.subn(new_index_phone, text, count=1)
if n != 1:
    raise SystemExit(f"index phone replace failed: {n}")
index.write_text(text2, encoding="utf-8", newline="\n")
print("index footer")

# --- about.html ---
about = root / "about.html"
text = about.read_text(encoding="utf-8")
old_about = re.compile(
    r'<a\s*\n\s*href="tel:\+919822912267"\s*\n\s*class="hover:opacity-50 transition-opacity"\s*\n\s*>\+91 98229 12267</a\s*>',
    re.M,
)
new_about = f'''<a
                  href="{PRIMARY_TEL}"
                  class="hover:opacity-50 transition-opacity"
                  data-i18n="footer.phone"
                  >{PRIMARY_DISPLAY}</a
                >
                <a
                  href="{SECONDARY_TEL}"
                  class="hover:opacity-50 transition-opacity"
                  data-i18n="footer.phoneSecondary"
                  >{SECONDARY_DISPLAY}</a
                >'''
text2, n = old_about.subn(new_about, text, count=1)
if n != 1:
    raise SystemExit(f"about phone replace failed: {n}")
about.write_text(text2, encoding="utf-8", newline="\n")
print("about")

# --- portfolio.html visible phone ---
portfolio = root / "portfolio.html"
text = portfolio.read_text(encoding="utf-8")
text = text.replace(
    '<a href="tel:+919822912267" class="text-lg md:text-xl font-medium hover:underline underline-offset-4 transition-all mt-2" data-i18n="footer.phone">+91 98229 12267</a>',
    f'''<div class="flex flex-col gap-1 mt-2">
                        <a href="{PRIMARY_TEL}" class="text-lg md:text-xl font-medium hover:underline underline-offset-4 transition-all" data-i18n="footer.phone">{PRIMARY_DISPLAY}</a>
                        <a href="{SECONDARY_TEL}" class="text-lg md:text-xl font-medium hover:underline underline-offset-4 transition-all" data-i18n="footer.phoneSecondary">{SECONDARY_DISPLAY}</a>
                        </div>''',
)
portfolio.write_text(text, encoding="utf-8", newline="\n")
print("portfolio visible")

# --- Footer Call us icon blocks (shared pattern) ---
# Match compact single-line style used on most service pages
FOOTER_CALL_OLD = re.compile(
    r'<a href="tel:\+919822912267" aria-label="Phone" class="flex items-center gap-3 hover:opacity-50 transition-all group" data-i18n-aria="aria\.phone">\s*'
    r'<span class="w-8 h-8 flex items-center justify-center border border-brand-dark/20 rounded-full group-hover:bg-brand-dark group-hover:text-brand-light transition-all">\s*'
    r'<svg class="w-3\.5 h-3\.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M22 16\.92v3a2 2 0 0 1-2\.18 2 19\.79 19\.79 0 0 1-8\.63-3\.07 19\.5 19\.5 0 0 1-6-6 19\.79 19\.79 0 0 1-3\.07-8\.67A2 2 0 0 1 4\.11 2h3a2 2 0 0 1 2 1\.72c\.127\.96\.361 1\.903\.7 2\.81a2 2 0 0 1-\.45 2\.11L8\.09 9\.91a16 16 0 0 0 6 6l1\.27-1\.27a2 2 0 0 1 2\.11-\.45c\.907\.339 1\.85\.573 2\.81\.7A2 2 0 0 1 22 16\.92z"/></svg>\s*'
    r'</span>\s*'
    r'<span class="text-sm font-medium" data-i18n="footer\.callUs">Call us</span>\s*'
    r'</a>',
    re.M,
)

FOOTER_CALL_NEW = f'''<div class="flex items-start gap-3">
                                <span class="w-8 h-8 flex items-center justify-center border border-brand-dark/20 rounded-full shrink-0 mt-0.5">
                                    <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
                                </span>
                                <div class="flex flex-col gap-1">
                                    <a href="{PRIMARY_TEL}" class="text-sm font-medium hover:opacity-50 transition-opacity" data-i18n="footer.phone">{PRIMARY_DISPLAY}</a>
                                    <a href="{SECONDARY_TEL}" class="text-sm font-medium hover:opacity-50 transition-opacity" data-i18n="footer.phoneSecondary">{SECONDARY_DISPLAY}</a>
                                </div>
                            </div>'''

pages = [
    "tv-advertising.html",
    "digital-marketing.html",
    "branding.html",
    "printing.html",
    "consulting.html",
    "software-development.html",
    "services.html",
    "contact.html",
    "portfolio.html",
]

for name in pages:
    p = root / name
    raw = p.read_text(encoding="utf-8")
    raw2, n = FOOTER_CALL_OLD.subn(FOOTER_CALL_NEW, raw, count=1)
    if n != 1:
        print(f"WARN footer call pattern miss on {name}: {n}")
        # fallback: any remaining single tel to old number for Call us
        if 'tel:+919822912267' in raw2:
            print(f"  still has old tel in {name}")
    else:
        print(f"footer dual phones: {name}")
    p.write_text(raw2, encoding="utf-8", newline="\n")

print("done html")
