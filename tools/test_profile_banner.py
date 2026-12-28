import unittest
from datetime import date, datetime
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

from profile_banner import ROOT, EVENTS, VIETNAM, edition, picture, select, update


class Sources(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.paths = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("src", "srcset"):
                self.paths.append(ROOT / value)


class BannerTest(unittest.TestCase):
    def test_calendar(self):
        for iso, expected in {
            "2026-12-28": None, "2026-12-29": "new-year",
            "2027-01-03": "new-year", "2027-01-04": None,
            "2027-01-30": "tet", "2027-02-12": "tet",
            "2027-02-13": "valentine", "2027-02-14": "valentine",
            "2027-02-15": None, "2029-02-14": "tet",
            "2027-04-30": "reunification", "2027-05-01": "reunification",
            "2027-05-02": None, "2027-09-02": "national-day",
            "2027-09-15": "mid-autumn", "2034-09-26": "mid-autumn",
            "2034-09-27": None, "2027-10-31": "halloween",
            "2027-12-20": "christmas", "2027-12-27": None,
            "2040-12-25": "christmas",
        }.items():
            self.assertEqual(select(date.fromisoformat(iso)), expected, iso)

    def test_midnight(self):
        before = datetime.fromisoformat("2026-12-28T16:59:59+00:00")
        after = datetime.fromisoformat("2026-12-28T17:00:00+00:00")
        self.assertIsNone(select(before.astimezone(VIETNAM).date()))
        self.assertEqual(select(after.astimezone(VIETNAM).date()), "new-year")

    def test_round_trip(self):
        original = (ROOT / "README.md").read_text(encoding="utf-8")
        regular = date(2027, 6, 1)
        normal = update(original, regular)
        self.assertIn(picture(None), normal)
        for key, event in EVENTS.items():
            iso = "2027-" + event["annual"][0] if "annual" in event else event["windows"][1][0]
            day = date.fromisoformat(iso)
            holiday = update(normal, day)
            self.assertIn(picture(key), holiday)
            self.assertEqual(update(holiday, day), holiday)
            self.assertEqual(update(holiday, regular), normal)
        with self.assertRaises(ValueError):
            update(normal.replace("aurora-veil", "custom-art"), regular)

    def test_assets(self):
        for key in [None, *EVENTS]:
            paths = Sources(picture(key)).paths
            self.assertEqual(len(paths), 4)
            for path in paths:
                svg = path.read_text(encoding="utf-8")
                root = ET.fromstring(svg)
                self.assertEqual(root.get("width"), "600" if "mobile" in path.parts or path.name.startswith("mobile-") else "1200")
                if key:
                    self.assertEqual("@keyframes" in svg, path.parent.name != "still")
                    self.assertNotIn("undefined", svg)
                    if key == "new-year":
                        self.assertIn(">2031</text>", edition(svg, 2031))


if __name__ == "__main__":
    unittest.main()
