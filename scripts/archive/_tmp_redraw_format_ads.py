from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import os

root = Path(r"d:\PersonalWorkspace\Impex_site\assets\images\impex")
PRIMARY = "+91 95030 08804"
SECONDARY = "+91 98229 12267"

font_candidates = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\tahomabd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
]
font_path = next((p for p in font_candidates if os.path.exists(p)), None)


def get_font(size):
    return ImageFont.truetype(font_path, size) if font_path else ImageFont.load_default()


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def fit_font(draw, text, max_width, prefer, minimum=12):
    size = prefer
    while size >= minimum:
        fnt = get_font(size)
        tw, _ = text_size(draw, text, fnt)
        if tw <= max_width:
            return fnt
        size -= 1
    return get_font(minimum)


def redraw_scrolling():
    path = root / "format-scrolling-ad.jpg"
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()
    search_from = int(h * 0.75)
    red_rows = []
    for y in range(search_from, h):
        samples = [px[x, y] for x in (w // 4, w // 2, (3 * w) // 4)]
        redish = sum(
            1
            for r, g, b in samples
            if r > 150 and r > g + 60 and r > b + 60 and g < 100 and b < 100
        )
        if redish >= 2:
            red_rows.append(y)
    y0, y1 = min(red_rows), max(red_rows) + 1
    bar_h = y1 - y0
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, y0, w, y1), fill=(183, 49, 50))

    pad = max(6, int(bar_h * 0.16))
    accent_w = int(w * 0.16)
    brand_box = (pad, y0 + pad, accent_w, y1 - pad)
    draw.rounded_rectangle(brand_box, radius=max(6, bar_h // 7), fill=(255, 255, 255))
    brand = "IMPEX ADS"
    font_sub = fit_font(draw, brand, accent_w - pad - 16, max(14, int(bar_h * 0.24)))
    bw, bh = text_size(draw, brand, font_sub)
    draw.text(
        (brand_box[0] + ((accent_w - pad) - bw) // 2, brand_box[1] + ((brand_box[3] - brand_box[1]) - bh) // 2 - 1),
        brand,
        fill=(183, 49, 50),
        font=font_sub,
    )

    msg = f"★  DUMMY AD  ·  Festive Offers 20% OFF  ·  Call {PRIMARY}  ·  Also {SECONDARY}  ★"
    font_title = fit_font(draw, msg, w - accent_w - pad * 4, max(22, int(bar_h * 0.38)))
    _, th = text_size(draw, msg, font_title)
    draw.text((accent_w + pad * 2, y0 + (bar_h - th) // 2 - 1), msg, fill=(255, 255, 255), font=font_title)
    draw.line([(0, y0), (w, y0)], fill=(220, 90, 90), width=2)
    im.save(path, quality=92, optimize=True)
    print("scrolling", y0, y1)


def redraw_aston():
    path = root / "format-aston-band.jpg"
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()
    search_from = int(h * 0.45)
    blue_rows = []
    for y in range(search_from, h):
        samples = [px[x, y] for x in (w // 4, w // 2, (3 * w) // 4)]
        blueish = sum(
            1
            for r, g, b in samples
            if b > 80 and b > r + 30 and g < b and r < 70 and abs(r - g) < 30
        )
        if blueish >= 2:
            blue_rows.append(y)
    y0, y1 = min(blue_rows), max(blue_rows) + 1
    bar_h = y1 - y0
    NAVY = (39, 61, 98)
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, y0, w, y1), fill=NAVY)

    pad_x = int(w * 0.035)
    pad_y = max(18, int(bar_h * 0.12))
    inner_right = w - pad_x
    chip_w = int(w * 0.16)
    chip_h = max(48, int(bar_h * 0.22))
    chip = (pad_x, y0 + pad_y, pad_x + chip_w, y0 + pad_y + chip_h)
    draw.rounded_rectangle(chip, radius=max(8, chip_h // 5), fill=(255, 255, 255))
    brand = "IMPEX ADS"
    chip_font = fit_font(draw, brand, chip_w - 24, max(16, int(chip_h * 0.38)))
    bw, bh = text_size(draw, brand, chip_font)
    draw.text(
        (chip[0] + (chip_w - bw) // 2, chip[1] + (chip_h - bh) // 2 - 1),
        brand,
        fill=NAVY,
        font=chip_font,
    )

    text_x = pad_x + chip_w + int(w * 0.025)
    max_text_w = inner_right - text_x
    text_top = y0 + pad_y
    headline = "DUMMY AD  ·  Aston Band Showcase"
    headline_font = fit_font(draw, headline, max_text_w, max(28, int(bar_h * 0.15)))
    _, hh = text_size(draw, headline, headline_font)
    draw.text((text_x, text_top), headline, fill=(255, 255, 255), font=headline_font)

    body = "Grow your brand on Maharashtra news TV  ·  Lower-third presence"
    body_font = fit_font(draw, body, max_text_w, max(18, int(bar_h * 0.09)))
    _, bh2 = text_size(draw, body, body_font)
    body_y = text_top + hh + int(bar_h * 0.05)
    draw.text((text_x, body_y), body, fill=(190, 210, 235), font=body_font)

    cta = f"Festive Offers 20% OFF   |   Call {PRIMARY}   |   Also {SECONDARY}"
    cta_font = fit_font(draw, cta, max_text_w - 36, max(16, int(bar_h * 0.08)))
    _, cth = text_size(draw, cta, cta_font)
    cta_h = max(40, cth + 18)
    cta_y = body_y + bh2 + int(bar_h * 0.07)
    cta_box = (text_x, cta_y, text_x + max_text_w, min(y1 - pad_y, cta_y + cta_h))
    draw.rounded_rectangle(cta_box, radius=10, fill=(255, 255, 255))
    draw.text(
        (cta_box[0] + 18, cta_box[1] + ((cta_box[3] - cta_box[1]) - cth) // 2 - 1),
        cta,
        fill=NAVY,
        font=cta_font,
    )
    draw.line([(0, y0), (w, y0)], fill=(90, 130, 180), width=3)
    im.save(path, quality=92, optimize=True)
    print("aston", y0, y1)


def redraw_lband():
    path = root / "format-l-band.jpg"
    im = Image.open(path).convert("RGB")
    w, h = im.size
    px = im.load()

    blue_w = 0
    for x in range(w):
        r, g, b = px[x, h // 4]
        if b > 55 and b > r + 25 and r < 45:
            blue_w = x + 1
        else:
            break

    red_y0 = h
    for y in range(h - 1, h // 2, -1):
        r, g, b = px[w - 40, y]
        if r > 50 and r > g + 20 and r > b + 15 and g < 55:
            red_y0 = y
        else:
            break

    BLUE = (14, 32, 72)
    RED = (68, 21, 31)
    draw = ImageDraw.Draw(im)
    draw.rectangle((0, 0, blue_w, h), fill=BLUE)
    draw.rectangle((blue_w, red_y0, w, h), fill=RED)

    pad = max(14, int(blue_w * 0.08))
    chip_h = max(48, int(blue_w * 0.28))
    chip = (pad, pad, blue_w - pad, pad + chip_h)
    draw.rounded_rectangle(chip, radius=10, fill=(255, 255, 255))
    brand = "IMPEX ADS"
    chip_font = fit_font(draw, brand, blue_w - pad * 2 - 16, max(16, int(chip_h * 0.36)))
    bw, bh = text_size(draw, brand, chip_font)
    draw.text(
        (chip[0] + ((chip[2] - chip[0]) - bw) // 2, chip[1] + ((chip[3] - chip[1]) - bh) // 2 - 1),
        brand,
        fill=BLUE,
        font=chip_font,
    )

    lines = [
        "DUMMY AD",
        "L-BAND",
        "BRANDING",
        "",
        "20% OFF",
        "Festive",
        "Offers",
        "",
        "Call",
        PRIMARY.replace("+91 ", ""),
        "",
        "Also",
        SECONDARY.replace("+91 ", ""),
    ]
    line_font = fit_font(draw, "BRANDING", blue_w - pad * 2, max(20, int(blue_w * 0.11)))
    small_font = fit_font(draw, "95030 08804", blue_w - pad * 2, max(14, int(blue_w * 0.08)))
    y = chip[3] + pad * 2
    for i, line in enumerate(lines):
        if not line:
            y += int(pad * 0.55)
            continue
        fnt = line_font if i < 3 or line in ("20% OFF", "DUMMY AD") else small_font
        color = (255, 255, 255) if i < 3 or line == "20% OFF" else (170, 195, 230)
        tw, th = text_size(draw, line, fnt)
        draw.text(((blue_w - tw) // 2, y), line, fill=color, font=fnt)
        y += th + int(pad * 0.35)

    draw.rectangle((blue_w - 3, 0, blue_w, red_y0), fill=(90, 130, 180))

    red_h = h - red_y0
    red_pad = max(10, int(red_h * 0.18))
    msg = f"★  DUMMY AD  ·  L Band Showcase  ·  Call {PRIMARY}  ·  Also {SECONDARY}  ★"
    msg_font = fit_font(draw, msg, w - blue_w - red_pad * 2, max(22, int(red_h * 0.36)))
    _, mh = text_size(draw, msg, msg_font)
    draw.text((blue_w + red_pad, red_y0 + (red_h - mh) // 2 - 1), msg, fill=(255, 255, 255), font=msg_font)
    draw.line([(blue_w, red_y0), (w, red_y0)], fill=(140, 60, 70), width=2)

    im.save(path, quality=92, optimize=True)
    print("lband", blue_w, red_y0)


redraw_scrolling()
redraw_aston()
redraw_lband()
print("all format images updated")
