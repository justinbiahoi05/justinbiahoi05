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
