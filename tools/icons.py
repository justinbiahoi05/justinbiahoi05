"""Small pixel illustrations for the projects and links in the README."""
from pathlib import Path

from river import GOLD, INK, LIGHT, SHADOW, Pixels, star

PAPER = "#ffe6ba"
LILAC = "#a993c7"
PINK = "#ff7895"
MINT = "#65e0c4"
BLUE = "#5770ba"


def panel(p, x, y, w, h, base, highlight, shadow):
    p.box(x+2, y, w-4, h, INK)
    p.box(x, y+2, w, h-4, INK)
    p.box(x+1, y+1, w-2, h-2, INK)
    p.box(x+2, y+2, w-4, h-4, base)
    p.box(x+2, y+2, w-4, 1, highlight)
    p.box(x+2, y+3, 1, h-6, highlight)
    p.box(x+w-4, y+3, 2, h-5, shadow)
    p.box(x+3, y+h-4, w-5, 2, shadow)


def desktop(p):
    panel(p, 3, 29, 31, 9, PAPER, LIGHT, LILAC)
    p.box(7, 33, 10, 1, SHADOW)
    p.box(22, 33, 2, 1, BLUE)
    panel(p, 2, 5, 33, 26, PAPER, "#ffffff", LILAC)
    panel(p, 6, 9, 23, 17, BLUE, LILAC, "#4164a4")
    p.box(8, 16, 19, 6, PINK)
    p.disc(20, 18, 3, "#ffe190")
    for i in range(19):
        y = min(abs(i-4)+16, abs(i-15)+19, 21)
        p.box(i+8, y, 1, 24-y, "#543f88")
    p.box(9, 12, 5, 1, LIGHT)
    p.box(9, 13, 2, 1, LIGHT)
    p.box(7, 27, 4, 1, SHADOW)
    panel(p, 25, 16, 15, 23, "#575685", "#a6aede", SHADOW)
    p.box(28, 20, 9, 14, MINT)
    p.box(28, 29, 9, 5, "#3eada9")
    p.box(31, 35, 3, 1, LIGHT)
    p.sprite(29, 22, "k....... kkk..... kwkk.... kwwkk... kwwwkk.. kwwwwkk. kwwkkkkk kkkkwk.. k..kkwk. ....kkk.", {"k": INK, "w": LIGHT})
    star(p, 38, 9, 2, GOLD)


def recorder(p):
    panel(p, 10, 5, 21, 11, PAPER, LIGHT, LILAC)
    p.box(14, 9, 13, 4, INK)
    panel(p, 2, 14, 13, 10, BLUE, LILAC, SHADOW)
    panel(p, 7, 11, 28, 23, "#fc6572", "#ffbb88", "#ab3762")
    panel(p, 11, 15, 17, 14, SHADOW, BLUE, INK)
    p.sprite(17, 18, "w..... www... wwwww. wwwwww wwwww. www... w.....", {"w": LIGHT})
    panel(p, 30, 14, 10, 17, "#837db9", LILAC, SHADOW)
    p.box(36, 17, 2, 10, "#87d5da")
    p.box(12, 30, 9, 1, SHADOW)
    p.box(11, 33, 17, 2, INK)
    p.box(15, 35, 10, 2, INK)
    p.box(17, 35, 6, 1, LILAC)
    p.disc(5, 7, 3, INK)
    p.disc(5, 7, 2, "#ff445d")
    p.box(4, 6, 1, 1, LIGHT)
    star(p, 36, 6, 2, GOLD)


def food(p):
    panel(p, 5, 11, 27, 27, "#64c99c", "#a1ffd1", "#40918a")
    panel(p, 7, 5, 23, 9, PAPER, LIGHT, GOLD)
    p.box(9, 9, 19, 1, "#c77a65")
    p.box(10, 16, 17, 15, LIGHT)
    for i in (0, 2, 3, 5, 8, 10, 12, 13):
        p.box(12+i, 19, 1, 9, SHADOW)
    p.line(28, 28, 36, 36, INK, 5)
    p.line(30, 30, 37, 37, GOLD, 2)
    for r, c in [(10, INK), (8, "#abf4df"), (6, MINT)]:
        p.disc(26, 24, r, c)
    p.line(21, 24, 24, 27, SHADOW, 2)
    p.line(24, 27, 30, 21, SHADOW, 2)
    p.box(23, 17, 5, 1, LIGHT)
    star(p, 36, 9, 2, GOLD)


def save(name, art, title):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{art.w*4}" height="{art.h*4}" viewBox="0 0 {art.w} {art.h}" shape-rendering="crispEdges">
<title>{title}</title>
{art.svg()}
</svg>
"""
    path = Path(__file__).resolve().parents[1] / "assets" / "pixels" / (name + ".svg")
    path.parent.mkdir(exist_ok=True)
    path.write_text(svg, encoding="utf-8", newline="\n")


def main_icons():
    for draw, name, title in [(desktop, "vnc", "Remote desktop"), (recorder, "recorder", "Camcorder"),
                              (food, "safebite", "Food label scanner")]:
        art = Pixels(46, 42)
        draw(art)
        save(name, art, title)
    for name, title, rows, base, shadow in [
        ("portfolio", "Folder", "..kkkkk........ .kyyyyyk....... .kyyyyyykkkkkk. .kyyyyyyyyyyyk. .kykkkkkkkkkkk. .kkyyyyyyyyyyyk .kkywwwwwwwwwyk .kkyyyyyyyyyyyk .kkyyyyyyyyyyyk .kkyyyyyyyyyyyk .kkyyyyyyyyyyyk .kksssssssssssk ..kkkkkkkkkkkk.", GOLD, "#ec815f"),
        ("resume", "Document", "..kkkkkkkk..... ..kyyyyyykk.... ..kyyyyyyskk... ..kyyyyyysysk.. ..kyyyyyysssk.. ..kykkkkkkyyk.. ..kyyyyyyyyyk.. ..kykkkkkkyyk.. ..kyyyyyyyyyk.. ..kykkkkyyyyk.. ..kyyyyyyyyyk.. ..kyyyyyyyyyk.. ..ksssssssssk.. ..kkkkkkkkkkk..", PAPER, LILAC),
        ("email", "Envelope", "............... .kkkkkkkkkkkkk. kyyyyyyyyyyyyyk kkkwwwwwwwwwkkk kykkwwwwwwwkkyk kyykkwwwwwkkyyk kyyykkwwwkkyyyk kyyyykkkkkyyyyk kyyyyyysyyyyyyk kyyyyyyyyyyyyyk kyyyyyyyyyyyyyk ksssssssssssssk .kkkkkkkkkkkkk.", PINK, "#be557c"),
    ]:
        art = Pixels(16, 16)
        art.sprite(0, 1, rows, {"k": INK, "w": LIGHT, "y": base, "s": shadow})
        save(name, art, title)

def document(p):
    panel(p, 5, 7, 24, 31, BLUE, LILAC, SHADOW)
    panel(p, 10, 3, 24, 31, PAPER, LIGHT, LILAC)
    for y in range(10, 25, 4):
        p.box(15, y, 13, 2, BLUE)
    p.line(22, 31, 36, 17, INK, 7)
    p.line(23, 32, 37, 18, GOLD, 5)
    p.line(23, 32, 37, 18, LIGHT, 2)
    p.line(36, 18, 38, 16, PINK, 5)
    p.box(21, 36, 3, 3, INK)


def lock(p):
    for r, color in [(12, INK), (10, PAPER), (7, INK), (5, None)]:
        p.disc(21, 15, r, color)
    panel(p, 5, 15, 33, 23, MINT, LIGHT, "#37988b")
    p.disc(21, 24, 4, SHADOW)
    p.box(19, 25, 5, 7, SHADOW)
    star(p, 36, 7, 3, GOLD)


def reports(p):
    panel(p, 3, 6, 36, 30, LILAC, LIGHT, BLUE)
    for x, height, color in [(8, 8, MINT), (16, 13, GOLD), (24, 18, PINK)]:
        p.box(x, 31-height, 7, height, INK)
        p.box(x+1, 32-height, 5, height-2, color)
    p.sprite(25, 2, ".kk.kk. kppkppk kwppppk .kpppk. ..kpk.. ...k...", {"p": PINK, "w": LIGHT, "k": INK}, 2)


def news(p):
    panel(p, 3, 7, 37, 29, LILAC, PAPER, BLUE)
    panel(p, 3, 4, 31, 32, PAPER, LIGHT, LILAC)
    p.box(8, 9, 21, 3, SHADOW)
    p.box(8, 15, 10, 9, PINK)
    for i in range(3):
        p.box(20, 15+i*4, 9, 2, SHADOW)
    p.box(8, 27, 21, 2, SHADOW)


def storage(p):
    for y in (3, 14, 25):
        panel(p, 5, y, 32, 13, BLUE, LILAC, SHADOW)
        p.box(10, y+5, 9, 2, INK)
        p.box(25, y+5, 3, 3, GOLD)
        p.box(30, y+5, 3, 3, MINT)


def farm(p):
    p.sprite(4, 2, """
      ...........kkkkkk
      .kkkkkk...kgggggk
      .kwggggk.kggwgggk
      .kggwgggkggwgggk
      ..kggwggkgwgggk
      ...kkgggkgkkkk
      .....kkkgk
      .......kgk
      .......kgk
      ..kkkkkkkkkkkkkk
      ..kwwwwwwwwwwwwk
      ..kooooooooooook
      ..kkkkkkkkkkkkkk
      ...kkoooooooobbk
      ....kooooooobbk
      ....kooooooobbk
      .....kooooobbk
      .....kkkkkkkkk
    """, dict(g=MINT, k=INK, w=LIGHT, o=GOLD, b="#e3694f"), 2)


def trash(p):
    panel(p, 8, 8, 26, 30, "#5fbb94", MINT, "#388277")
    panel(p, 14, 3, 14, 9, BLUE, LILAC, SHADOW)
    panel(p, 5, 8, 32, 9, MINT, LIGHT, BLUE)
    for x in range(14, 30, 6):
        p.box(x, 20, 2, 11, SHADOW)
    star(p, 37, 24, 3, GOLD)


def work(p):
    panel(p, 12, 4, 18, 13, GOLD, LIGHT, "#c25947")
    p.box(17, 9, 8, 5, None)
    panel(p, 2, 11, 38, 26, "#c5694f", PAPER, "#733650")
    panel(p, 2, 11, 38, 13, "#eb9654", PAPER, "#b45442")
    for x in (9, 27):
        panel(p, x, 19, 7, 10, GOLD, LIGHT, GOLD)


def study(p):
    panel(p, 9, 13, 25, 20, BLUE, LIGHT, SHADOW)
    for x in range(42):
        v = (21-abs(x-21))//2
        p.box(x, 14-v, 1, v*2+3, INK)
        p.box(x, 16-v, 1, max(0, v*2-2), "#685697")
    p.line(21, 14, 37, 19, GOLD, 2)
    p.box(37, 19, 2, 12, GOLD)
    p.box(36, 29, 4, 6, GOLD)
    p.disc(21, 14, 2, PAPER)


def extra_icons():
    for draw in [document, lock, reports, news, storage, farm, trash, work, study]:
        art = Pixels(46, 42)
        draw(art)
        save(draw.__name__, art, draw.__name__.title())

def skill(name, tint, rows):
    art = Pixels(20, 18)
    art.sprite(2, 1, rows, dict(k=INK, w=LIGHT, b="#2364ad", c="#14bada", d="#245389",
                               y="#ffcb39", r="#ea5c39", g="#55ca8c", o="#ff9136"))
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="192" height="166" viewBox="0 0 96 83">
<title>{name}</title>
<rect width="96" height="77" rx="7" fill="{tint}"/>
<g transform="translate(18 3) scale(3)" shape-rendering="crispEdges">{art.svg()}</g>
<text x="48" y="66" text-anchor="middle" font-family="Consolas,monospace" font-weight="bold" font-size="14" fill="{INK}">{name}</text>
</svg>
"""
    path = Path(__file__).resolve().parents[1] / "assets/pixels" / (name.lower() + ".svg")
    path.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main_icons()
    extra_icons()
    skill("Flutter", "#d3edff", ".........ccccc ........ccccc .......ccccc ......ccccc .....ccccc ....ccccc ...ccccc ..ccccc..ccccc ...ccc..ccccc ....c..ccccc ......bbbbb .....bbbbb ......ddddd .......ddddd ........ddddd .........ddddd")
    skill("Dart", "#c6f0f2", ".....cccccc ....cccccccc ...cccccccccc ..cccccccccccc ..bddddddddccc ..bbdddddddbcc ..bbbddddddbbc ..bbbbdddddbbb ..bbbbbddddbbb ..bbbbbbdddbbb ...bbbbbbddbbb ....bbbbbbbdbb .....bbbbbbbbb ......bbbbbbbb ..........bbbb")
    skill("Android", "#d7f5db", ".k............k ..k..........k ...k........k ....kkkkkkkk ...kggggggggk ..kggggggggggk .kggggggggggggk .kggkkggggkkggk kgggkkggggkkgggk kggggggggggggggk kkkkkkkkkkkkkkkk .kggggggggggggk .kggggggggggggk ..kkkkkkkkkkkk")
    skill("Java", "#ffe6ce", ".........r .......rr ......rr..r .....rr.rr ......rrr .......r ..bbbbbbbbbbb ..bwwwwwwwwwbbb ..bwwwwwwwwwb.b ..bwwwwwwwwwbbb ...bwwwwwwwb ....bbbbbbb .bbbbbbbbbbbbb ...bbbbbbbbb")
    skill("Python", "#fff0be", ".....bbbbbb ....bbbbbbbb ....bwbbbbbb ....bbbbbbbb ........bbbb .bbbbbbbbbbby bbbbbbbbbbbyyy bbbbbbyyyyyyyy bbbbyyyyyyyyyy .bbyyyyyyyyyy ...yyyyy ...yyyyyyyyy ...yyyyyywyy ...yyyyyyyyy ....yyyyyyy")
    skill("MySQL", "#d9e4fa", "....kkkkkkkk ..kkcccccccckk .kccwwwwwccccck .kcccccccccccck .bkkcccccccckkb .bbbkkkkkkkkbbb .bcbbbbbbbbbbcb .bbbccccccccbbb .bbbkkkkkkkkbbb .bcbbbbbbbbbbcb .bcbccccccccbcb .bbbccccccccbbb ..bbkkkkkkkkbb ....bbbbbbbb")
    skill("Firebase", "#ffe1d3", "....o ....oo.....y ....ooo...yy ....oooo.yyy ...oooorryyyy ...ooorrryyyy ...oorrryyyyy ...orrryyyyyy ..orrryyyyyyyy ..rrryyyyyyyyy ..rryyyyyyyyyy ..ryyyyyyyyyyy ....yyyyyyyy .....yyyyyy .......yy")
    skill("Git", "#ffdadf", ".......rr ......rrrr .....rkrrrr ....rrrkrrrr ...rrrrkkrrrr ..rrrrrkkkrrrr .rrrrrrkrrkrrrr rrrrrrrkrrkkrrrr rrrrrrrkrrkkrrrr .rrrrrrkrrrrrrr ..rrrrrkrrrrrr ...rrrkkkrrrr ....rrkkkrrr .....rrrrrr ......rrrr .......rr")
