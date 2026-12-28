"""Select the profile picture using Vietnam time. Only touch the leading banner."""
import re
from datetime import datetime
from html import escape
from json import loads
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
EVENTS = loads((ROOT / "tools/holidays.json").read_text(encoding="utf-8"))
VIETNAM = ZoneInfo("Asia/Ho_Chi_Minh")
AURORA = "Cyan and violet aurora above a mountain horizon."


def select(day):
    iso = day.isoformat()
    md = iso[5:]
    # Check Vietnamese lunar windows first so Tet wins over Valentine's Day.
    for key, event in EVENTS.items():
        if any(start <= iso <= end for start, end in event.get("windows", [])):
            return key
    for key, event in EVENTS.items():
        if "annual" in event:
            start, end = event["annual"]
            if start <= end:
                if start <= md <= end:
                    return key
            elif md >= start or md <= end:
                return key
    return None


def picture(key):
    if key:
        event = EVENTS[key]
        caption = event["label"] + ". " + event["greeting"]
        base = "./assets/holidays/"
        filename = key + ".svg"
        mobile = base + "mobile-" + filename
    else:
        caption = AURORA
        base = "./assets/"
        filename = "aurora-veil.svg"
        mobile = base + "mobile/" + filename
    hero = loads((ROOT / "tools/profile.json").read_text(encoding="utf-8"))["hero"]
    alt = escape(f'{hero["name"]} - {hero["tagline"]}, {hero["coordinates"]}. {caption}')
    return f'''  <picture>
    <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="{base}still/mobile-{filename}">
    <source media="(prefers-reduced-motion: reduce)" srcset="{base}still/{filename}">
    <source media="(max-width: 600px)" srcset="{mobile}">
    <img src="{base}{filename}" width="100%" alt="{alt}">
  </picture>'''


def update(readme, day):
    # Refuse to overwrite a manually redesigned header or a project picture.
    start = readme.index("  <picture>")
    end = readme.index("  </picture>", start) + len("  </picture>")
    current = readme[start:end]
    if current not in (picture(key) for key in [None, *EVENTS]):
        raise ValueError("Unexpected profile header. Check the README before updating.")
    return readme[:start] + picture(select(day)) + readme[end:]


def edition(svg, year):
    result, count = re.subn(r'(<text id="edition" [^>]*>)\d{4}(</text>)',
                            lambda m: f"{m[1]}{year}{m[2]}", svg)
    if count != 1:
        raise ValueError("Expected one New Year edition")
    return result


def save(path, value):
    if path.read_text(encoding="utf-8") != value:
        path.write_text(value, encoding="utf-8", newline="\n")


def main():
    today = datetime.now(VIETNAM).date()
    key = select(today)
    print(today, key or "aurora-veil")
    path = ROOT / "README.md"
    result = update(path.read_text(encoding="utf-8"), today)
    if key == "new-year":
        year = today.year + (today.month == 12)
        for prefix in ("", "mobile-", "still/", "still/mobile-"):
            svg = ROOT / "assets/holidays" / (prefix + "new-year.svg")
            save(svg, edition(svg.read_text(encoding="utf-8"), year))
    save(path, result)


if __name__ == "__main__":
    main()
