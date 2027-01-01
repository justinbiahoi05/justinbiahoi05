"""Pixel art for Huy's profile. Draw on an integer grid and export self-contained SVG."""
from functools import cache
from html import escape
from itertools import groupby
from math import cos, sin, pi, sqrt
from pathlib import Path

INK = "#171532"
GOLD = "#ffbd68"
LIGHT = "#fff1c9"


class Pixels:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.rows = [[None] * width for _ in range(height)]

    def box(self, x, y, w, h, color):
        left, right = max(0, x), min(self.w, x + w)
        if right > left:
            for row in range(max(0, y), min(self.h, y + h)):
                self.rows[row][left:right] = [color] * (right - left)

    def disc(self, x, y, r, color):
        for dy in range(-r, r + 1):
            dx = round(sqrt(r * r - dy * dy))
            self.box(x - dx, y + dy, 2 * dx + 1, 1, color)

    def sprite(self, x, y, rows, palette):
        for j, row in enumerate(rows.split()):
            for i, char in enumerate(row):
                if char != ".":
                    self.rows[y+j][x+i] = palette[char]

    def svg(self):
        # Merge identical runs across rows. Each colour needs just one SVG path.
        paths, active, origins = {}, {}, {}
        for y, row in enumerate(self.rows + [[]]):
            runs = set()
            x = 0
            for color, group in groupby(row):
                width = len(list(group))
                if color:
                    runs.add((color, x, width))
                x += width
            for key in sorted(active.keys() - runs):
                color, x, width = key
                start = active.pop(key)
                # Closing a rectangle returns to its origin. Relative moves
                # keep repeated pixel patterns compact under gzip.
                prev_x, prev_y = origins.get(color, (0, 0))
                move = f"m{x-prev_x} {start-prev_y}".replace(" -", "-")
                paths.setdefault(color, []).append(f"{move}h{width}v{y-start}h-{width}z")
                origins[color] = (x, start)
            for key in runs:
                active.setdefault(key, y)
        return "\n".join(f'<path fill="{color}" d="{"".join(parts)}"/>' for color, parts in paths.items())


def star(p, x, y, r=2, color=LIGHT):
    p.box(x, y-r, 1, 2*r+1, color)
    p.box(x-r, y, 2*r+1, 1, color)
    if r >= 3:
        p.box(x-1, y-1, 3, 3, color)


class Artwork:
    """Named pixel layers. A dot is transparent and a dash erases a pixel."""

    def __init__(self, name):
        path = Path(__file__).with_name("art") / f"{name}.txt"
        colors, *layers = path.read_text(encoding="ascii").strip().split("\n\n")
        self.palette = dict(line.split() for line in colors.splitlines()[1:])
        self.palette["-"] = None
        self.layers = {}
        for layer in layers:
            header, grid = layer.split("\n", 1)
            key, x, y = header.split()
            self.layers[key] = int(x), int(y), grid

    def draw(self, key, target=None):
        x, y, grid = self.layers[key]
        if target is None:
            rows = grid.splitlines()
            target = Pixels(x + max(map(len, rows)), y + len(rows))
        target.sprite(x, y, grid, self.palette)
        return target


@cache
def artwork(name):
    return Artwork(name)


def headwear(hat):
    if hat is None:
        return ""
    return f'<g id="headwear" transform="translate({-(hat.w//2)} {-hat.h})">{hat.svg()}</g>'


def reaction(accessory):
    """Brief close-up after the petal lands, based on the supplied cat meme."""
    hat = '<use href="#headwear" transform="translate(16 7) scale(1.4)"/>' if accessory else ""
    bust = artwork("cat").draw("reaction")
    return f"""<g class="reaction">
<g transform="translate(-6 -4)">
<g class="flare" transform="translate(2 20)">
<circle r="18" fill="url(#gleam)"/>
<path fill="#fff" d="M-37 0L-3 -1L-8 -9L-1 -3L0 -17L1 -3L8 -10L3 -1L91 0L3 1L9 9L1 3L0 15L-1 3L-9 10L-3 1Z"/>
</g>
{bust.svg()}{hat}
</g></g>"""


def cat(w, h, accessory):
    x, y = w-(68 if w < 300 else 101), h-40
    art = artwork("cat")
    body, tail = art.draw("body"), art.draw("tail")
    hat = '<use href="#headwear" transform="translate(11 4)"/>' if accessory else ""
    height = accessory.h if accessory else 0
    return f"""<g transform="translate({x} {y})">
<g class="back">
<g class="tail">{tail.svg()}</g>{body.svg()}{hat}
</g>
<g transform="translate(0 {-max(0, height-3)})"><g class="landing"><use href="#particle"/></g></g>
{reaction(accessory)}
</g>"""


def particle(key):
    petal = Pixels(8, 8)
    if key == "christmas":
        star(petal, 3, 3, 2, "#efffff")
    elif key == "valentine":
        petal.sprite(0, 0, ".pp.pp. pwppppp ppppppp .ppppp. ..ppp.. ...p...", {"w": LIGHT, "p": "#ff688b"})
    elif key == "mid-autumn":
        petal.sprite(0, 0, "..oo.. .roor. rrrrrr rwoorr rwoorr rrrrrr .roor. ..oo..", {"o": GOLD, "r": "#ff6249", "w": LIGHT})
    else:
        colors = {"tet": "#ffcf35", "new-year": "#ff9fc9", "halloween": "#ff9438",
                  "national-day": "#ffdf47", "reunification": "#ff8074"}
        petal.sprite(0, 0, "...ppp .ppwwp ppppp. .ppb.. .b....", {"p": colors.get(key, "#ffafbd"), "w": LIGHT, "b": "#b55476"})
    return petal.svg()


def drift(w, key):
    count = (12 if w < 300 else 19) + (15 if key == "christmas" else 0)
    motion = "rise" if key == "mid-autumn" else "fall"
    return "".join(
        f'<g transform="translate({(i*71+9)%w} -8)"><g class="{motion}" '
        f'style="animation-delay:-{i*3.71:.2f}s;animation-duration:{6+i%6}s"><use href="#particle"/></g></g>'
        for i in range(count)
    )


MOTION = """
.reaction,.landing,.fall,.rise {opacity:0}
@media (prefers-reduced-motion: no-preference) {
  .fall,.rise {animation:fall 9s linear infinite;transform-origin:3px 3px}
  .rise {animation-direction:reverse}
  .back {animation:back 10s steps(1) infinite}
  .reaction {animation:pop 10s linear infinite;transform-origin:10px 40px}
  .flare {animation:shine 10s linear infinite}
  .landing {animation:land 10s linear infinite}
  .tail {transform-origin:21px 24px;animation:wag 1.6s steps(6) infinite alternate}
  .burst {transform-box:fill-box;transform-origin:center;animation:burst 3.8s ease-out infinite}
  .birds {animation:fly 7s steps(32) infinite alternate}
  .light {animation:glow 2.2s ease-in-out infinite alternate}
  .water {animation:shimmer 1.6s steps(6) infinite alternate}
}
@keyframes glow {from {opacity:.38} to {opacity:1}}
@keyframes shimmer {from {opacity:.5} to {opacity:1;transform:translateX(6px)}}
@keyframes fly {to {transform:translate(-24px,-5px)}}
@keyframes fall {
  0% {opacity:0;transform:translate(0,0)}
  12% {opacity:.8}
  32% {transform:translate(-13px,56px) rotate(125deg)}
  60% {transform:translate(12px,112px) rotate(240deg)}
  88% {opacity:.95}
  100% {opacity:0;transform:translate(-14px,193px) rotate(390deg)}
}
@keyframes back {0%,49% {opacity:1} 31% {opacity:0}}
@keyframes pop {
  0%,30.99%,49%,100% {opacity:0;transform:scale(.55)}
  31% {opacity:1;transform:scale(.62)}
  33% {opacity:1;transform:scale(1.21)}
  35%,46% {opacity:1;transform:scale(1.12)}
  48.99% {opacity:1;transform:scale(.68)}
}
@keyframes shine {0%,31%,49%,100% {opacity:0} 33% {opacity:1} 38%,46% {opacity:.8}}
@keyframes land {
  0%,12% {opacity:0;transform:translate(36px,-70px)}
  17% {opacity:1}
  28%,34% {opacity:1;transform:translate(8px,-3px)}
  40% {opacity:1;transform:translate(-5px,-10px) rotate(90deg)}
  51%,100% {opacity:0;transform:translate(-18px,23px) rotate(180deg)}
}
@keyframes wag {from {transform:rotate(-26deg)} to {transform:rotate(32deg)}}
@keyframes burst {
  0% {opacity:0;transform:scale(.06)}
  12% {opacity:1}
  52% {opacity:1;transform:scale(1)}
  85%,100% {opacity:0;transform:translateY(5px) scale(1.12)}
}
"""


def phase(hour):
    if 5 <= hour < 12:
        return "morning"
    if 12 <= hour < 18:
        return "afternoon"
    return "night"


def fireworks(p, x, y, r, color):
    for i in range(17):
        a = i*2*pi/17
        for j in (.4, .54, .7, .87, 1):
            d = r*j*(.72 if i%2 else 1)
            p.box(x+round(cos(a)*d), y+round(sin(a)*d+j*j*r*.23), 1, 1, LIGHT if j < .7 else color)
    star(p, x, y, 2)


FLAG_DAYS = {"reunification", "national-day"}


def waving_flag(width):
    """A small strip of pixel frames. Wind travels from the fixed right edge."""
    cloth = 30 if width < 300 else 36
    height = cloth * 2 // 3
    frames, pad = 20, 5
    stride = height + 2*pad
    strip = Pixels(cloth, frames*stride)
    # Draw the star in cloth coordinates so it bends with the red field.
    radius = cloth / 5
    points = []
    for i in range(10):
        r = radius if i % 2 == 0 else radius*.382
        points.append((cloth/2 + r*sin(i*pi/5), height/2 - r*cos(i*pi/5)))
    stars = []
    for frame in range(frames):
        phase = 2*pi*frame/frames

        def displacement(distance):
            wave = 2*pi*distance - phase
            return distance * (1 + 3.4*sin(wave) + .55*sin(2*wave))

        for x in range(cloth):
            distance = 1 - x/(cloth-1)
            wave = 2*pi*distance - phase
            lift = round(displacement(distance))
            y = frame*stride + pad + lift
            shade = round(2 + 2*cos(wave))
            red = ("#b81429", "#ce1829", "#e51c2c", "#f32832", "#ff3b40")[shade]
            strip.box(x, y, 1, height, red)
            strip.box(x, y, 1, 1, "#ff6461")
            strip.box(x, y+height-1, 1, 1, "#a7162e")
        # Subpixel vertices keep the five tips sharp even at phone size.
        vertices = []
        for x, y in points:
            lifted = frame*stride + pad + y + displacement(1-x/cloth)
            vertices.append(f"{x:.2f},{lifted:.2f}")
        stars.append(f'<polygon points="{" ".join(vertices)}"/>')
    return f"""<svg x="{width-18-cloth}" y="{24-pad}" width="{cloth}" height="{stride}" overflow="hidden">
<style>
@media (prefers-reduced-motion: no-preference) {{
  .flag-strip {{ animation: ripple 1.8s steps({frames}) infinite }}
}}
@keyframes ripple {{to {{transform:translateY(-{frames*stride}px)}}}}
</style>
<g class="flag-strip">{strip.svg()}
<g fill="#ffdf19" shape-rendering="geometricPrecision">{"".join(stars)}</g>
</g>
</svg>"""


def seasonal(p, sky, key, sun, high):
    compact = p.w < 300
    x, y = (sun-30, high-42) if compact else (sun-8, high-51)
    if key in ("new-year", "tet", "national-day"):
        fireworks(sky, x, y, 20, GOLD)
        fireworks(sky, sun+12 if compact else sun+35, y+4, 12, "#ff9f9a" if key == "new-year" else "#ff5d52")
    if key in ("tet", "mid-autumn"):
        for dx, h in [(21, 8), (36, 11), (55, 7)]:
            p.box(dx, 0, 1, h, INK)
            p.disc(dx, h, 5, "#d6334b")
            p.box(dx-3, h-3, 2, 6, "#ff8d48")
            p.box(dx-2, h+5, 5, 1, GOLD)
            p.box(dx, h+6, 1, 4, "#f34d55")
    if key == "tet":
        for i in range(25):
            x = (i*17)%45
            y = p.h-26-(i*11)%(41-x//2)
            p.sprite(x, y, ".g. gog .g.", {"g": "#ffd35d", "o": "#ed774b"})
    elif key == "valentine":
        for dx, dy in [(0, 0), (19, -10), (43, 6)]:
            sky.sprite(x+dx, y+dy, ".rr.rr. rrrrrrr rrrrrrr .rrrrr. ..rrr.. ...r...", {"r": "#ffa0b2"})
    elif key == "halloween":
        for dx, dy in [(0, 0), (17, -9), (36, 2)]:
            sky.sprite(x+dx, y+dy, "kk.........kk kkkk.k.k.kkkk .kkkkkkkkkkk. .k.kkkkkkk.k. ....k.k.k....", {"k": INK})
    elif key == "christmas":
        shift = 18 if compact else 0
        p.box(26, p.h-33+shift, 5, 16, INK)
        for j in range(3):
            for i in range(17):
                p.box(28-i, p.h-69+shift+j*11+i, 2*i+1, 1, "#20505a")
                if i % 4 == 0:
                    p.box(28-i, p.h-69+shift+j*11+i, 2*i+1, 1, "#d2ecf5")
                if i % 5 == 3:
                    sky.disc(28+(1 if (j+i)%2 else -1)*(i//2), p.h-68+shift+j*11+i, 1, GOLD if j%2 else "#ff7871")
        star(p, 28, p.h-71+shift, 3, GOLD)
        for dx in range(8, p.w, 27):
            star(sky, dx, (dx*11) % 14+3, 1)


def sky_colors(key, time):
    base = {
        "morning": ("#3373aa", "#5caccc", "#99dae2", "#ffe4a6"),
        "afternoon": ("#30235d", "#704483", "#dc6b89", "#ffb578"),
        "night": ("#10112e", "#202054", "#393879", "#654484"),
    }[time]
    hues = {
        "new-year": ("#252273", "#964584"),
        "mid-autumn": ("#302169", "#7179bb"),
        "tet": ("#831a47", "#ef6043"),
        "reunification": ("#185c87", "#ffb16d"),
        "national-day": ("#a42637", "#e78944"),
        "halloween": ("#260e3a", "#d15232"),
        "christmas": ("#123665", "#40a196"),
        "valentine": ("#912958", "#ec708e"),
    }
    if not key:
        return base
    first, last = hues[key]
    if time == "morning":
        return base[0], base[1], last, base[3]
    if time == "night":
        return base[0], base[1], first, last
    return first, base[1], last, base[3]


def tint(scene, time):
    # Keep the warm bridge and the cat distinct as the distant scenery changes.
    palette = {
        "#ffdd91": ("#ffedc8", "#935381"), "#f28988": ("#78cad8", "#493b86"),
        "#9f548e": ("#66a3c6", "#252353"), "#473a77": ("#487baa", "#17163e"),
        "#fa9489": ("#ffeac9", "#514687"), "#ffcc94": ("#fff6db", "#7660a1"),
        "#ffab86": ("#fff9dd", "#615593"), "#c27490": ("#87adbd", "#393469"),
        "#965889": ("#698db1", "#2a2859"), "#784885": ("#536e9b", "#23224f"),
        "#ad5980": ("#8386a6", "#484074"), "#43336b": ("#3c5081", "#1b1b43"),
        "#684075": ("#6573a2", "#383064"), "#6f4685": ("#5884ad", "#38336b"),
        "#b66696": ("#7cb9d4", "#403477"), "#764d98": ("#4379a1", "#2a265e"),
        "#d47491": ("#9ad3de", "#544487"), "#fa8a7b": ("#aee4e1", "#7c73af"),
        "#ffc67b": ("#ffdf91", "#a399cf"), "#ffae74": ("#ffedb8", "#827db7"),
        "#ffb478": ("#ffd184", "#777ac1"), "#ffdc89": ("#ffdf8e", "#bcc6fa"),
        "#fff4bb": ("#fff8d7", "#f1f3ff"), "#fff6d6": ("#172451", "#fff6d6"),
        "#50295a": ("#c8eeef", "#50295a"), "#ad5171": ("#a8dbe3", "#ad5171"),
    }
    if time != "afternoon":
        for color, pair in palette.items():
            scene = scene.replace(color, pair[time == "night"])
    return scene


def banner(mobile=False, key=None, year=None, time="afternoon"):
    w, h = (260, 180) if mobile else (480, 164)
    sun, high = (165, 103) if mobile else (347, 78)
    water = h-42
    art = artwork("mobile" if mobile else "desktop")
    p = art.draw("city", Pixels(w, h))
    if time == "night" and key != "mid-autumn":
        art.draw("crescent", p)
    sky = art.draw("night" if time == "night" else "stars")
    hat = artwork("cat").draw(key) if key else None
    effects = Pixels(w, h)
    seasonal(p, effects, key, sun, high)
    if time != "night" and key == "mid-autumn":
        p.disc(sun-8, high-8, 4, "#ffdf99")
        p.disc(sun+6, high-4, 2, "#ffdf99")
    x, y, scale = (17, 23, 2) if mobile else (20, 22, 3)
    baseline = y + 11*scale + (12 if mobile else 14)
    p.sprite(x, baseline-8, "..ooo.. .ooooo. ooooooo ooo.ooo ooooooo .ooooo. ..ooo.. ...o...", {"o": "#ffdc87"})
    event = f" · {key}" if key else ""
    if key == "new-year":
        event += f" {year}"
    dusk = sky_colors(key, time)
    effect_class = "burst" if key in ("new-year", "tet", "national-day") else "light"
    scene = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w*3}" height="{h*3}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">Dang Hoang Huy · {time.title()} in Da Nang{escape(event)}</title>
<desc id="desc">A black and white cat watches the {time} sky over Dragon Bridge in Da Nang, Vietnam. A golden dragon stretches from its head on the left across three arches to its tail on the right.</desc>
<style>{MOTION}</style>
<defs>
{headwear(hat)}
<g id="particle">{particle(key)}</g>
<radialGradient id="gleam">
<stop stop-color="#fff"/><stop offset=".27" stop-color="#fff" stop-opacity=".85"/>
<stop offset="1" stop-color="#e3eeff" stop-opacity="0"/>
</radialGradient>
<linearGradient id="twilight" x2="0" y2="1">
<stop stop-color="{dusk[0]}"/><stop offset=".22" stop-color="{dusk[1]}"/>
<stop offset=".41" stop-color="{dusk[2]}"/><stop offset=".58" stop-color="{dusk[3]}"/>
<stop offset=".73" stop-color="#ffdd91"/>
</linearGradient>
<linearGradient id="river" x2="0" y2="1">
<stop stop-color="#f28988"/><stop offset=".4" stop-color="#9f548e"/><stop offset="1" stop-color="#473a77"/>
</linearGradient>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="5"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="url(#twilight)"/>
<rect y="{water}" width="{w}" height="{h-water}" fill="url(#river)"/>
<g shape-rendering="crispEdges">
{p.svg()}
<g class="birds">{art.draw("birds").svg()}</g>
<g class="{effect_class}">{effects.svg()}</g>
<g class="light">{sky.svg()}</g>
<g class="water">{art.draw("water").svg()}</g>
{cat(w, h, hat)}
{drift(w,key)}
{waving_flag(w) if key in FLAG_DAYS else ""}
{art.draw("name").svg()}
</g>
<text x="{x+12}" y="{baseline}" font-family="Consolas, monospace" font-size="{9 if mobile else 10}" font-weight="bold" fill="#fff8dc" stroke="#7d395f" stroke-width="1.3" paint-order="stroke">Da Nang, Vietnam</text>
</g>
</svg>
"""
    return tint(scene, time)
