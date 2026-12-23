"""Records demo.html into docs/demo-1.2.gif and docs/demo.mp4.

    pip install playwright && playwright install chromium
    python docs/demo/build.py                 the two files, in about two minutes
    python docs/demo/build.py 1.3 3.6 7       only these moments, as preview.png

The Windhawk catalog keeps the first copy of each image address and refuses a
changed one, so a new demo needs a new GIF name: change GIF below and the
address in the mod's readme and in README.md. Older GIFs stay for older versions.

Needs ffmpeg, and Windows 11 for its fonts (Segoe UI Variable and Segoe Fluent
Icons). To change the demo, edit demo.html: T has the timing, path the pointer's
moves and CAPTIONS the texts. Opened in a browser, it plays by itself.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FPS = 50          # the most that browsers respect in a GIF
GIF = "demo-1.2.gif"
GIF_SIZE = 600    # a mod's page shows it at this size, or fills the width with more
MP4_SIZE = 1200


def record(folder, times=None):
    """Saves a 1600x1600 picture per frame, or per moment in times."""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1000, "height": 1000}, device_scale_factor=1.6)
        page.on("pageerror", lambda error: sys.exit(f"demo.html failed: {error}"))
        page.goto((HERE / "demo.html").as_uri() + "#hold")
        page.evaluate("Promise.all([document.fonts.ready, document.getElementById('wall').decode()])")
        times = times or [i / FPS for i in range(round(page.evaluate("DURATION") * FPS))]
        for i, t in enumerate(times):
            page.evaluate("t => render(t)", t)
            page.screenshot(path=f"{folder}/{i:04d}.png")
        browser.close()
    return len(times)


def ffmpeg(folder, *args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{folder}/%04d.png",
                    *map(str, args)], check=True)


with tempfile.TemporaryDirectory() as frames:
    if len(sys.argv) > 1:
        count = record(frames, [float(t) for t in sys.argv[1:]])
        ffmpeg(frames, "-vf", f"scale=700:-1:flags=area,tile={min(count, 3)}x{-(-count // 3)}",
               "-frames:v", 1, HERE / "preview.png")
        sys.exit()
    record(frames)
    ffmpeg(frames, "-vf",
           f"scale={GIF_SIZE}:-1:flags=area,split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];"
           "[b][p]paletteuse=dither=floyd_steinberg:diff_mode=rectangle",
           "-loop", 0, HERE.parent / GIF)
    ffmpeg(frames, "-vf", f"scale={MP4_SIZE}:-1:flags=area", "-c:v", "libx264", "-crf", 18, "-preset", "slow",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", HERE.parent / "demo.mp4")
