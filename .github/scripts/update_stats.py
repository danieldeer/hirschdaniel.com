#!/usr/bin/env python3
"""Update the YouTube figures in index.html.

Reads subscribers, total views and video count from the public channel page
(no API key) and writes them into every element with data-stat="subscribers",
data-stat="views" or data-stat="videos". Exits with 1 if the page format changed,
so the workflow run fails and GitHub sends a notice.
"""
import pathlib
import re
import sys
import urllib.request

CHANNEL = "https://www.youtube.com/@HirschDaniel/about"
PAGE = pathlib.Path(__file__).resolve().parents[2] / "index.html"


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
        "Accept-Language": "en-US,en;q=0.8",
        "Cookie": "SOCS=CAI; CONSENT=YES+1",  # skip the EU consent page
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def field(page, name):
    m = re.search(r'"%s":"([^"]+)"' % name, page)
    if not m:
        sys.exit(f"error: {name} not found on {CHANNEL}")
    return m.group(1)


def millions(views_text):
    """'4,633,278 views' -> '4.6M' (rounded down, so the site never overstates)."""
    n = int(re.sub(r"\D", "", views_text))
    if n < 1_000_000:
        return f"{n // 1000}K"
    return f"{n // 100_000 / 10:g}M"


def main():
    page = fetch(CHANNEL)
    stats = {
        "subscribers": field(page, "subscriberCountText").split()[0],  # '82K subscribers' -> '82K'
        "views": millions(field(page, "viewCountText")),
        "videos": re.sub(r"\D", "", field(page, "videoCountText")),    # '222 videos' -> '222'
    }
    if not re.fullmatch(r"\d+(\.\d+)?[KM]?", stats["subscribers"]) or not stats["videos"]:
        sys.exit(f"error: unexpected values {stats}")

    html = PAGE.read_text(encoding="utf-8")
    new = html
    for name, value in stats.items():
        new, count = re.subn(r'(data-stat="%s"[^>]*>)[^<]*(<)' % name, r"\g<1>%s\g<2>" % value, new)
        if count == 0:
            sys.exit(f"error: no data-stat=\"{name}\" element in {PAGE.name}")
    print(stats, "changed" if new != html else "unchanged")
    PAGE.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
