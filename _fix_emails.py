from pathlib import Path

for name in ("index.html", "about.html"):
    path = Path(r"d:\PersonalWorkspace\Impex_site") / name
    text = path.read_text(encoding="utf-8")
    old = 'class="text-2xl md:text-3xl font-medium hover:underline underline-offset-8 transition-all"'
    new = 'class="site-footer-email text-xl sm:text-2xl md:text-3xl font-medium hover:underline underline-offset-8 transition-all"'
    # Only first footer talk-to-us email (large one); keep icon row mailtos untouched if different
    if old in text:
        text = text.replace(old, new, 1)
        path.write_text(text, encoding="utf-8")
        print(name, "replaced")
    else:
        print(name, "pattern missing")
        # show nearby
        i = text.find("mailto:info@impexservices.co.in")
        print(repr(text[i : i + 180]))
