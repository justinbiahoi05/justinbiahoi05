"""Render the two profile images using the Vietnamese holiday calendar."""
import re
from datetime import datetime
from json import loads
from pathlib import Path
from zoneinfo import ZoneInfo

from river import banner, phase

ROOT = Path(__file__).resolve().parents[1]
EVENTS = loads((ROOT / "tools/holidays.json").read_text(encoding="utf-8"))
VIETNAM = ZoneInfo("Asia/Ho_Chi_Minh")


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


def pictures(day, time="afternoon"):
    key = select(day)
    year = day.year + (day.month == 12)
    return {name: banner(mobile, key, year, time) for name, mobile in
            (("han-river.svg", False), ("mobile/han-river.svg", True))}


def edition(svg, year):
    result, count = re.subn(r'(<text id="edition" [^>]*>)\d{4}(</text>)',
                            lambda m: f"{m[1]}{year}{m[2]}", svg)
    if count != 1:
        raise ValueError("Expected one New Year edition")
    return result


def save(path, value):
    if not path.exists() or path.read_text(encoding="utf-8") != value:
        path.write_text(value, encoding="utf-8", newline="\n")


def main():
    now = datetime.now(VIETNAM)
    today = now.date()
    key = select(today)
    print(today, key or "han-river")
    for name, svg in pictures(today, phase(now.hour)).items():
        save(ROOT / "assets" / name, svg)
    if key == "new-year":
        year = today.year + (today.month == 12)
        for prefix in ("", "mobile-", "still/", "still/mobile-"):
            svg = ROOT / "assets/holidays" / (prefix + "new-year.svg")
            save(svg, edition(svg.read_text(encoding="utf-8"), year))


if __name__ == "__main__":
    main()
