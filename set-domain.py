#!/usr/bin/env python3
"""
Point the site at your real domain. Link previews will render blank until you
do this, because og:image must be an absolute URL.

    python3 set-domain.py yourdomain.org
"""
import pathlib, re, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)

domain = sys.argv[1].strip().replace("https://", "").replace("http://", "").rstrip("/")
root = pathlib.Path(__file__).resolve().parent
html = root / "index.html"

text = html.read_text()
n = text.count("DOMAIN")
if not n:
    found = re.findall(r'og:url" content="https://([^/"]+)', text)
    sys.exit(f"Already set to: {found[0] if found else 'unknown'}")

html.write_text(text.replace("DOMAIN", domain))
print(f"Replaced {n} placeholders → https://{domain}")
print("Commit, redeploy, then re-scrape:")
print("  https://cards-dev.twitter.com/validator")
print("  https://developers.facebook.com/tools/debug/")
