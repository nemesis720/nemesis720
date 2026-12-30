"""Pixel art for Pinehold: a lake in the pines just before dark, drawn on a 320 x 150 grid.

Run: python figures/pinehold.py   (needs numpy, pillow)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

W, H, SCALE = 320, 150, 5
rng = np.random.default_rng(7)

# The whole picture uses these colours only
SKY = ["#141b24", "#1b2530", "#25323c", "#334349", "#475653", "#626a5c", "#867c62", "#a98f68"]
FAR, MID, NEAR = "#3a494c", "#2b393c", "#1f2b2d"
FOG, GROUND, GRASS, GRASS2 = "#4d5b56", "#1c2622", "#2b382b", "#3b4a35"
INK, ROOF, WOOD, GLOW, GLOW2, SMOKE = "#10161a", "#20272c", "#3a2e27", "#e8b865", "#c48a48", "#56605d"
WATER, SHINE = "#1a242c", "#77796a"

rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
px = img.load()


def dot(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        px[int(x), int(y)] = rgb(c)


def dither(x, y, amount):
    return amount > BAYER[int(y) % 4, int(x) % 4]


def ridge(base, waves, seed):
    """A skyline: a few sines plus stepped noise."""
    r, x = np.random.default_rng(seed), np.arange(W)
    y = base + sum(a * np.sin(x / p + r.uniform(0, 6)) for a, p in waves)
    return np.round(y + np.repeat(r.integers(-1, 2, W // 3 + 1), 3)[:W]).astype(int)


def pine(x, foot, h, c, lit=None):
    """Stacked, slightly ragged boughs; `lit` tints the side facing the light."""
    r = np.random.default_rng(int(x * 31 + foot * 7 + h))
    tier = max(4, h // 6)
    for i in range(h):
        y = foot - h + i
        half = i * .21 + (i % tier) / tier * h * .085
        l, rr = int(half + r.integers(0, 2)), int(half + r.integers(0, 2))
        for k in range(-l, rr + 1):
            dot(x + k, y, lit if lit and k > rr - 1 - (h > 40) and i > 3 and r.random() < .75 else c)
    for y in range(foot, foot + max(2, h // 14)):
        for k in range(-(h // 45), h // 45 + 1):
            dot(x + k, y, INK)


# Sky: bands blended with an ordered dither, brightest low on the right
for y in range(100):
    for x in range(W):
        v = (y / 92) ** 1.5 * (len(SKY) - 1) * (.70 + .30 * np.exp(-((x - 214) / 105) ** 2))
        k = min(int(v), len(SKY) - 2)
        dot(x, y, SKY[k + dither(x, y, v - k)])
for _ in range(46):
    x, y = rng.integers(0, W), int(rng.random() ** 1.6 * 44)
    dot(x, y, "#6d7a7d" if rng.random() < .75 else "#b9b9a6")
for cx, cy, w in [(70, 38, 44), (110, 43, 30), (262, 31, 38), (180, 55, 46), (286, 58, 26)]:   # thin clouds
    for i, (dy, k) in enumerate([(0, .55), (1, 1), (2, .7)]):
        o = int(rng.integers(-5, 6))
        for x in range(int(cx - w * k / 2) + o, int(cx + w * k / 2) + o):
            if dither(x, cy + dy, .8):
                dot(x, cy + dy, SKY[2] if cy < 50 else SKY[3])

# Mountains, then forest standing in fog
for x, y0 in enumerate(ridge(70, [(9, 34), (5, 13), (2, 5)], 5)):
    for y in range(y0, 112):
        dot(x, y, FAR)
    if y0 < 66:
        for y in range(y0, y0 + (66 - y0) // 2 + 1):
            if dither(x, y, .55):
                dot(x, y, SKY[5])
for x in range(W):
    for y in range(80, 112):
        if dither(x, y, (y - 80) / 26):
            dot(x, y, FOG)
back = ridge(97, [(3, 40), (2, 15)], 9)
for x in range(0, W, 5):
    pine(x + int(rng.integers(-1, 2)), back[x] + 5, int(rng.integers(13, 23)), MID)
for x, y0 in enumerate(back):
    for y in range(y0 + 3, 118):
        dot(x, y, MID)
for x in range(W):
    for y in range(98, 116):
        if dither(x, y, (y - 99) / 34):
            dot(x, y, FOG)

# Taller pines along the far shore, leaving a gap in the middle for the view
SHORE = 112
for x, h in [(6, 40), (17, 33), (29, 45), (41, 30), (52, 37), (65, 26), (77, 31), (90, 20), (101, 15),
             (222, 17), (233, 24), (244, 20), (256, 33), (268, 28), (281, 42), (294, 34), (306, 47), (317, 38)]:
    pine(x, SHORE - 1, h, NEAR, "#2b3a37")
for x in range(W):
    for y in range(SHORE - 3 + int(np.sin(x / 9) > .3), SHORE + 1):
        dot(x, y, NEAR)

# One small cabin with the light on
cx = 208
d.rectangle((cx, 105, cx + 11, 110), fill=rgb(WOOD))
for i in range(4):
    d.line((cx - 2 + i, 104 - i, cx + 13 - i, 104 - i), fill=rgb(ROOF))
d.line((cx + 9, 98, cx + 9, 101), fill=rgb(ROOF))
d.rectangle((cx + 2, 107, cx + 4, 108), fill=rgb(GLOW)); dot(cx + 8, 107, GLOW); dot(cx + 8, 108, GLOW2)
for i in range(26):
    x, y = cx + 9 + 1.6 * np.sin(i / 4) + i * .22, 96 - i
    for k in range(0, 1 + i // 9):
        if dither(x + k, y, .8 - i / 36):
            dot(x + k, y, SMOKE)

# The lake: everything above, upside down, darker and broken by ripples
above = np.array(img)
for y in range(SHORE + 1, H):
    depth = y - SHORE
    shift = int(round(np.sin(y * 1.7) * (.4 + depth / 16)))
    for x in range(W):
        c = tuple(int(v) for v in above[max(0, SHORE - int(depth * 1.55)), min(W - 1, max(0, x + shift))])
        dim = .22 + depth / 90
        dot(x, y, WATER if dither(x, y, dim) else "#%02x%02x%02x" % c)
for _ in range(60):                                        # calm streaks where the sky is brightest
    y = SHORE + 3 + int(rng.random() ** 1.3 * 30)
    x, n = int(rng.normal(165, 48)), int(rng.integers(4, 9 + (y - SHORE) // 3))
    for k in range(n):
        if dither(x + k, y, .55):
            dot(x + k, y, SHINE if y < SHORE + 16 else FOG)
for i in range(13):                                        # the window, trembling on the water
    if i % 3 != 2:
        x = cx + 2 + int(round(np.sin(i * 1.9) * (i / 7)))
        for k in range(3 if i < 8 else 2):
            dot(x + k, SHORE + 3 + i, GLOW2 if i < 6 else "#7d6040")
for x in range(W):                                         # mist lying on the far edge
    for y in range(SHORE - 4, SHORE + 4):
        if dither(x, y, .42 - abs(y - SHORE) / 10 + .14 * np.sin(x / 23)) and not cx - 3 < x < cx + 14:
            dot(x, y, FOG)

# Our side: a dark grassy bank and the nearest pines
bank = ridge(141, [(3, 48), (1, 11)], 12) - (np.abs(np.arange(W) - 160) / 160 * 9).astype(int)
for x, y0 in enumerate(bank):
    for y in range(y0, H):
        dot(x, y, GROUND)
for _ in range(900):
    x = int(rng.integers(0, W)); y = int(rng.integers(bank[x], H))
    lean = int(rng.integers(0, 2))
    for k in range(int(rng.integers(2, 7))):
        dot(x + (k > 2) * lean, y - k, GRASS if rng.random() < .75 else GRASS2 if k > 1 else GROUND)
for x, foot, h in [(-2, 156, 134), (25, 156, 92), (47, 153, 50), (322, 158, 122), (299, 156, 74), (280, 152, 38)]:
    pine(x, foot, h, INK, "#18211f")
for x in range(W):
    e = min(x, W - 1 - x)
    for k in range(max(0, int(6 - e / 11 + rng.integers(-1, 4)))):
        dot(x, H - 1 - k, INK)

big = img.resize((W * SCALE, H * SCALE), Image.NEAREST)
mask = Image.new("L", (W * SCALE * 2, H * SCALE * 2), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), 36, fill=255)
big.putalpha(mask.resize(big.size, Image.LANCZOS))
big.save(Path(__file__).parent / "pinehold.webp", lossless=True)
