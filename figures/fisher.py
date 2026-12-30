"""Draws the figure at the top of the profile README.

A two-parameter quadratic loss whose Hessian equals its Fisher matrix G.
Grey     level sets of the loss
Solid    x'Gx = 1, using all of G
Dashed   x'Dx = 1, using only D = diag(G)
Line     plain SGD with gradient noise proportional to G

Run: python figures/fisher.py   (needs numpy)
"""
from pathlib import Path

import numpy as np

W, H = 900, 300
LONG, SHORT, TILT = 330, 52, np.radians(-14)  # semi-axes in px; SVG y points down

R = np.array([[np.cos(TILT), -np.sin(TILT)], [np.sin(TILT), np.cos(TILT)]])
G = R @ np.diag([LONG**-2.0, SHORT**-2.0]) @ R.T
D = np.diag(np.diag(G))


def level_set(M, r=1.0):
    """Points with x'Mx = r^2."""
    t = np.linspace(0, 2 * np.pi, 181)
    L = np.linalg.cholesky(M)
    return (r * np.linalg.solve(L.T, np.stack([np.cos(t), np.sin(t)]))).T


def sgd(start, steps=520, spread=15.0, seed=11):
    """x <- x - lr (Gx + noise), noise covariance proportional to G."""
    rng = np.random.default_rng(seed)
    lr = 0.3 * SHORT**2
    root = np.linalg.cholesky(G)
    noise = spread * np.sqrt(2 / lr)
    x = np.array(start, float)
    path = [x]
    for _ in range(steps):
        x = x - lr * (G @ x + noise * root @ rng.standard_normal(2))
        path.append(x)
    return np.array(path)


def d(points):
    p = points + [W / 2, H / 2]
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p)


def draw(ink, grid, full, diag):
    path = sgd((-405, -60))
    contours = "".join(
        f'<path d="{d(level_set(G, r))}"/>' for r in (0.33, 0.67, 1.35, 1.7, 2.05, 2.4)
    )
    x0, y0 = path[0] + [W / 2, H / 2]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" fill="none" stroke-linejoin="round">
<style>
.walk{{stroke-dasharray:1;animation:walk 9s linear both}}
@keyframes walk{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion:reduce){{.walk{{animation:none}}}}
</style>
<g stroke="{grid}">{contours}</g>
<path class="walk" pathLength="1" d="{d(path)}" stroke="{ink}" stroke-width="1.1"/>
<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4" fill="{ink}"/>
<path d="{d(level_set(G))}" stroke="{full}" stroke-width="3"/>
<path d="{d(level_set(D))}" stroke="{diag}" stroke-width="3" stroke-dasharray="9 7"/>
</svg>
"""


here = Path(__file__).parent
(here / "fisher-light.svg").write_text(draw("#1f2328", "#d1d9e0", "#1a7f5a", "#b0307c"))
(here / "fisher-dark.svg").write_text(draw("#e6edf3", "#30363d", "#4cc38a", "#f07ab8"))
