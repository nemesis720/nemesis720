"""Pixel art for PaperFin: a paper fish crossing a moonlit pond.

Run: python figures/paperfin.py   (needs numpy, pillow)
"""
import numpy as np

from pixel import H, W, Scene, dither, rgb

rng = np.random.default_rng(11)
SKY = ["#131a23", "#1a242e", "#24313a", "#304046"]
FAR, NEAR, INK = "#2a383c", "#1c282b", "#10161a"
POND = ["#2c3b41", "#223038", "#1a252d", "#141c23"]
MOON, MOON2, SHINE, SHINE2 = "#e9dfc0", "#c9bf9f", "#8d8f80", "#56625f"
PAPER = ["#f1e8d2", "#d9cfb6", "#b9b09a", "#96917f", "#726f64"]
SHORE = 50
s = Scene(SKY[0])
MX, MY, R = 214, 22, 9

for y in range(SHORE):
    for x in range(W):
        s.bands(x, y, y / 62 + .42 * np.exp(-np.hypot(x - MX, (y - MY) * 1.2) / 26), SKY)
for _ in range(34):
    x, y = int(rng.integers(0, W)), int(rng.random() ** 1.4 * 34)
    if np.hypot(x - MX, y - MY) > 24:
        s.dot(x, y, "#6d7a7d" if rng.random() < .7 else "#b9b9a6")
s.oval(MX - R, MY - R, MX + R, MY + R, MOON)
for x, y, r in ((-3, -2, 2), (3, 3, 2)):
    s.oval(MX + x - r, MY + y - r, MX + x + r, MY + y + r, MOON2)
for x in range(-2, W + 4, 5):
    s.pine(x + int(rng.integers(-1, 2)), SHORE, int(9 + 6 * abs(np.sin(x / 47)) + rng.integers(0, 6)), FAR)
for x in list(range(-2, 62, 9)) + list(range(268, W + 6, 9)):
    s.pine(x, SHORE + 1, int(rng.integers(17, 32)), NEAR)

# The pond, darkening toward us
for y in range(SHORE, H):
    for x in range(W):
        s.bands(x, y, (y - SHORE) / 88 + .05 * np.sin(x / 31 + y / 7), POND)
for x in range(W):                                         # trees on the water, then mist on the edge
    for y in range(SHORE + 1, SHORE + 17):
        c = s.px[(x + int(round(np.sin(y * 1.6)))) % W, max(0, 2 * SHORE - y)]
        if c in ((0x2a, 0x38, 0x3c), (0x1c, 0x28, 0x2b)) and dither(x, y, .8 - (y - SHORE) / 22):
            s.dot(x, y, NEAR)
    for y in range(SHORE - 3, SHORE + 3):
        if dither(x, y, .5 - abs(y - SHORE) / 7 + .15 * np.sin(x / 19)):
            s.dot(x, y, "#46555a")
for y in range(SHORE + 2, H - 6):                          # the moon's path
    t = (y - SHORE) / (H - SHORE)
    for _ in range(3 if y % 2 else 1):
        c, n = MX + rng.normal(0, 2 + 13 * t), int(rng.integers(2, 6 + int(12 * t)))
        for k in range(n):
            if dither(c + k, y, .95 - .55 * t):
                s.dot(c - n / 2 + k, y, MOON if t < .1 else MOON2 if t < .3 and rng.random() < .6 else SHINE if t < .62 else SHINE2)
for _ in range(38):                                        # quiet water elsewhere
    y = int(rng.integers(SHORE + 8, H - 8)); x, n = int(rng.integers(0, W)), int(rng.integers(4, 16))
    for k in range(n):
        if dither(x + k, y, .5):
            s.dot(x + k, y, "#34444a")

# The fish: a few flat folds
FX, FY, Z = 122, 92, 1.5
P = dict(nose=(30, 0), top=(6, -15), back=(-15, -1), low=(3, 9), mid=(7, -3), up=(-34, -13), down=(-31, 9), notch=(-25, -1), fin=(-9, -21), root=(-4, -8), flap=(-8, 6), hip=(-2, 0))
folds = [(("back", "up", "notch"), 1), (("back", "down", "notch"), 3), (("top", "fin", "root"), 2),
         (("nose", "top", "mid"), 0), (("top", "back", "mid"), 1), (("back", "low", "mid"), 3), (("low", "nose", "mid"), 2), (("mid", "hip", "flap"), 4)]
at = lambda n, flip=1: (FX + P[n][0] * Z, FY + (P[n][1] if flip == 1 else 18 - P[n][1] * .8) * Z)
WL = round(FY + 4 * Z)                                      # where paper meets water

for i, (rx, ry) in enumerate(((58, 9), (76, 14), (97, 20))):   # rings spreading behind it
    for a in np.linspace(0, 2 * np.pi, 700):
        x, y = FX - 6 - i * 5 + rx * np.cos(a), WL + 1 + ry * np.sin(a)
        if dither(x, y, (.85, .5, .28)[i]) and np.sin(a * 3 + i * 2) > -.75:
            s.dot(round(x), round(y), SHINE if i == 0 else SHINE2)
mirror = Scene("#000000")
for names, shade in folds:
    mirror.poly([(at(n)[0], 2 * WL - at(n)[1]) for n in names], PAPER[min(4, shade + 1)])
dim = {"#d9cfb6": "#7c8078", "#b9b09a": "#6a716c", "#96917f": "#56605f", "#726f64": "#434f51"}
dim = {tuple(int(k[i:i + 2], 16) for i in (1, 3, 5)): v for k, v in dim.items()}
for y in range(int(WL) + 1, H):
    off = int(round(np.sin(y * 1.35) * (.6 + (y - WL) / 14)))
    for x in range(W):
        c = mirror.px[min(W - 1, max(0, x + off)), y]
        if c in dim and dither(x, y, 1.0 - (y - WL) / 40):
            s.dot(x, y, dim[c])
water = s.img.crop((0, WL + 1, W, H))
for names, shade in folds:
    s.poly([at(n) for n in names], PAPER[shade])
for a, b, c in (("top", "mid", PAPER[0]), ("mid", "nose", PAPER[3]), ("back", "mid", PAPER[2]), ("back", "notch", PAPER[4])):   # creases
    s.line(*[round(v) for v in (*at(a), *at(b))], c=c)
s.img.paste(water, (0, WL + 1))                             # the hull sits below the surface
for x in range(W):                                         # a dark wet line under the paper
    if s.px[x, WL] in [rgb(c) for c in PAPER]:
        s.dot(x, WL + 1, INK if dither(x, 0, .8) else SHINE2)

# Lily pads and reeds, kept to the corners
for x, y, r in ((262, 128, 13), (286, 119, 9), (246, 139, 8), (38, 74, 7), (300, 137, 12)):
    s.oval(x - r, y - r // 3, x + r, y + r // 3, "#24332d"); s.line(x - r + 2, y - r // 3, x + r - 3, y - r // 3, c="#3b4a3c")
    s.poly([(x, y), (x + r, y - 2), (x + r, y + 1)], POND[2])
for i in range(30):
    left = i < 19
    x = int(rng.integers(-2, 46)) if left else int(rng.integers(296, W + 2))
    h, lean = int(rng.integers(26, 78) * (1 - abs(x if left else W - x) / 90)), rng.uniform(-.1, .22) * (1 if left else -1)
    for k in range(h):
        X = x + lean * k * k / max(h, 1)
        s.dot(X, H - 1 - k, INK if i % 3 else "#1f2c28")
        if k < h * .5:
            s.dot(X + 1, H - 1 - k, INK)
    if i % 4 == 0:
        s.box(int(X) - 1, H - h, int(X) + 1, H - h + 7, "#2e2822")
for x in range(W):
    e = min(x, W - 1 - x)
    for k in range(max(0, int(7 - e / 9 + rng.integers(-1, 3)))):
        s.dot(x, H - 1 - k, INK)
s.save("paperfin")
