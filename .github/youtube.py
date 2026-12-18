import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import urlopen

CHANNEL = "UCetKnd63iQgmNrEldnpnyDQ"
URL = "https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL
START = "<!-- YOUTUBE:START -->"
END = "<!-- YOUTUBE:END -->"


def render(xml):
    feed = ET.fromstring(xml)
    if feed.findtext("{*}author/{*}uri") != "https://www.youtube.com/channel/" + CHANNEL:
        raise ValueError("Unexpected channel")
    videos = {}
    for entry in feed.findall("{*}entry"):
        key = entry.findtext("{*}videoId", "")
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", key):
            raise ValueError("Invalid video ID")
        date = datetime.fromisoformat(entry.findtext("{*}published").replace("Z", "+00:00"))
        if date <= datetime.now(timezone.utc):
            videos[key] = (date, " ".join(entry.findtext("{*}title").split()))
    if not videos:
        return ""
    rows = ["### ✧ Latest YouTube videos", "", "<table><tr>"]
    for key in sorted(videos, key=lambda k: videos[k][0], reverse=True)[:3]:
        title = escape(videos[key][1])
        rows.append(f'<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v={key}">'
                    f'<img width="280" src="https://i.ytimg.com/vi/{key}/mqdefault.jpg" alt="">'
                    f'<br>{title}</a></td>')
    return "\n".join(rows + ["</tr></table>", ""])


def update(text, body):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("Missing or duplicate video markers")
    before, rest = text.split(START)
    return before + START + "\n" + body + END + rest.split(END)[1]


if __name__ == "__main__":
    with urlopen(URL, timeout=25) as response:
        body = render(response.read())
    path = Path("README.md")
    path.write_text(update(path.read_text(encoding="utf8"), body), encoding="utf8")
    print("Videos displayed:", body.count("<td "))
