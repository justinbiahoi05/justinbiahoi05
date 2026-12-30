"""Turn GitHub's public calendar levels into lit windows along the Han River."""
from datetime import date, datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from random import Random
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from profile_banner import VIETNAM
from river import GOLD, INK, LIGHT, Pixels, star

URL = "https://github.com/users/justinbiahoi05/contributions"
COLORS = ("#34345e", "#bc6190", "#ff866b", "#ffc151", "#fff6b6")


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "td" and "data-date" in data:
            day = date.fromisoformat(data["data-date"])
            level = int(data["data-level"])
            if day in self.days or not 0 <= level <= 4:
                raise ValueError(f"Invalid calendar cell for {day}")
            self.days[day] = level

    def read(self, html):
        self.feed(html)
        if not 364 <= len(self.days) <= 371:
            raise ValueError("Incomplete GitHub calendar")
        start, end = min(self.days), max(self.days)
        if (end-start).days + 1 != len(self.days):
            raise ValueError("Gap in GitHub calendar")
        return start, [self.days[day] for day in sorted(self.days)]
