"""Renders grassland.html to looping WebPs (wide and phone), plus stills for people who prefer less motion.

Run: python figures/grassland.py   (needs playwright with Chrome, and pillow)
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
FRAMES, MS = 144, 70
VERSIONS = {"": (840, 320), "-phone": (520, 360)}
only = [float(a) for a in sys.argv[1:]]  # e.g. 0.2 0.4 renders test stills

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    for name, size in VERSIONS.items():
        page = browser.new_page()
        page.on("pageerror", lambda e: print("page error:", e))
        page.goto((HERE / "grassland.html").as_uri() + ("#phone" if name else ""))

        def grab(t):
            data = page.evaluate("t => { frame(t); return out.toDataURL('image/png') }", t)
            return Image.open(io.BytesIO(base64.b64decode(data.split(",")[1]))).convert("RGB").resize(size, Image.LANCZOS)

        if only:
            for t in only:
                grab(t).save(f"/tmp/grass{name}-{t}.png")
            continue
        frames = [grab(i / FRAMES) for i in range(FRAMES)]
        frames[0].save(HERE / f"grassland{name}-still.webp", quality=88, method=6)
        frames[0].save(HERE / f"grassland{name}.webp", save_all=True, append_images=frames[1:],
                       duration=MS, loop=0, quality=90, method=4)
    browser.close()
