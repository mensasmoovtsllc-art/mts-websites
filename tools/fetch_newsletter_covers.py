"""Download each LinkedIn article's cover image for the MTS Newsletter page.

Usage: python3 fetch_newsletter_covers.py APP_DIR
Reads APP_DIR/data/linkedinIssues.json, saves covers to APP_DIR/public/newsletter-covers/<slug>.jpg
and writes an "image" path into each issue that has a cover. Issues without one keep no image.
"""
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

app = Path(sys.argv[1])
data_file = app / "data" / "linkedinIssues.json"
out_dir = app / "public" / "newsletter-covers"
out_dir.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


data = json.loads(data_file.read_text(encoding="utf-8"))
ok = 0
for issue in data["issues"]:
    slug = issue["url"].rstrip("/").split("/")[-1]
    target = out_dir / f"{slug}.jpg"
    try:
        if not target.exists():
            page = get(issue["url"]).decode("utf-8", "replace")
            m = re.search(r'property="og:image"\s+content="([^"]+)"', page) or re.search(
                r'content="([^"]+)"\s+property="og:image"', page
            )
            if not m:
                raise ValueError("no og:image")
            img_url = html.unescape(m.group(1))
            if "article-cover_image" not in img_url:
                raise ValueError("no article cover")
            target.write_bytes(get(img_url))
            time.sleep(8)  # stay under LinkedIn's rate limit
        issue["image"] = f"/newsletter-covers/{slug}.jpg"
        ok += 1
    except Exception as e:  # keep going; the card shows without an image
        issue.pop("image", None)
        print(f"no cover: {slug} ({e})")
        time.sleep(8)

data_file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"covers: {ok}/{len(data['issues'])}")
