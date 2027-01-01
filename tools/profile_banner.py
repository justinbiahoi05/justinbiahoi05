"""Render the two profile images using the Vietnamese holiday calendar."""
from datetime import datetime
from json import loads
from pathlib import Path
from zoneinfo import ZoneInfo

from river import banner, phase

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/justinbiahoi05/justinbiahoi05/"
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
            if start <= md <= end or (start > end and (md >= start or md <= end)):
                return key
    return None


def pictures(day, time="afternoon"):
    key = select(day)
    year = day.year + (day.month == 12)
    return {name: banner(mobile, key, year, time) for name, mobile in
            (("han-river.svg", False), ("mobile/han-river.svg", True))}


if __name__ == "__main__":
    now = datetime.now(VIETNAM)
    print(now.date(), select(now.date()) or "han-river", phase(now.hour))
    for name, svg in pictures(now.date(), phase(now.hour)).items():
        path = ROOT / "assets" / name
        if not path.exists() or path.read_text(encoding="utf-8") != svg:
            path.write_text(svg, encoding="utf-8", newline="\n")
