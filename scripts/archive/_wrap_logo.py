from pathlib import Path
import re

ROOT = Path(r"d:\PersonalWorkspace\Impex_site")
PAGES = list(ROOT.glob("*.html"))

# Match header logo img (with or without site-logo / size variants)
IMG_RE = re.compile(
    r'<img src="assets/images/company/impex-logo\.png" alt="Impex Multiservices" class="(?:site-logo )?(?:h-12 md:h-14|h-10 md:h-12) w-auto object-contain"\s*/>'
)

REPLACEMENT = (
    '<span class="site-logo-wrap">'
    '<img src="assets/images/company/impex-logo.png" alt="Impex Multiservices" '
    'class="h-10 md:h-12 w-auto object-contain" />'
    "</span>"
)

for path in PAGES:
    text = path.read_text(encoding="utf-8")
    # Only replace the first occurrence (header); footer uses h-14 md:h-16
    new_text, n = IMG_RE.subn(REPLACEMENT, text, count=1)
    if n == 0:
        # try multiline / different spacing
        alt = re.compile(
            r'<img\s+src="assets/images/company/impex-logo\.png"\s+alt="Impex Multiservices"\s+class="(?:site-logo )?(?:h-12 md:h-14|h-10 md:h-12) w-auto object-contain"\s*/>',
            re.MULTILINE,
        )
        new_text, n = alt.subn(REPLACEMENT, text, count=1)
    if n:
        path.write_text(new_text, encoding="utf-8")
        print(f"updated {path.name}")
    else:
        print(f"MISS {path.name}")
