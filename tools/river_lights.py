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


def lights(start, levels):
    end = start + timedelta(days=len(levels)-1)
    offset = (start.weekday()+1) % 7
    count = (len(levels)+offset+6)//7
    width = count*8+26
    rng = Random(42)
    p = Pixels(width, 143)
    for _ in range(100):
        p.box(rng.randrange(width), rng.randrange(1, 39), 1, 1, rng.choice([LIGHT, "#a490da"]))
    for x in (34, 124, 257, 313, width-22):
        star(p, x, rng.randrange(6, 23), 1)
    p.disc(width-68, 17, 10, LIGHT)
    p.disc(width-64, 13, 8, None)
    # Each waterfront building holds several full weeks of windows.
    x = 0
    while x < count:
        span = min(count-x, rng.randint(2, 5))
        left, top = x*8+12, rng.randint(29, 46)
        size = span*8
        p.box(left, top, size, 101-top, "#191931")
        p.box(left, top, size, 2, "#534371")
        p.box(left+2, top-3, size//2, 3, "#292348")
        p.box(left, top+2, 1, 99-top, "#393057")
        if rng.random() < .55:
            p.box(left+4, top-10, 1, 8, INK)
            p.box(left+4, top-10, 1, 1, "#fa646c")
        for j in range(top+4, 46, 4):
            p.box(left+3, j, size-6, 1, "#343056")
        x += span
    p.box(0, 100, width, 3, INK)
    p.box(0, 102, width, 1, "#f59277")
    for i, level in enumerate(levels):
        week, day = divmod(i+offset, 7)
        x, y = week*8+14, 49+day*7
        p.box(x, y, 5, 5, COLORS[level])
        if level:
            p.box(x, y, 5, 1, LIGHT if level >= 3 else "#ffab8a")
            for _ in range(3):
                p.box(x+rng.randint(-2, 2), rng.randrange(104, 122), rng.randrange(1, 7), 1, COLORS[level])
    for _ in range(230):
        p.box(rng.randrange(width), rng.randrange(104, 124), rng.randrange(2, 9), 1, rng.choice(["#625294", "#38346d", "#8470aa"]))
    boat = Pixels(35, 21)
    boat.sprite(0, 0, """
        .............k
        .............k
        ............wk
        ...........wwk
        ..........wwwkaa
        .........wwwwkaaa
        ........wwwwwkaaaa
        .......wwwwwwkaaaaa
        ......wwwwwwwkaaaaaa
        .....wwwwwwwwkaaaaaaa
        .............k
        ..kkkkkkkkkkkkkkkkkkkkkk
        ...kooooooooooooooooook
        ....kkkkkkkkkkkkkkkkkk
        ......kkk........kkk
        ..wwwww.........www
    """, {"k": INK, "a": GOLD, "w": LIGHT, "o": "#f67665"})
    for i, shade in enumerate(COLORS):
        p.box(width-88+i*9, 130, 7, 7, shade)
    active = sum(level > 0 for level in levels)
    caption = f"{start:%b %Y} - {end:%b %Y} · {active} active days"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 143" width="{width*3}" height="429" role="img" aria-labelledby="title desc">
<title id="title">{caption}</title>
<desc id="desc">Daily GitHub activity for justinbiahoi05 from {start} through {end}. Each column is a week starting Sunday. Brighter windows mean more contributions.</desc>
<style>
@media (prefers-reduced-motion: no-preference) {{
  .boat {{animation: sail 32s linear -9s infinite}}
  .waves {{animation: bob 2s steps(3) infinite alternate}}
}}
@keyframes sail {{ from {{transform:translate(-36px,0)}} to {{transform:translate({width}px,0)}} }}
@keyframes bob {{to {{transform:translateY(2px)}}}}
</style>
<defs>
<linearGradient id="night" x2="0" y2="1">
<stop stop-color="#231c4f"/><stop offset=".22" stop-color="#79509b"/><stop offset=".36" stop-color="#ff967a"/>
<stop offset=".71" stop-color="#5b407d"/><stop offset=".724" stop-color="#483664"/><stop offset=".88" stop-color="#181633"/>
</linearGradient>
<clipPath id="crop"><rect width="{width}" height="143" rx="5"/></clipPath>
</defs>
<g clip-path="url(#crop)">
<rect width="{width}" height="143" fill="url(#night)"/>
<g shape-rendering="crispEdges">
{p.svg()}
<g transform="translate(0 102)"><g class="boat" transform="translate(70 0)"><g class="waves">{boat.svg()}</g></g></g>
</g>
<g fill="#fff2df" font-family="Consolas,monospace" font-size="10">
<text x="13" y="137">{caption}</text>
<text x="{width-120}" y="137">Less</text><text x="{width-37}" y="137">More</text>
</g>
</g>
</svg>
"""


if __name__ == "__main__":
    today = datetime.now(VIETNAM).date()
    # GitHub's default calendar is rolling. A "to" parameter selects a calendar year.
    request = Request(URL, headers={"User-Agent": "justinbiahoi05-profile"})
    with urlopen(request, timeout=30) as response:
        start, levels = Calendar().read(response.read().decode())
    end = start + timedelta(days=len(levels)-1)
    if end != today:
        raise ValueError(f"Unexpected calendar date range: {start} to {end}, expected end {today}")
    svg = lights(start, levels)
    ET.fromstring(svg)
    Path("dist").mkdir(exist_ok=True)
    Path("dist/river-lights.svg").write_text(svg, encoding="utf-8", newline="\n")
