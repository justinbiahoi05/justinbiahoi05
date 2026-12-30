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
        paths, active = {}, {}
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
                paths.setdefault(color, []).append(f"M{x} {start}h{width}v{y-start}h-{width}Z")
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
