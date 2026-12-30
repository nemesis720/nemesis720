"""Draws the README figures for the papers and projects, in light and dark.

Run: python figures/papers.py   (needs numpy, scikit-learn, contourpy)
The numbers in deviation() are Tables 14 and 17 of arXiv:2612.43314.
Everything else is a toy example or a diagram.
"""
from pathlib import Path

import numpy as np
from contourpy import contour_generator
from sklearn.datasets import make_moons
from sklearn.ensemble import StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier

HERE = Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", grid="#d1d9e0", a="#1a7f5a", b="#b0307c", bg="#ffffff"),
    "dark": dict(ink="#e6edf3", soft="#9198a1", grid="#30363d", a="#4cc38a", b="#f07ab8", bg="#0d1117"),
}


def line(points, close=False):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")


def path(d, stroke, width=1.5, extra=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="none" {extra}/>'


def dot(x, y, fill, r=5, stroke="none"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def text(x, y, s, fill, size=17, anchor="start", font=SANS, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" '
            f'font-family="{font}" text-anchor="{anchor}" {extra}>{s}</text>')


def research_map(c):
    """Topics on the left, subtopics in the middle, papers and projects on the right."""
    X1, X2, X3 = 0, 208, 460
    topics = {"Geometry of learning": 74, "Machine learning": 190, "Language": 266, "Logic": 326}
    subs = {
        "SGD and flat minima": (34, "Geometry of learning"),
        "Fisher information": (74, "Geometry of learning"),
        "Curvature estimates": (114, "Geometry of learning"),
        "Stacked ensembles": (170, "Machine learning"),
        "Model comparison": (210, "Machine learning"),
        "Text to SQL": (250, "Language"),
        "Low-precision LLMs": (286, "Language"),
        "Paraconsistency": (326, "Logic"),
    }
    works = {  # y, finished?, subtopics
        "Preprint, June 2026": (34, 1, ["SGD and flat minima", "Fisher information"]),
        "Preprint, Dec 2026": (74, 1, ["SGD and flat minima", "Fisher information", "Curvature estimates"]),
        "The MAD paper": (114, 0, ["Curvature estimates", "Fisher information"]),
        "Diabetes, 2024": (170, 1, ["Stacked ensembles"]),
        "Heart disease, 2024": (210, 1, ["Model comparison"]),
        "SQL review, 2026": (250, 1, ["Text to SQL"]),
        "BADDIE GPT": (286, 0, ["Low-precision LLMs"]),
        "Paraconsistent systems": (326, 0, ["Paraconsistency"]),
    }
    out = []

    def link(x0, y0, x1, y1, col):
        m = (x0 + x1) / 2
        out.append(path(f"M{x0} {y0}C{m} {y0} {m} {y1} {x1} {y1}", col, 1.5))

    for y, t in subs.values():
        link(X1 + 170, topics[t], X2 - 8, y, c["grid"])
    for y, done, ss in works.values():
        for s in ss:
            link(X2 + 162, subs[s][0], X3 - 14, y, c["a"] if done else c["b"])
    for t, y in topics.items():
        out.append(text(X1, y + 5, t, c["ink"], 15.5, extra='font-weight="600"'))
    for s, (y, _) in subs.items():
        out.append(text(X2, y + 5, s, c["ink"], 15.5))
    for w, (y, done, _) in works.items():
        out.append(dot(X3 - 8, y, c["a"] if done else c["bg"], 5, c["a"] if done else c["b"]))
        out.append(text(X3 + 4, y + 5, w, c["ink"], 15.5))
    return 640, 350, out


def deviation(c):
    """How far the generalized eigenvalues sit from 1, one dot per measurement."""
    rows = [
        (58, "Full Fisher", "a", [0.01439, 0.01406, 0.01330]),
        (92, "Diagonal", "b", [167.73, 158.96, 159.09]),
        (126, "Diagonal, rescaled", "b", [1.331, 1.200, 1.058]),
        (204, "Full Fisher", "a", [0.067042, 0.068064, 0.071332, 0.063593, 0.066851, 0.073367]),
        (238, "Diagonal", "b", [0.273229, 0.256869, 0.240556, 0.231172, 0.276048, 0.270305]),
    ]
    x = lambda v: 170 + (np.log10(v) + 2) / 4.5 * 450
    out = []
    for e, lab in [(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")]:
        out.append(path(f"M{x(10.0**e):.1f} 36V256", c["grid"], 1))
        out.append(text(x(10.0**e), 278, lab, c["soft"], 15, "middle"))
    out.append(text(0, 24, "Directions picked by the Fisher matrix", c["ink"], extra='font-weight="600"'))
    out.append(f'<rect x="0" y="152" width="640" height="28" fill="{c["bg"]}"/>')
    out.append(text(0, 172, "Random directions", c["ink"], extra='font-weight="600"'))
    for y, lab, col, vals in rows:
        out.append(text(0, y + 6, lab, c["ink"], 16))
        out += [f'<circle cx="{x(v):.1f}" cy="{y}" r="6" fill="{c[col]}" fill-opacity=".6"/>' for v in vals]
    out.append(text(x(1), 304, "average distance of the eigenvalues from 1 (log scale)", c["soft"], 15, "middle"))
    return 640, 314, out


def rescaling(c):
    """y = a*b*x with target slope 1. Every point on ab = 1 is the same function."""
    W, H = 640, 330
    px = lambda a, b: (36 + a * 158, H - 34 - b * 128)
    out = []
    a = np.linspace(0.3, 3.75, 200)
    for r, w in [(0.25, 1), (0.5, 1), (0.75, 1)]:
        for s in (1 - r, 1 + r):
            p = [px(u, s / u) for u in a if s / u < 2.2]
            out.append(path(line(p), c["grid"], w))
    out.append(path(line([px(u, 1 / u) for u in a if 1 / u < 2.2]), c["ink"], 2))
    for u, dx, dy, anchor in [(1.0, 16, -44, "start"), (3.0, 0, -76, "middle")]:
        v = 1 / u
        J = np.array([v, u])
        F = np.outer(J, J)                       # Fisher matrix, and the Hessian at the minimum
        plain, fisher = np.trace(F), np.trace(np.linalg.pinv(F) @ F)
        X, Y = px(u, v)
        out.append(dot(X, Y, c["ink"], 6))
        out.append(text(X + dx, Y + dy, f"plain sharpness {plain:.1f}", c["b"], 17, anchor, extra=f'stroke="{c["bg"]}" stroke-width="6" paint-order="stroke"'))
        out.append(text(X + dx, Y + dy + 22, f"relative to Fisher {fisher:.0f}", c["a"], 17, anchor, extra=f'stroke="{c["bg"]}" stroke-width="6" paint-order="stroke"'))
    out.append(path(f"M36 8V{H-34}H{W}", c["soft"], 1))
    out.append(text(W, H - 12, "first weight", c["soft"], 15, "end"))
    out.append(text(20, 170, "second weight", c["soft"], 15, "middle", extra='transform="rotate(-90 20 170)"'))
    return W, H, out


def sql(c):
    """Which words of the question end up where, and what the question never says."""
    CW, out = 10.2, []
    lines = ["SELECT c.name", "FROM customers c", "JOIN orders o", "  ON o.customer_id = c.id",
             "GROUP BY c.id, c.name", "ORDER BY COUNT(*) DESC", "LIMIT 1"]
    y = lambda i: 128 + i * 30
    x0 = 250
    words = [("Which", 0), ("customers", 64), ("placed", 172), ("the", 246), ("most", 288), ("orders?", 344)]
    WX = 90
    widths = {"Which": 52, "customers": 96, "placed": 62, "the": 30, "most": 44, "orders?": 66}
    for w, x in words:
        used = w in ("customers", "most", "orders?")
        out.append(text(WX + x, 28, w, c["ink"] if used else c["soft"], 20,
                        extra=f'textLength="{widths[w]}" lengthAdjust="spacingAndGlyphs"'))
    for w, row, lane in [("customers", 1, 0), ("most", 5, 0), ("orders?", 2, 0)]:
        X = WX + dict(words)[w] + widths[w] / 2
        out.append(path(f"M{WX+dict(words)[w]} 36H{WX+dict(words)[w]+widths[w]}", c["a"], 2.5))
        end = x0 + len(lines[row]) * CW + 8
        if w == "customers":
            out.append(path(f"M{X} 38C{X} 90 {x0-60} {y(row)-6} {x0-10} {y(row)-6}", c["a"], 2))
        else:
            bend = 560 if w == "most" else 500
            out.append(path(f"M{X} 38C{X+40} 80 {bend} 70 {bend} {(y(row)+60)/2:.0f}S{end+40:.0f} {y(row)-6} {end:.0f} {y(row)-6}", c["a"], 2))
    for i, l in enumerate(lines):
        pad = len(l) - len(l.lstrip())
        s = l.strip()
        missing = i in (3, 4)
        X = x0 + pad * CW
        out.append(text(X, y(i), s, c["b"] if missing else c["ink"], 17, font=MONO,
                        extra=f'textLength="{len(s)*CW:.1f}" lengthAdjust="spacingAndGlyphs"'))
    out.append(text(x0 - 34, y(3) + 6, "The question never", c["b"], 16, "end"))
    out.append(text(x0 - 34, y(3) + 26, "mentions these", c["b"], 16, "end"))
    out.append(path(f"M{x0-14} {y(3)-14}H{x0-22}V{y(4)+4}H{x0-14}", c["b"], 2))
    return 640, 322, out


def stacking(c):
    """Three simple classifiers and a stack of them on the two-moons toy data."""
    X, t = make_moons(150, noise=0.24, random_state=3)
    base = [("Logistic", LogisticRegression()), ("Naive Bayes", GaussianNB()),
            ("Tree", DecisionTreeClassifier(max_depth=3, random_state=0))]
    models = base + [("All three, stacked", StackingClassifier(base, LogisticRegression(), cv=5))]
    lo, hi = X.min(0) - 0.25, X.max(0) + 0.25
    S, gap = 148, 16
    gx, gy = np.linspace(lo[0], hi[0], 160), np.linspace(lo[1], hi[1], 160)
    M = np.stack(np.meshgrid(gx, gy), -1).reshape(-1, 2)
    out = []
    for k, (name, m) in enumerate(models):
        m.fit(X, t)
        ox = k * (S + gap)
        f = lambda p: (ox + (p[0] - lo[0]) / (hi[0] - lo[0]) * S, 34 + S - (p[1] - lo[1]) / (hi[1] - lo[1]) * S)
        out.append(f'<rect x="{ox}" y="34" width="{S}" height="{S}" fill="none" stroke="{c["grid"]}"/>')
        for p, l in zip(X, t):
            x, y = f(p)
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="{c["a"] if l else c["b"]}"/>')
        Z = m.predict_proba(M)[:, 1].reshape(160, 160)
        for seg in contour_generator(gx, gy, Z).lines(0.5):
            out.append(path(line([f(p) for p in seg]), c["ink"], 2.4))
        out.append(text(ox, 22, name, c["ink"], 16, extra='font-weight="600"' if k == 3 else ""))
    return 640, 186, out


def ongoing(c):
    """Direction-wise disagreement, Belnap's four truth values, and rounding."""
    out, cy, R = [], 105, 58
    th = np.linspace(0, 2 * np.pi, 181)
    r = 1 + 0.62 * np.sin(2 * th)            # u'Gu / u'Du for correlation 0.62
    pt = lambda k: [(105 + R * q * np.cos(a), cy - R * q * np.sin(a)) for q, a in zip(k, th)]
    out.append(path(line(pt(np.ones_like(th)), True), c["b"], 2.5, 'stroke-dasharray="7 6"'))
    out.append(path(line(pt(r), True), c["a"], 2.5))
    P = {"both": (320, 28), "true": (250, cy), "false": (390, cy), "neither": (320, 182)}
    for u, v in [("both", "true"), ("both", "false"), ("neither", "true"), ("neither", "false")]:
        out.append(path(f"M{P[u][0]} {P[u][1]}L{P[v][0]} {P[v][1]}", c["soft"], 1.5))
    for n, (x, y) in P.items():
        w = 9.4 * len(n) + 14
        out.append(f'<rect x="{x-w/2:.0f}" y="{y-14}" width="{w:.0f}" height="28" fill="{c["bg"]}"/>')
        out.append(text(x, y + 6, n, c["a"] if n == "both" else c["ink"], 18, "middle",
                        extra='font-weight="600"' if n == "both" else ""))
    x = np.linspace(0, 1, 400)
    w = np.sin(2 * np.pi * x) * 0.75 + 0.22 * np.sin(6 * np.pi * x + 1)
    q = np.round((w + 1) / 2 * 7) / 7 * 2 - 1    # 3 bits
    f = lambda v: [(450 + 185 * a, cy - 72 * b) for a, b in zip(x, v)]
    out.append(path(line(f(q)), c["b"], 2.5))
    out.append(path(line(f(w)), c["a"], 2))
    return 640, 206, out


for fn in (research_map, deviation, rescaling, sql, stacking, ongoing):
    for theme, c in THEMES.items():
        w, h, body = fn(c)
        name = fn.__name__.replace("_", "-")
        (HERE / f"{name}-{theme}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'stroke-linejoin="round" stroke-linecap="round">\n' + "\n".join(body) + "\n</svg>\n")
