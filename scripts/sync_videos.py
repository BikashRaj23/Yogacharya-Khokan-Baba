import json
import re
import urllib.request
import xml.etree.ElementTree as ET

CHANNEL_ID = "UCC-511Zs-Bpf1wadBIHJ9QA"
FEED_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
INDEX_PATH = "index.html"

NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}

req = urllib.request.Request(FEED_URL, headers={"User-Agent": "Mozilla/5.0"})
xml_data = urllib.request.urlopen(req, timeout=20).read()
root = ET.fromstring(xml_data)

html = open(INDEX_PATH, "r", encoding="utf-8").read()
existing_ids = set(re.findall(r"id:\s*'([A-Za-z0-9_-]{11})'", html))

new_entries = []
new_ids = []

for entry in root.findall("atom:entry", NS):
    vid = entry.findtext("yt:videoId", default="", namespaces=NS).strip()
    if not vid or vid in existing_ids:
        continue
    title = entry.findtext("atom:title", default="New Yoga Video", namespaces=NS).strip()
    desc_el = entry.find("media:group/media:description", NS)
    desc = (desc_el.text or "").strip().splitlines()[0][:220] if desc_el is not None and desc_el.text else title
    is_short = "#short" in title.lower() or "#short" in desc.lower()

    obj = (
        "      {\n"
        f"        id: {json.dumps(vid)},\n"
        f"        title: {json.dumps(title)},\n"
        f"        category: {'shorts' if is_short else 'daily'!r},\n"
        "        duration: 'New',\n"
        "        durationSec: 300,\n"
        "        views: 'Latest',\n"
        f"        badge: {'Short' if is_short else 'New Upload'!r},\n"
        f"        description: {json.dumps(desc)},\n"
        "        chapters: []\n"
        "      },"
    )
    new_entries.append(obj)
    if not is_short:
        new_ids.append(f"      '{vid}',")

if new_entries:
    html = html.replace("    const VIDEOS = [\n", "    const VIDEOS = [\n" + "\n".join(new_entries) + "\n", 1)
    if new_ids:
        html = html.replace("    const NEWEST_ORDER = [\n", "    const NEWEST_ORDER = [\n" + "\n".join(new_ids) + "\n", 1)
    open(INDEX_PATH, "w", encoding="utf-8").write(html)
    print(f"Added {len(new_entries)} new video(s).")
else:
    print("No new videos found.")
