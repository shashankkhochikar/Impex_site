from PIL import Image

src = r"C:\Users\Shashank Khochikar\.cursor\projects\d-PersonalWorkspace-Impex-site\assets\ImpexlogoSlog__1__-_Copy-b203a4db-7b23-4dd4-99e0-8cf57d151477.png"
logo_path = r"d:\PersonalWorkspace\Impex_site\assets\images\company\impex-logo.png"
source_backup = r"d:\PersonalWorkspace\Impex_site\assets\images\company\impex-logo-source.png"
fav_jpg = r"d:\PersonalWorkspace\Impex_site\assets\images\company\favicon-impex.jpg"
fav_png = r"d:\PersonalWorkspace\Impex_site\assets\images\company\favicon-impex.png"

im = Image.open(src).convert("RGBA")
im.save(source_backup)

# Remove near-black fill so logo works on light footer
pixels = list(im.getdata())
cleaned = []
for r, g, b, a in pixels:
    if a > 0 and r < 18 and g < 18 and b < 18:
        cleaned.append((0, 0, 0, 0))
    else:
        cleaned.append((r, g, b, a))
im.putdata(cleaned)

bbox = im.getbbox()
if bbox:
    pad = 8
    l, t, r, b = bbox
    l = max(0, l - pad)
    t = max(0, t - pad)
    r = min(im.width, r + pad)
    b = min(im.height, b + pad)
    im = im.crop((l, t, r, b))

im.save(logo_path)
print("logo", im.size, "bbox", im.getbbox())

# Favicon from hummingbird (left portion)
w, h = im.size
bird = im.crop((0, 0, int(w * 0.34), h))
bird_bbox = bird.getbbox()
if bird_bbox:
    bird = bird.crop(bird_bbox)
side = max(bird.size)
fav = Image.new("RGBA", (side, side), (0, 0, 0, 0))
fav.paste(bird, ((side - bird.size[0]) // 2, (side - bird.size[1]) // 2), bird)
# Pad slightly so the bird reads clearly in browser tabs
padded = Image.new("RGBA", (72, 72), (0, 0, 0, 0))
bird_sm = fav.resize((56, 56), Image.Resampling.LANCZOS)
padded.paste(bird_sm, (8, 8), bird_sm)
fav64 = padded.resize((64, 64), Image.Resampling.LANCZOS)
fav32 = padded.resize((32, 32), Image.Resampling.LANCZOS)
fav16 = padded.resize((16, 16), Image.Resampling.LANCZOS)
fav64.save(fav_png)
fav16.save(
    r"d:\PersonalWorkspace\Impex_site\assets\images\company\favicon.ico",
    format="ICO",
    sizes=[(16, 16), (32, 32)],
    append_images=[fav32],
)
print("favicon ok")
