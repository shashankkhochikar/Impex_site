"""Polish impex-logo.png: transparent matte, light tagline, slight color lift."""
from pathlib import Path
from PIL import Image, ImageEnhance

SRC = Path(r"d:\PersonalWorkspace\Impex_site\assets\images\company\impex-logo-source.png")
OUT = Path(r"d:\PersonalWorkspace\Impex_site\assets\images\company\impex-logo.png")
FALLBACK = Path(
    r"C:\Users\Shashank Khochikar\.cursor\projects\d-PersonalWorkspace-Impex-site\assets\ImpexlogoSlog__1__-_Copy-b203a4db-7b23-4dd4-99e0-8cf57d151477.png"
)

src = SRC if SRC.exists() else FALLBACK
im = Image.open(src).convert("RGBA")
w, h = im.size
pix = im.load()

# Known slogan band from prior pixel scan of source
slogan_y0, slogan_y1 = int(h * 0.70), int(h * 0.86)
slogan_x0, slogan_x1 = int(w * 0.34), int(w * 0.96)

kept = 0
for y in range(h):
    for x in range(w):
        r, g, b, a = pix[x, y]
        if a < 10:
            pix[x, y] = (0, 0, 0, 0)
            continue

        near_black = r <= 14 and g <= 12 and b <= 22 and (r + g + b) <= 36
        in_slogan = slogan_x0 <= x <= slogan_x1 and slogan_y0 <= y <= slogan_y1

        if near_black and in_slogan and a >= 20:
            alpha_n = a / 255.0
            nr = int(210 + 28 * alpha_n)
            ng = int(214 + 28 * alpha_n)
            nb = int(228 + 22 * alpha_n)
            pix[x, y] = (min(255, nr), min(255, ng), min(255, nb), max(220, a))
            kept += 1
        elif near_black:
            pix[x, y] = (0, 0, 0, 0)
        elif a < 255 and r < 40 and g < 35 and b < 40:
            # soft dark anti-alias fringe around mark → transparent
            pix[x, y] = (0, 0, 0, 0)

print("slogan pixels", kept)

bbox = im.getbbox()
if bbox:
    pad = 10
    l, t, r, b = bbox
    im = im.crop((max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, b + pad)))

rgb = im.convert("RGB")
rgb = ImageEnhance.Contrast(rgb).enhance(1.07)
rgb = ImageEnhance.Brightness(rgb).enhance(1.05)
rgb = ImageEnhance.Color(rgb).enhance(1.06)
out = Image.merge("RGBA", (*rgb.split(), im.split()[-1]))
out.save(OUT, optimize=True)
print("saved", OUT, out.size)
