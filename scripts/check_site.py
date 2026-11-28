import os
import sys

required = ["index.html", ".nojekyll", "robots.txt", "sitemap.xml", ".github/workflows/pages.yml"]
missing = [f for f in required if not os.path.exists(f)]

if missing:
    print("Missing files:", missing)
    sys.exit(1)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

assert "Abdeljalil" in html, "Author name missing"
assert "<svg" not in html.lower(), "SVG tags are disallowed"
print("All site integrity checks passed successfully!")
