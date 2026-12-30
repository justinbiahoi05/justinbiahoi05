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
    for draw, name, title in [(desktop, "vnc", "Remote desktop")]:
        art = Pixels(46, 42)
        draw(art)
        save(name, art, title)


if __name__ == "__main__":
    main_icons()
