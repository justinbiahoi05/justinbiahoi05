"""Pixel art for Huy's profile. Draw on an integer grid and export self-contained SVG."""
from html import escape
from itertools import groupby
from math import cos, sin, pi, sqrt
from random import Random

INK = "#171532"
SHADOW = "#302450"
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

    def line(self, x, y, end_x, end_y, color, size=1):
        steps = max(abs(x - end_x), abs(y - end_y), 1)
        for i in range(steps + 1):
            self.box(round(x + (end_x - x) * i / steps),
                     round(y + (end_y - y) * i / steps), size, size, color)

    def disc(self, x, y, r, color):
        for dy in range(-r, r + 1):
            dx = round(sqrt(r * r - dy * dy))
            self.box(x - dx, y + dy, 2 * dx + 1, 1, color)

    def sprite(self, x, y, rows, palette, scale=1):
        for j, row in enumerate(rows.split()):
            for i, char in enumerate(row):
                if char in palette:
                    self.box(x + i * scale, y + j * scale, scale, scale, palette[char])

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


def hills(p, rng, anchors, base, color):
    for (x1, y1), (x2, y2) in zip(anchors, anchors[1:]):
        noise = 0
        for x in range(x1, x2):
            noise = .77 * noise + rng.uniform(-.85, .85)
            y = round(y1 + (y2-y1) * (x-x1) / (x2-x1) + noise)
            p.box(x, y, 1, base-y, color)


def cloud(p, rng, x, y, width, height, shade, rim):
    # Backlit stacks with a broken, flat base.
    for i in range(9):
        dx = rng.randrange(width)
        radius = max(1, round(height * (1-abs(dx/width-.5)) * rng.uniform(.38, 1)))
        for j in range(radius):
            half = round(1.65 * sqrt(radius**2 - j**2))
            p.box(x+dx-half, y-j, half*2, 1, shade)
    p.box(x, y, width, 1, rim)
    for _ in range(12):
        dx = rng.randint(0, width)
        p.box(x+dx, y-rng.randint(1, max(1, height//3)), rng.randint(2, 11), 1, "#ffab86")
    for _ in range(7):
        p.box(x+rng.randint(-10, width), y+rng.randint(1, 4), rng.randint(2, 14), 1, rim)


def skyline(p, rng, sun, water):
    w = p.w
    hills(p, rng, [(0, water-32), (sun-125, water-19), (sun-70, water-33),
                   (sun-41, water-26), (sun, water-17), (sun+43, water-29),
                   (w, water-49)], water, "#c27490")
    hills(p, rng, [(0, water-24), (sun-91, water-25), (sun-35, water-12),
                   (sun+36, water-20), (w, water-35)], water, "#965889")
    for far in (True, False):
        x = -1
        while x < w:
            width = rng.randrange(4, 10) if far else rng.randrange(6, 16)
            height = rng.randint(7, 26) if far else rng.randint(4, 17)
            if abs(x-sun) < 64:
                height = height//2
            elif rng.random() < .24:
                height += rng.randrange(9, 18)
            if .06*w < x < .95*w and not .34*w < x < .46*w:
                height = min(height, rng.randint(10, 17))
            y = water-height
            wall, side = ("#784885", "#ad5980") if far else ("#43336b", "#684075")
            p.box(x, y, width, height, wall)
            p.box(x if x > sun else x+width-3, y, 3, height, side)
            p.box(x+1, y-2, width//2, 2, wall)
            if height > 20:
                p.box(x+2, y-6, 1, 5, wall)
                p.box(x+2, y-6, 1, 1, "#ff9376")
                p.box(x, y, width, 1, "#ff9878")
            for j in range(y+2, water-1, 3):
                for i in range(x+1, x+width-1, 3):
                    if rng.random() < .38:
                        p.box(i, j, rng.choice([1, 2]), 1, rng.choice([GOLD, "#fa8780", "#eea0a2", "#a387c5"]))
            x += width + rng.randint(0, 2)
    p.box(0, water-2, w, 2, SHADOW)


def bridge(p, rng, water):
    # Head on the left, as viewed from across the river. Keep both ends inside the skyline, independent
    # of the position of the sun. Each arch dips below the road at a pier.
    compact = p.w < 300
    deck = water - (9 if compact else 10)
    if compact:
        head, tail = 21, 224
        spans = [(61, 105, 13), (115, 167, 16), (177, 209, 10)]
        piers = [53, 110, 172, 214]
    else:
        head, tail = 43, 440
        spans = [(116, 202, 21), (224, 328, 26), (348, 405, 15)]
        piers = [96, 213, 338, 413]

    amber, orange, gleam, edge = "#ffb225", "#ea6b17", "#fff28e", "#933843"
    thickness = 3 if compact else 5

    def spine(x, y):
        p.box(x, y-1, 1, thickness+2, edge)
        p.box(x, y, 1, thickness, orange)
        p.box(x, y, 1, thickness-1, amber)
        p.box(x, y, 1, 1, gleam)
        if not compact:
            p.box(x, y+2, 1, 1, "#cc581c")
            p.box(x, y+3, 1, 1, GOLD)

    for start, end, rise in spans:
        for x in range(start, end+1):
            t = (x-start)/(end-start)
            y = deck-round(4*rise*t*(1-t))
            if (x-start) % (4 if compact else 6) == 0:
                p.box(x, y, 1, deck-y, "#a86161")
                if .12 < t < .9:
                    p.line(x, y, x+2, y-2, amber)
                    p.box(x+2, y-2, 1, 1, gleam)
            spine(x, y)

    # Neck, horns, mane, eye, open jaws and beard.
    length, rise = (28, 17) if compact else (48, 23)
    for i in range(length+1):
        y = deck-round(rise*(1-(i/length)**2))
        if i%5 == 0 and i < length*.77:
            p.line(head+i, y+1, head+i+5, y-2, amber)
        spine(head+i, y)
    palette = dict(o=orange, a=amber, h=gleam, b=edge, k=INK, w=LIGHT)
    if compact:
        face = """
        .......hh...aha..
        .....haaaaaoo....
        .hh..aahaaaahaa..
        haahaaawkaaooo...
        aokaaaahaaaahhaa.
        .baahaooooaaaao..
        ..kkwkkwbaaoo....
        .oaaaaaaaob.aa...
        ..boaooabo...oa..
        ....a.oa.oo......
        """
    else:
        face = """
        .............hhha.....hhha.....
        ...........hhaaaaooaahaa.......
        ..........haaaaaaaaaooo...hha..
        ...hhh...haahoaaaaaaaahhaaa....
        .hhaaahaahaahhhhaaaaaaaooo.....
        haaaaaaaaahawwkhaaoaaaaahhhaaa.
        aaokaaaaaaaawkkaaaaoaaaaaaaao..
        baaoooaaahaaaaaaaooooaaaooo....
        .boahaaahoooaaaaahhaooaahhaaa..
        ...bwwbbbkkboooooaaaaaoo.......
        ....kkkkkkwboaaaaaaoooaao......
        ..haaaaaaaaooaooaaaa...oaa.....
        .haaaaaaaaaoaaaob.ooaa...oo....
        ..boaoooooaab.oaa...ooa........
        ....aa.oaa.aa..oaa....o........
        .....a..oa..aa...o.............
        ..........a...o................
        """
    # A dark keyline keeps the gold face readable against the orange sky.
    top = deck-rise-(3 if compact else 5)
    outline = dict.fromkeys(palette, "#843049")
    for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
        p.sprite(head-5+dx, top+dy, face, outline)
    p.sprite(head-5, top, face, palette)

    # The flared tail rises clear of the road beyond the last short arch.
    length = 8 if compact else 14
    for i in range(length+1):
        y = deck-round((length+2)*sin(i*pi/(2*length)))
        spine(tail-length+i, y)
    fin = """
        ..hh....hh..........
        ...aa....aa..hhaa...
        ...haaoo..aaoaa.....
        ....haaaaooaaao.hhha
        .....haaaaaaaooaa...
        .....haaoaaaaoooo...
        ....haaoboaaoaaahhaa
        ...haaooo.baaaoo....
        ..haaaoo...oaaaaa...
        .haaaoo.....baaoaa..
        haaaao.......boo.aa.
        .oaao.........oo....
    """
    left, top = tail-9, deck-length-7
    for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
        p.sprite(left+dx, top+dy, fin, outline)
    p.sprite(left, top, fin, palette)

    for x in piers:
        radius = 3 if compact else 5
        for j in range(5):
            size = radius+5-j
            p.box(x-size, deck+3+j, 2*size+1, 1, SHADOW)
            p.box(x-size, deck+3+j, 2, 1, orange)
            p.box(x+size-1, deck+3+j, 2, 1, amber)
        p.box(x-radius, deck+6, 2*radius+1, water-deck-1, SHADOW)
        p.box(x-radius, deck+6, radius, water-deck-2, "#925072")
        p.box(x-radius-1, water+4, 2*radius+3, 1, INK)
        for row in (6, 8, 11):
            p.box(x-radius+(row%3), water+row, radius*2, 1, "#654070")
    p.box(0, deck, p.w, 4, SHADOW)
    p.box(0, deck+1, p.w, 1, "#eb6874")
    for x in range(0, p.w, 9):
        p.box(x, deck-2, 1, 2, "#a25771")
        p.box(x, deck-2, 1, 1, LIGHT)
        p.box(x, deck+1, rng.randint(1, 3), 1, LIGHT)


def river(p, glints, rng, sun, water):
    for _ in range(p.w*2):
        x, y = rng.randrange(p.w), rng.randint(water, p.h-1)
        color = rng.choice(["#6f4685", "#b66696", "#764d98", "#d47491"])
        if abs(x-sun) < 24+(y-water)*.45:
            color = rng.choice(["#fa8a7b", "#ffc67b", "#ffae74"])
        elif abs(x-sun) % 36 < 4:
            color = rng.choice([GOLD, "#ec7185"])
        p.box(x, y, rng.randint(1, 10), 1, color)
    for _ in range(100):
        y = rng.randint(water, p.h-1)
        x = sun+round(rng.gauss(0, 5+(y-water)*.35))
        if y < p.h-16 and x < p.w-(72 if p.w < 300 else 103):
            glints.box(x, y, rng.randint(2, 8), 1, rng.choice([GOLD, LIGHT, "#ff986f"]))
    for x in range(1, p.w, 4):
        p.box(x, water-2, rng.choice([1, 2]), 1, rng.choice([GOLD, "#ff7e79", "#ab72a6"]))


def foliage(p, rng, x, y, length):
    for _ in range(20):
        dx = rng.randint(-length, length)
        dy = rng.randint(-length, 4)
        p.line(x, y, x+dx, y+dy, INK)
        for i in range(5):
            a, b = x+dx+rng.randint(-4, 4), y+dy+rng.randint(-3, 3)
            p.box(a, b, rng.randint(2, 6), rng.randint(2, 4), INK)
            if rng.random() < .15:
                p.box(a, b, 2, 1, "#6a3964")


def foreground(p, rng):
    w, h = p.w, p.h
    # Wires, ceramic insulators and a street light on the near bank.
    post = w-18
    for height, sag in [(10, 10), (14, 11), (23, 9)]:
        span = 46 if w < 300 else 75
        last = (post, height)
        for i in range(1, span+1):
            t = i/span
            y = round(height*(1-t) + sag*4*t*(1-t))
            p.line(*last, post-i, y, INK)
            last = post-i, y
    p.box(post, 0, 5, h, INK)
    p.box(post, 0, 1, h, "#763d65")
    for y in (12, 24, 37):
        p.box(post-13, y, 29, 2, INK)
        for x in (-11, -5, 8, 12):
            p.box(post+x, y-4, 2, 5, INK)
            p.box(post+x-1, y-3, 4, 1, INK)
    p.line(post-9, 38, post, 47, INK, 2)
    p.line(post, 76, post-19, 56, INK, 2)
    p.box(post-27, 55, 12, 3, INK)
    p.box(post-26, 58, 8, 2, LIGHT)
    p.box(post+4, 46, 8, 19, SHADOW)
    p.box(post+6, 47, 6, 17, INK)
    for x in range(0, w, 49):
        p.box(x, h-16, 4, 16, INK)
    p.box(0, h-15, w, 4, INK)
    p.box(0, h-16, w, 1, "#f8967d")
    p.box(0, h-6, w, 1, INK)
    for x, y, length in [(0, h-25, 25), (22, h-12, 23), (51, h, 18),
                         (w+2, h-29, 24), (w-16, h-9, 21)]:
        foliage(p, rng, x, y, length)


# Both poses use the same black cap, white coat and dark saddle.
CAT_COLORS = dict(k="#181627", b="#363448", s="#b5acb6", c="#ddd5d3", w="#fffaf1",
                  p="#ed9d9c", n="#b96368", r="#91364f", t="#df6078", g="#a5b498",
                  R="#f24352", D="#ac223c", Y="#ffcb3a", H="#fff29a", O="#f58937",
                  P="#ff81b1", V="#834dbb", L="#ba8cef")

CAT = """
    ...kk...........kk
    ...kwk.........kwk
    ...kwckkkkkkkkkcwk
    ...kcbbbbbbbbbbbck
    ..kwcbbkkkkkkkbbcck
    ..kwwcbkkkkkkbbccsk
    ..kwwwccbbbbbcccwsk
    ..kcwwwwwwwwwwwccsk
    ...kcwwwwwwwwwccsk
    ....kcwwwwwwwwcsk
    .....kccwwwcccsk
    .....kwwwwwwwcck
    .....kwwwwwwwcsk
    ....kcwwwwwwwccsk
    ....kwwwwwwcbbcck
    ....kwwwwwcbbbbbk
    ...kcwwwwwbbkkkbbk
    ...kwwwwwwbkkkkkbk
    ..kcwwwwwwbkkkkkbbk
    ..kwwwwwwwcbkkkkbbk
    ..kwwwwwwwwcbbbbbsk
    ..kcwwwwwwwwccccssk
    ..kccwwwwwwwwccssbkkkk
    ...kssccccccccssskkbbbk
    ....kkkkkkkkkkkkk..kbbk
    ...................kbbk
    ...................kbbk
    ...................kbbk
    ..................kbbbk
    .................kcwck
    ................kwwck
    .................kkk
"""

# Sprites are anchored at the bottom centre. The same accessory is worn in
# both views, scaled with the head so the ears and eyes stay readable.
HEADWEAR = {
    "new-year": """
        .H.....H.....H.
        .Y....HYH....Y.
        .YY..HYYYH..YY.
        .YYYHYYYYYHYYY.
        ..YYYOOROOYYY..
        ..OYOOOOOOOYO..
        ..HHHHHHHHHHH..
    """,
    "tet": """
        ....DDDDDDD....
        ..DRRRRRRRRRD..
        .DRRHHHHHHHRRD.
        .DRRRRRYRRRRRD.
        .YYYYRYHYRYYYY.
        .DRRRRRYRRRRRD.
        ..DDDDDDDDDDD..
    """,
    "valentine": """
        ...PP.PP.......
        ..PwPPPRR......
        ..PPPPPRR......
        ...RPPPR.......
        ....RRR........
        .....R.........
        ....PPPPPPP....
    """,
    "reunification": """
        .........H.........
        .......HHHYY.......
        .....HHHYHYYYY.....
        ...HHHYYHYHYYYYY...
        .HHHYYYHYHYHYYYYYY.
        OOOOOOOOOOOOOOOOOOO
    """,
    "national-day": """
        ........H........
        .RRRRRRYYYRRRRRR.
        RRRRRHHHYHHHRRRRR
        RRRRRRYYYYYRRRRRR
        .DDDDDYDDDYDDDDD.
    """,
    "mid-autumn": """
        ...ww......ww...
        ..wppw....wppw..
        ..wppw....wppw..
        ..wppw....wppw..
        ...wppw..wppw...
        ...wppw..wppw...
        ....www..www....
        ...YYYYHHYYYY...
        ..RRRRRYYRRRRR..
    """,
    "halloween": """
        .........kkkkk.....
        ........kLVkk......
        .......kLVbk.......
        .......kLVbbk......
        ......kLVVbbk......
        .....kLVVVbbbk.....
        .....OOOOYYOOO.....
        ....kVVVVVVVbbk....
        ..kkbbbbbbbbbbbkk..
        kkkkkkkkkkkkkkkkkkk
    """,
    "christmas": """
        ........RRRR.......
        ......RRRRRRRR.....
        .....RRRRRRDDRR....
        ....RRRRRRRDDDRR...
        ...RRRRRRRDDDD.www.
        ...RRRRRRRDDDD.www.
        ..wwwwwwwwwwwww....
        ..ccccccccccccc....
    """,
}


def headwear(key):
    if key is None:
        return ""
    rows = HEADWEAR[key].split()
    hat = Pixels(max(map(len, rows)), len(rows))
    hat.sprite(0, 0, HEADWEAR[key], CAT_COLORS)
    return f'<g id="headwear" transform="translate({-(hat.w//2)} {-hat.h})">{hat.svg()}</g>'


def reaction(key):
    """Brief close-up after the petal lands, based on the supplied cat meme."""
    hat = '<use href="#headwear" transform="translate(16 7) scale(1.4)"/>' if key else ""
    bust = Pixels(60, 48)
    bust.sprite(0, 0, """
        .......................kk
        ......................kck
        .....................kwsk
        ...kk...............kwpsk
        ...kwkk.......kkkkkkbppsk
        ...kcwwkk..kkkbbbbkkpppsk
        ....ksppbkkkbbkkkbbkkppck
        ....kcpppkkbkckwckckkbccsk
        .....kcppkbwcwwwcwwwwwwcck
        .....ksccwwwwwwwwwwwwwwwcck
        .....kwwwwwwwwwwwwwwwwwwccsk
        ....kcwwwwwwwwwwwwwwwwwwwcck
        ...kcwwwwwwwwwwwwwwsskkkccck
        ...kwwwwwwwwwwwwwwskkgkcccsk
        ..kcwwwskkksswwwwskgkswwccsk
        ..kwwwwckwgkkswwwsccwwwwccsk
        ..kwwwwwckggkswwwwwwwwwccssk
        ..kwwwwwwcsscwwwwwwwwwccsssk
        ..kcwwwwwwwwwcpppcwwwwccssk
        ...kwwwwwwwwwwpnpwwwwcccssk
        ...kcwwwwwwwwwwnwwwwcccssk
        ....kcwwwwwwwccncccccscssk
        .....ksccwwwskkkkkkksssck
        ......kssccckwkkkkwkcccck
        .......kcccsskkkkkkkccwck
        .......kccwwskkrrrkkcwwcck
        .......kwwwwskrrrrrkcwwcck
        .......kwwwwskrrtrrkcwwwcck
        .......kwwwwwkrtttrkcwwwwcck
        ......kcwwwwwkrtttrkcwwwwwcck
        ......kcwwwwwcktttrkwwwwwwwcck
        ......kwwwwwwwskrrkswwwwwwwwcsk
        ......kwwwwwwwwskkswwwwwwwwwwcsk
        ......kwwwwwwwwwwwwwwwwwwwwwwwcskk
        .....kcwwwwwwwwwwwwwwwwwwwwwwwwssbkk
        .....kcwwwwwwwwwwwwwwwwwwwwwwwccsbbkkk
        .....kcwwwwwwwwwwwwwwwwwwwwwwccsbbkkkkkk
        .....kwwwwwwwwwwwwwwwwwwwwwwccssbbkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkkkkkkkkkkk
        ....kcwwwwwwwwwwwwwwwwcccsbbkkkkkkkkkkkkkkkkkkkkk
    """, CAT_COLORS)
    for y in (18, 20, 22):
        bust.line(8, y+1, 0, y+(y-20), "#efe2dc")
        bust.line(21, y, 30, y+(y-20), "#efe2dc")
    return f"""<g class="reaction">
<g transform="translate(-6 -4)">
<g class="flare" transform="translate(2 20)">
<circle r="18" fill="url(#gleam)"/>
<path fill="#fff" d="M-37 0L-3 -1L-8 -9L-1 -3L0 -17L1 -3L8 -10L3 -1L91 0L3 1L9 9L1 3L0 15L-1 3L-9 10L-3 1Z"/>
</g>
{bust.svg()}{hat}
</g></g>"""


def cat(w, h, key):
    x, y = w-(68 if w < 300 else 101), h-40
    rows = CAT.split()
    body, tail = Pixels(24, 25), Pixels(24, 32)
    body.sprite(0, 0, " ".join(rows[:25]), CAT_COLORS)
    tail.sprite(0, 25, " ".join(rows[25:]), CAT_COLORS)
    hat = '<use href="#headwear" transform="translate(11 4)"/>' if key else ""
    height = len(HEADWEAR[key].split()) if key else 0
    return f"""<g transform="translate({x} {y})">
<g class="back">
<g class="tail">{tail.svg()}</g>{body.svg()}{hat}
</g>
<g transform="translate(0 {-max(0, height-3)})"><g class="landing"><use href="#particle"/></g></g>
{reaction(key)}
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


# A small bitmap alphabet drawn specifically for the name.
LETTERS = {
    "D": "1111100 1100110 1100011 1100011 1100011 1100011 1100011 1100110 1111100",
    "a": "000000 000000 011110 000011 011111 110011 110011 110011 011111",
    "n": "000000 000000 111110 110011 110011 110011 110011 110011 110011",
    "g": "000000 000000 011111 110011 110011 110011 110011 110011 011111 000011 011110",
    "H": "1100011 1100011 1100011 1100011 1111111 1100011 1100011 1100011 1100011",
    "o": "000000 000000 011110 110011 110011 110011 110011 110011 011110",
    "u": "000000 000000 110011 110011 110011 110011 110011 110011 011111",
    "y": "000000 000000 110011 110011 110011 110011 110011 110011 011111 000011 011110",
    " ": "000",
}


def lettering(p, x, y, size):
    for letter in "Dang Hoang Huy":
        glyph = LETTERS[letter]
        for offset, color in [(2, "#50295a"), (1, "#ad5171"), (0, "#fff6d6")]:
            p.sprite(x, y+offset, glyph, {"1": color}, size)
        x += (len(glyph.split()[0])+1)*size + (1 if size == 3 else 0)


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
    p, glints, sky = (Pixels(w, h) for _ in range(3))
    rng = Random(505)
    for _ in range(w//4):
        x, y = rng.randrange(w), rng.randint(1, high-22)
        if x > (210 if mobile else 329) or y < 17:
            p.box(x, y, 1, 1, rng.choice(["#f9a8bb", "#bfa2d9", LIGHT]))
    for x, y, r in [(14, 11, 1), (sun-39, 12, 2), (sun+47, high-31, 2),
                    (sun-93, 13, 2), (sun-119, 10, 1)]:
        star(sky, x, y, r)
    p.disc(sun, high, 24, "#ffb478")
    p.disc(sun, high, 23, "#ffdc89")
    p.disc(sun, high, 22, "#fff4bb")
    if time == "night" and key != "mid-autumn":
        p.disc(sun+8, high-8, 20, None)
    for x, bottom, width, height in [(-9, high+3, 69, 11), (sun-157, high+6, 64, 13),
                                    (sun-100, high-9, 64, 6), (sun+40, high-17, 100, 21),
                                    (sun+12, high+6, 99, 9), (sun-68, high+8, 49, 5)]:
        cloud(p, rng, x, bottom, width, height, "#fa9489", "#ffcc94")
    birds = Pixels(w, h)
    for dx, dy in [(-53, -4), (-64, -9), (-73, -5), (-42, -13)]:
        birds.sprite(sun+dx, high+dy, "k...k .k.k. ..k..", {"k": "#633d68"})
    skyline(p, rng, sun, water)
    river(p, glints, rng, sun, water)
    bridge(p, rng, water)
    foreground(p, rng)
    effects = Pixels(w, h)
    seasonal(p, effects, key, sun, high)
    if time == "night":
        for _ in range(w//3):
            sx, sy = rng.randrange(w), rng.randrange(high-8)
            if sy < 17 or (sx > (210 if mobile else 322) and sy < high-28):
                sky.box(sx, sy, 1, 1, LIGHT)
    elif key == "mid-autumn":
        p.disc(sun-8, high-8, 4, "#ffdf99")
        p.disc(sun+6, high-4, 2, "#ffdf99")
    x, y, scale = (17, 23, 2) if mobile else (20, 22, 3)
    name = Pixels(w, h)
    lettering(name, x, y, scale)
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
{headwear(key)}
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
<g class="birds">{birds.svg()}</g>
<g class="{effect_class}">{effects.svg()}</g>
<g class="light">{sky.svg()}</g>
<g class="water">{glints.svg()}</g>
{cat(w,h,key)}
{drift(w,key)}
{waving_flag(w) if key in FLAG_DAYS else ""}
{name.svg()}
</g>
<text x="{x+12}" y="{baseline}" font-family="Consolas, monospace" font-size="{9 if mobile else 10}" font-weight="bold" fill="#fff8dc" stroke="#7d395f" stroke-width="1.3" paint-order="stroke">Da Nang, Vietnam</text>
</g>
</svg>
"""
    return tint(scene, time)
