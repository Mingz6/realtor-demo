#!/usr/bin/env python3
"""Fetch the latest videos from Isabella Lui's YouTube channel via the public
RSS/Atom feed (no API key needed) and update videos.json + thumbnail images.

Run manually:
    python3 scripts/update_videos.py

Run automatically via .github/workflows/update-videos.yml (scheduled).
"""
import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "UCgzZ3xgdQbX5Y24BelxIsMQ"  # Isabella Lui帶你去看房
FEED_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
MAX_VIDEOS = 6

ROOT = Path(__file__).resolve().parent.parent
THUMB_DIR = ROOT / "images" / "thumbnails"
VIDEOS_JSON = ROOT / "videos.json"

NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
}


def fetch_feed() -> ET.Element:
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return ET.fromstring(resp.read())


def download_thumbnail(video_id: str) -> None:
    """Download a video's thumbnail if not already cached locally."""
    THUMB_DIR.mkdir(parents=True, exist_ok=True)
    dest = THUMB_DIR / f"{video_id}.jpg"
    if dest.exists():
        return
    url = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        dest.write_bytes(resp.read())


def main() -> None:
    root = fetch_feed()
    entries = root.findall("atom:entry", NS)[:MAX_VIDEOS]
    if not entries:
        raise SystemExit("RSS feed returned no entries — aborting without touching videos.json")

    videos = []
    for entry in entries:
        video_id = entry.find("yt:videoId", NS).text
        title = entry.find("atom:title", NS).text
        download_thumbnail(video_id)
        videos.append({
            "id": video_id,
            "title": title,
            "thumbnail": f"images/thumbnails/{video_id}.jpg",
            "url": f"https://www.youtube.com/watch?v={video_id}",
        })

    VIDEOS_JSON.write_text(json.dumps(videos, ensure_ascii=False, indent=2) + "\n")
    print(f"Wrote {len(videos)} videos to {VIDEOS_JSON}")


if __name__ == "__main__":
    main()
