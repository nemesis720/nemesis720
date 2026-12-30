"""Pixel art for PaperFin: looking down into a pond at night, a pale koi glides past the moon.

Run: python figures/paperfin.py   (needs numpy, pillow)
"""
import numpy as np

from pixel import H, W, Scene, dither, rgb

rng = np.random.default_rng(21)
POND = ["#10161a", "#141c23", "#1a252d", "#223038", "#2c3b41", "#3a4b50"]
MOON, MOON2, SHINE, SHINE2, INK = "#e9dfc0", "#c9bf9f", "#8d8f80", "#56625f", "#10161a"
PAPER = ["#f1e8d2", "#d9cfb6", "#b9b09a", "#96917f", "#726f64"]
KOI = ["#bdb49d", "#9c9583", "#7a776a", "#5a5a52", "#41443f"]
RUST = ["#8e6144", "#734936", "#58382e", "#402b27"]
PAD, PAD2, PAD3, RIM = "#24332d", "#2d3f35", "#1b2723", "#4a5b49"
s = Scene(POND[0])
MX, MY, R = 238, 55, 18                                    # the moon, lying on the water
FX, FY, TURN = 122, 80, np.radians(-17)                     # the koi and its heading

# Deep water, brighter around the moon, with slow bands of current
for y in range(H):
    for x in range(W):
        near = np.exp(-(np.hypot(x - MX, (y - MY) * 1.15) / 74) ** 1.4)
        drift = .07 * np.sin(x / 23 + y / 11 + 2 * np.sin(y / 29)) + .05 * np.sin(x / 9 - y / 17)
        s.bands(x, y, .24 + .5 * near + drift, POND)
for _ in range(34):                                        # stars on the surface
    x, y = int(rng.integers(4, W - 4)), int(rng.integers(4, H - 4))
    if np.hypot(x - MX, y - MY) > 40:
        s.dot(x, y, "#6d7a7d" if rng.random() < .75 else "#b9b9a6")

# The moon: a disc that sways a little and breaks into slices toward the bottom
for y in range(MY - R, MY + R + 1):
    low = max(0, (y - MY) / R)
    half = np.sqrt(R * R + 6 - (y - MY) ** 2)
    off = round(np.sin(y * .55) * (.6 + 2.4 * low))
    if y - MY in (9, 13, 16):                              # gaps where the water folds
        half *= .45; off += 4 if y - MY == 13 else -3
    for x in range(round(MX - half + off), round(MX + half + off) + 1):
        crater = np.hypot(x - MX + 6, y - MY + 5) < 4.3 or np.hypot(x - MX - 6, y - MY - 3) < 3.2
        s.dot(x, y, MOON2 if crater or half - abs(x - MX - off) < 1.5 else MOON)
for _ in range(42):                                        # slivers of light that broke away
    a, r = rng.uniform(0, 2 * np.pi), R + 2 + abs(rng.normal(0, 13))
    x, y, n = MX + r * 1.25 * np.cos(a), MY + r * np.sin(a), int(rng.integers(3, 10))
    for k in range(n):
        if dither(x + k, y, 1.05 - (r - R) / 34):
            s.dot(x - n / 2 + k, y, SHINE if r < R + 11 else SHINE2)


SIZE, BLOCK = .86, 1                                       # the koi's size, and how many pixels wide its blocks are


def at(u, v):
    """u runs from tail (-) to nose (+) along the koi, v across it. The body bends as it swims."""
    t = max(0, (36 - u) / 72)
    v = (v + 11 * t ** 2.4 - 2.5 * np.sin(np.pi * min(t, 1))) * SIZE   # one long, easy bend
    u = u * SIZE
    return FX + u * np.cos(TURN) - v * np.sin(TURN), FY + u * np.sin(TURN) + v * np.cos(TURN)


# Rings: a few arcs opening out behind it
for i, r in enumerate((34, 50, 70, 94)):
    for a in np.linspace(0, 2 * np.pi, 1100):
        x, y = FX + 12 + r * 1.12 * np.cos(a), FY - 4 + r * .92 * np.sin(a)
        if np.hypot(x - MX, y - MY) > R + 7 and np.sin(a * 2.5 + i * 1.7) > -.1 and dither(round(x), round(y), (.8, .6, .42, .28)[i]):
            s.dot(round(x), round(y), (SHINE2, SHINE2, "#46555a", "#3a4b50")[i])

# The koi. Every layer is a map from pixel to colour, so it can cast a shadow first
def girth(u):
    """Half the body's width at u: rounded nose, widest a third of the way back, then a long taper."""
    t = (36 - u) / 72
    if not 0 <= t <= 1:
        return 0
    return 7.6 * (1 - (1 - t / .33) ** 2) ** .46 if t < .33 else 7.6 * (1 - .74 * ((t - .33) / .67) ** 1.5)


def fan(root, tip0, tip1, bulge, side):
    """A fin: spreads from a short root to a curved edge, darker toward the tip."""
    out = {}
    for i in np.linspace(0, 1, 90):
        tip = [tip0[k] + (tip1[k] - tip0[k]) * i for k in (0, 1)]
        push = bulge * np.sin(np.pi * i)
        d = np.hypot(tip[0] - root[0], tip[1] - root[1])
        tip = [tip[k] + (tip[k] - root[k]) / d * push for k in (0, 1)]
        for q in np.linspace(0, 1, 60):
            x, y = at(root[0] + (tip[0] - root[0]) * q, root[1] + (tip[1] - root[1]) * q)
            x, y = round(x), round(y)
            out[x, y] = KOI[min(4, side + (q > .45) + (q > .8))]
    return out


PATCH = [(13.5, -1, 4, 6), (0, 3, 6, 4.5), (-6, -4.5, 5, 3), (-17, 0, 9, 4.2), (-30, 1, 3, 4)]   # u, v, length, width
layers = [
    fan((-33, 0), (-56, -5), (-51, 5), 2, 1),                                          # one closed tail
    fan((14, -5.5), (6, -17), (1, -12.5), 1.5, 1), fan((14, 5.5), (6, 16.5), (1, 12), 1.5, 2),   # small side fins, swept back
    fan((-9, 5), (-14, 8.5), (-16, 6), .5, 2),                                           # a hint of a belly fin
]
body = {}
for u in np.arange(-37, 36.5, .3):
    g = girth(u)
    for v in np.arange(-g, g + .01, .3):
        x, y = at(u, v)
        x, y = round(x), round(y)
        rim = abs(v) / max(g, .1)
        shade = 1.15 + 1.5 * (v / 7.6) + 1.1 * rim ** 4     # lit from the moon's side, rounding off at the edges
        wob = 1.6 * np.sin(u * .9 + v) + 1.2 * np.sin(v * 1.3 - u * .4)
        red = any(np.hypot((u - a) / l, (v - b) / w) < 1 + wob / 14 for a, b, l, w in PATCH)
        ramp = RUST if red else KOI
        k = int(shade + (.1 if red else .35))
        if -24 < u < 4 and abs(v + .4) < .8:                # the back fin, folded into a line
            k += 1
        body[x, y] = ramp[max(0, min(len(ramp) - 1, k))]
layers.append(body)
koi = {}
for layer in layers:
    koi.update(layer)
blocks = {}
for (x, y), c in koi.items():
    blocks.setdefault((x // BLOCK, y // BLOCK), []).append(c)
blocks = {q: max(set(c), key=c.count) for q, c in blocks.items() if len(c) >= BLOCK * BLOCK / 2}
for v in (-4.2, 4.4):                                      # small eyes at the sides of the head
    x, y = at(27.5, v); blocks[round(x) // BLOCK, round(y) // BLOCK] = INK
for u, v in ((32.5, -1.3), (32.5, 1.5)):                    # nostrils
    x, y = at(u, v); blocks[round(x) // BLOCK, round(y) // BLOCK] = KOI[2]
for dx, dy, shade in ((-6, 10, True), (0, 0, False)):      # shadow first, then the koi
    for (i, j), c in blocks.items():
        for x in range(i * BLOCK, i * BLOCK + BLOCK):
            for y in range(j * BLOCK, j * BLOCK + BLOCK):
                s.dot(x + dx, y + dy, INK if shade else c)

# Lily pads, round because we are above them
def pad(x, y, r, cut):
    for Y in range(int(y - r), int(y + r) + 6):
        for X in range(int(x - r) - 4, int(x + r) + 2):
            if np.hypot(X + 3 - x, Y - 4 - y) < r and dither(X, Y, .8):
                s.dot(X, Y, INK)
    for Y in range(int(y - r) - 1, int(y + r) + 2):
        for X in range(int(x - r) - 1, int(x + r) + 2):
            d, a = np.hypot(X - x, Y - y), np.arctan2(Y - y, X - x)
            turn = abs((a - cut + np.pi) % (2 * np.pi) - np.pi)
            if d > r or turn < .27 and d > 1.5:
                continue
            vein = abs((turn * 7 / np.pi) % 1 - .5) < .055 * r / max(d, 2) and 3 < d < r - 2
            lit = .42 + .38 * np.cos(a - np.arctan2(MY - y, MX - x))
            s.dot(X, Y, RIM if d > r - 1.1 and lit > .5 else PAD3 if vein else PAD2 if dither(X, Y, lit) else PAD)


for p in [(29, 30, 19, .5), (62, 14, 11, 2.4), (8, 66, 12, 5.4), (291, 118, 23, 3.6), (256, 137, 13, 4.9), (313, 84, 11, 2.7), (188, 143, 9, 5.2), (36, 139, 14, 5.9)]:
    pad(*p)

# One small water lily, half closed
LX, LY = 285, 112
for r, n, c, o in ((8, 7, PAPER[4], .2), (6, 6, PAPER[3], .7), (4, 5, PAPER[2], .1)):
    for i in range(n):
        a = o + i * 2 * np.pi / n
        s.poly([(LX + r * np.cos(a), LY + r * np.sin(a)), (LX + r * .55 * np.cos(a + .5), LY + r * .55 * np.sin(a + .5)), (LX, LY), (LX + r * .55 * np.cos(a - .5), LY + r * .55 * np.sin(a - .5))], c)
s.box(LX - 1, LY - 1, LX, LY, "#c48a48")

for _ in range(13):                                        # fallen pine needles
    x, y, a = rng.integers(20, W - 20), rng.integers(8, H - 8), rng.uniform(0, np.pi)
    if np.hypot(x - FX, y - FY) > 48 and np.hypot(x - MX, y - MY) > 30:
        s.line(x, y, x + round(5 * np.cos(a)), y + round(4 * np.sin(a)), c="#0d1215")
s.save("paperfin")
