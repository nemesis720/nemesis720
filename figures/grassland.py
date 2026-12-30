"""Renders grassland.html to a looping WebP, plus a still for people who prefer less motion.

Run: python figures/grassland.py   (needs playwright with Chrome, and pillow)
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
FRAMES, MS, SIZE = 144, 70, (840, 320)
only = [float(a) for a in sys.argv[1:]]  # e.g. 0.2 0.4 renders test stills

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = browser.new_page()
    page.on("pageerror", lambda e: print("page error:", e))
    page.goto((HERE / "grassland.html").as_uri())

    def grab(t):
        data = page.evaluate("t => { frame(t); return out.toDataURL('image/png') }", t)
        return Image.open(io.BytesIO(base64.b64decode(data.split(",")[1]))).convert("RGB").resize(SIZE, Image.LANCZOS)

    if only:
        for t in only:
            grab(t).save(f"/tmp/grass-{t}.png")
    else:
        frames = [grab(i / FRAMES) for i in range(FRAMES)]
        frames[0].save(HERE / "grassland-still.webp", quality=82, method=6)
        frames[0].save(HERE / "grassland.webp", save_all=True, append_images=frames[1:],
                       duration=MS, loop=0, quality=74, method=4)
    browser.close()
