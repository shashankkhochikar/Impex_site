from pathlib import Path
import re

new_links = (
    '    <link rel="icon" href="./assets/images/company/favicon-impex.png" type="image/png">\n'
    '    <link rel="shortcut icon" href="./assets/images/company/favicon-impex.png" type="image/png">'
)

for path in Path(".").glob("*.html"):
    text = path.read_text(encoding="utf-8")
    orig = text
    text = re.sub(r'\s*<link rel="icon" href="data:,"\s*/?>\s*', "\n", text)
    text = re.sub(
        r'\s*<link rel="(?:shortcut )?icon" href="./assets/images/company/favicon-impex\.(?:jpg|png)"[^>]*>\s*',
        "\n",
        text,
    )
    # Insert after <title>...</title>
    text = re.sub(
        r"(<title[^>]*>.*?</title>)",
        r"\1\n" + new_links,
        text,
        count=1,
        flags=re.DOTALL,
    )
    if text != orig:
        path.write_text(text, encoding="utf-8")
        print("updated", path.name)
    else:
        print("unchanged", path.name)
