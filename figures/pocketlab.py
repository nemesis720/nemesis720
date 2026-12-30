"""Pixel art for PocketLab: the experiment is still running and nobody is at the desk.

Run: python figures/pocketlab.py   (needs numpy, pillow)
"""
import numpy as np

from pixel import H, W, Scene, dither, rgb

rng = np.random.default_rng(4)
ROOM, ROOM2, INK = "#12181d", "#182026", "#0d1215"
OUT = ["#1c2731", "#283640", "#364549", "#4a5955", "#5f695f"]
HILL, TREES, FRAME, FRAME2 = "#33434a", "#223034", "#2a2623", "#3b342e"
DESK, DESK2, DESK3 = "#33291f", "#46382b", "#241d18"
SCREEN, SCREEN2, GRID = "#16232a", "#1d2f37", "#2a414a"
GLOW, GLOW2, GLOW3 = "#e8b865", "#a37b45", "#564a35"
s = Scene(ROOM)

for x in range(W):                                         # wall, a touch lighter by the window
    for y in range(112):
        if dither(x, y, .95 - np.hypot((x - 128) / 150, (y - 55) / 90)):
            s.dot(x, y, ROOM2)

# Outside: wet hills and pines, washed out by rain
X0, X1, Y0, Y1 = 40, 216, 10, 88
for x in range(X0, X1):
    for y in range(Y0, Y1):
        s.bands(x, y, (y - Y0) / 62 * (.72 + .28 * np.exp(-((x - 105) / 60) ** 2)), OUT)
    top = 60 + 5 * np.sin(x / 26 + 1) + 2 * np.sin(x / 9)
    for y in range(int(top), Y1):
        s.dot(x, y, HILL)
for x in range(X0 - 4, X1 + 6, 7):
    s.pine(x + int(rng.integers(-2, 3)), 89, int(rng.integers(14, 30)), TREES)
for x in range(X0, X1):
    for y in range(66, Y1):
        if dither(x, y, (y - 62) / 60):
            s.dot(x, y, OUT[2])
for _ in range(150):                                       # falling rain
    x, y, n = int(rng.integers(X0, X1)), int(rng.integers(Y0, Y1)), int(rng.integers(3, 8))
    for k in range(n):
        if X0 <= x - k // 3 < X1 and y + k < Y1:
            s.dot(x - k // 3, y + k, OUT[3] if y < 55 else OUT[4])
for _ in range(26):                                        # drops running down the glass
    x, y, n = int(rng.integers(X0 + 2, X1 - 2)), int(rng.integers(Y0 + 2, Y1 - 22)), int(rng.integers(5, 20))
    for k in range(n):
        x += int(rng.random() < .12) - int(rng.random() < .12)
        if k % 3:
            s.dot(x, y + k, "#7b8680" if k > n - 4 else OUT[4])
    s.dot(x, y + n, "#a3aaa0"); s.dot(x + 1, y + n, "#7b8680"); s.dot(x, y + n + 1, "#7b8680")

# Window frame, blocking anything that spilled over
s.box(0, 0, X0 - 4, 111, ROOM); s.box(X1 + 4, 0, W, 111, ROOM); s.box(0, 0, W, Y0 - 4, ROOM)
for x in range(W):
    for y in range(112):
        if not (X0 - 4 < x < X1 + 4 and Y0 - 4 < y) and dither(x, y, .8 - np.hypot((x - 128) / 150, (y - 55) / 90)):
            s.dot(x, y, ROOM2)
for x0, x1 in ((X0 - 4, X0), (97, 99), (156, 158), (X1, X1 + 4)):
    s.box(x0, Y0 - 4, x1, Y1, FRAME); s.line(x0, Y0 - 4, x0, Y1, c=FRAME2)
for y0, y1 in ((Y0 - 4, Y0), (36, 37)):
    s.box(X0 - 4, y0, X1 + 4, y1, FRAME); s.line(X0 - 4, y0, X1 + 4, y0, c=FRAME2)
s.box(X0 - 8, Y1, X1 + 8, Y1 + 4, FRAME); s.line(X0 - 8, Y1, X1 + 8, Y1, c="#5a5146")

# A shelf of books on the right
s.box(244, 44, 306, 46, DESK2); s.line(244, 47, 306, 47, c=INK)
x = 247
for i in range(13):
    w, h = int(rng.integers(3, 5)), int(rng.integers(12, 21))
    c = ["#3d4a4c", "#4a3b32", "#36443a", "#57503f", "#2f3b47"][i % 5]
    s.box(x, 44 - h, x + w - 1, 43, c); s.line(x, 47 - h, x + w - 1, 47 - h, c="#6d6a58")
    x += w + (i == 7) * 4
for i in range(5):                                         # a trailing plant
    for k in range(int(rng.integers(5, 15))):
        s.dot(300 + i + int(1.5 * np.sin(k / 2 + i)), 41 + k, "#3b4a35" if (k + i) % 3 else "#4f5f43")
s.box(299, 38, 305, 43, "#4a3b32")

# Desk
s.box(14, 106, 306, 111, DESK2); s.line(14, 106, 306, 106, c="#5b4937"); s.box(14, 111, 306, 113, DESK3)
s.box(0, 114, W, H, INK)
s.box(22, 114, 28, H, DESK3); s.box(292, 114, 298, H, DESK3)
s.box(236, 114, 291, 138, "#1c1814"); s.line(236, 126, 291, 126, c=INK); s.box(261, 119, 266, 120, DESK2); s.box(261, 131, 266, 132, DESK2)

# Monitor: a trace that is only part of the way across
MX, MY = 172, 52
s.box(MX, MY, MX + 78, MY + 46, INK); s.box(MX + 2, MY + 2, MX + 76, MY + 43, SCREEN)
s.box(MX + 35, MY + 47, MX + 43, 103, INK); s.box(MX + 25, 103, MX + 53, 105, INK)
s.box(MX + 2, MY + 2, MX + 76, MY + 6, SCREEN2)
for i, n in enumerate((17, 11)):
    s.line(MX + 6, MY + 10 + i * 3, MX + 6 + n, MY + 10 + i * 3, c="#4e6a70")
s.line(MX + 26, MY + 10, MX + 33, MY + 10, c=GLOW2)
for gx in range(MX + 7, MX + 74, 11):
    s.line(gx, MY + 17, gx, MY + 40, c=GRID)
for gy in range(MY + 17, MY + 41, 8):
    s.line(MX + 7, gy, MX + 73, gy, c=GRID)
pts = [(MX + 7 + i, MY + 29 - 11 * np.exp(-i / 48) * np.cos(i / 3.1)) for i in range(43)]
s.line(*[round(v) for p in pts for v in p], c=GLOW)
s.box(round(pts[-1][0]), round(pts[-1][1]) - 1, round(pts[-1][0]) + 1, round(pts[-1][1]) + 1, "#f4dba6")
s.dot(MX + 74, MY + 45, GLOW)

# What the screen lights: the desk, the keyboard, the sill
for x in range(150, 276):
    for y in range(106, 111):
        if dither(x, y, .95 - abs(x - 211) / 58):
            s.dot(x, y, GLOW3)
for x in range(MX - 26, MX):
    for y in range(Y1, Y1 + 5):
        if dither(x, y, (x - MX + 26) / 48):
            s.dot(x, y, GLOW3)
s.box(188, 103, 226, 105, "#20282d"); s.line(189, 103, 225, 103, c="#4a5355")
for x in range(190, 225, 3):
    s.dot(x, 104, GLOW2 if rng.random() < .3 else "#39444a")

# On the desk: the PC, papers, a mug gone cold, a lamp switched off
s.box(262, 70, 284, 105, "#171e23"); s.line(262, 70, 284, 70, c="#36424a"); s.line(262, 70, 262, 105, c="#2a343a")
s.box(266, 75, 280, 76, INK); s.box(266, 79, 280, 80, INK)
for y in range(86, 101, 3):
    s.line(266, y, 280, y, c="#0f1417")
s.dot(280, 83, GLOW); s.dot(278, 83, GLOW2)
for i, (x, w) in enumerate(((58, 34), (61, 30), (59, 32))):
    s.box(x, 104 - i * 3, x + w, 105 - i * 3, ["#3d4a4c", "#57503f", "#4a3b32"][i]); s.line(x + 2, 105 - i * 3, x + w - 1, 105 - i * 3, c="#7d7a68")
s.box(104, 105, 126, 105, "#8b8a7a"); s.line(107, 104, 128, 104, c="#6d6e63")
s.box(140, 98, 146, 105, "#5a6563"); s.line(140, 98, 146, 98, c="#36302a"); s.line(148, 100, 148, 103, c="#5a6563"); s.dot(147, 99, "#5a6563"); s.dot(147, 104, "#5a6563")
s.box(28, 104, 42, 105, INK); s.line(35, 104, 30, 82, c="#30393d", w=2); s.line(30, 82, 46, 68, c="#30393d", w=2)
s.poly([(43, 64), (50, 70), (52, 78), (40, 70)], "#30393d")

# The chair, empty and turned a little away
C, C2 = "#1f282d", "#2d393f"
s.poly([(116, 92), (149, 92), (152, 96), (150, 124), (146, 127), (119, 127), (115, 124), (113, 96)], INK)
s.poly([(118, 94), (147, 94), (150, 97), (148, 122), (145, 125), (120, 125), (117, 122), (115, 97)], C)
s.line(118, 94, 147, 94, c=C2); s.line(149, 97, 148, 121, c=GLOW3)
for y in range(99, 121, 4):
    s.line(121, y, 144, y, c="#19211f")
s.box(130, 126, 136, 131, INK); s.poly([(110, 130), (156, 130), (153, 136), (113, 136)], C); s.line(110, 130, 156, 130, c=C2)
s.box(131, 137, 135, 145, "#263035"); s.line(133, 144, 115, 149, c="#263035", w=2); s.line(133, 144, 151, 149, c="#263035", w=2)

for x in range(W):                                         # let the corners fall into the dark
    for y in range(H):
        wall = s.px[x, y] in (rgb(ROOM), rgb(ROOM2))
        if wall and dither(x, y, np.hypot((x - 165) / 178, (y - 72) / 118) * 1.7 - 1.25):
            s.dot(x, y, INK)
s.save("pocketlab")
