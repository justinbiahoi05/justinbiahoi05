import unittest
from datetime import date, datetime
from xml.etree import ElementTree as ET

from river import artwork, phase
from profile_banner import EVENTS, VIETNAM, pictures, select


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

    def test_daily_changes(self):
        self.assertEqual([phase(h) for h in (0, 4, 5, 11, 12, 17, 18, 23)],
                         ["night", "night", "morning", "morning", "afternoon", "afternoon", "night", "night"])
        for name in ("han-river.svg", "mobile/han-river.svg"):
            skies = set()
            for time in ("morning", "afternoon", "night"):
                svg = pictures(date(2027, 6, 1), time)[name]
                root = ET.fromstring(svg)
                skies.add(tuple(e.get("stop-color") for e in root.iter("{http://www.w3.org/2000/svg}stop")))
                self.assertIn('class="reaction"', svg)
                self.assertIn('class="flare"', svg)
                self.assertIn('class="tail"', svg)
            self.assertEqual(len(skies), 3)

    def test_cat_accessories(self):
        cat = artwork("cat")
        self.assertEqual(set(cat.layers) - {"body", "tail", "reaction"}, set(EVENTS))
        self.assertEqual(len({cat.draw(key).svg() for key in EVENTS}), len(EVENTS))
        for svg in pictures(date(2027, 6, 1)).values():
            self.assertNotIn("#headwear", svg)
            self.assertIn("black and white cat", svg)

    def test_seasons(self):
        regular = pictures(date(2027, 6, 1))
        self.assertEqual(regular, pictures(date(2027, 6, 2)))
        for key, event in EVENTS.items():
            iso = "2027-" + event["annual"][0] if "annual" in event else event["windows"][1][0]
            day = date.fromisoformat(iso)
            for name, svg in pictures(day).items():
                root = ET.fromstring(svg)
                self.assertEqual(root.get("viewBox"), "0 0 260 180" if "mobile" in name else "0 0 480 164")
                self.assertIn(key, root[0].text)
                flag = root.find(".//{*}g[@class='flag-strip']")
                self.assertEqual(flag is not None, key in ("reunification", "national-day"))
                if flag is not None:
                    self.assertIn("@keyframes ripple", svg)
                    stars = flag.findall("{*}g[@fill='#ffdf19']/{*}polygon")
                    self.assertEqual(len(stars), 20)
                    self.assertTrue(all(len(star.get("points").split()) == 10 for star in stars))
                self.assertEqual(svg.count('id="headwear"'), 1)
                for pose in ("back", "reaction"):
                    group = root.find(f".//{{*}}g[@class='{pose}']")
                    self.assertIsNotNone(group.find(".//{*}use[@href='#headwear']"))
                    self.assertIsNone(group.find(".//{*}path[@fill='#f24352']"))
                self.assertIn("prefers-reduced-motion: no-preference", svg)
                self.assertNotEqual(svg[svg.index("<defs>"):], regular[name][regular[name].index("<defs>"):])

    def test_new_year(self):
        december = pictures(date(2026, 12, 31))
        self.assertEqual(december, pictures(date(2027, 1, 1)))
        for svg in december.values():
            self.assertIn("new-year 2027", svg)
        for svg in pictures(date(2030, 12, 31)).values():
            self.assertIn("new-year 2031", svg)


if __name__ == "__main__":
    unittest.main()
