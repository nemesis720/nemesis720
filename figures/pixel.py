"""Small helpers shared by the pixel scenes: a 320 x 150 canvas, ordered dithering and saving."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

W, H, SCALE = 320, 150, 5
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def dither(x, y, amount):
    return amount > BAYER[int(y) % 4, int(x) % 4]


class Scene:
    def __init__(self, fill):
        self.img = Image.new("RGB", (W, H), rgb(fill))
        self.d, self.px = ImageDraw.Draw(self.img), self.img.load()

    def dot(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[int(x), int(y)] = rgb(c) if isinstance(c, str) else c

    def box(self, x0, y0, x1, y1, c):
        self.d.rectangle((x0, y0, x1, y1), fill=rgb(c))

    def line(self, *p, c, w=1):
        self.d.line(p, fill=rgb(c), width=w)

    def poly(self, pts, c):
        self.d.polygon([(round(x), round(y)) for x, y in pts], fill=rgb(c))

    def oval(self, x0, y0, x1, y1, c):
        self.d.ellipse((x0, y0, x1, y1), fill=rgb(c))

    def bands(self, x, y, v, colours):
        """Pick a colour from a ramp, v in 0..1, dithering between neighbours."""
        v = min(max(v, 0), .999) * (len(colours) - 1)
        self.dot(x, y, colours[min(int(v) + dither(x, y, v % 1), len(colours) - 1)])

    def pine(self, x, foot, h, c):
        r, tier = np.random.default_rng(int(x * 31 + foot * 7 + h)), max(3, h // 6)
        for i in range(h):
            half = i * .21 + (i % tier) / tier * h * .085
            for k in range(-int(half + r.integers(0, 2)), int(half + r.integers(0, 2)) + 1):
                self.dot(x + k, foot - h + i, c)

    def save(self, name):
        big = self.img.resize((W * SCALE, H * SCALE), Image.NEAREST)
        m = Image.new("L", (big.width * 2, big.height * 2), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), 36, fill=255)
        big.putalpha(m.resize(big.size, Image.LANCZOS))
        big.save(Path(__file__).parent / f"{name}.webp", lossless=True)
