#!/usr/bin/env python3
"""Record the motion previews (GIF) into docs/design/motion/.
Usage: python3 docs/design/tools/record.py      (needs Playwright, Chrome and ffmpeg)
Each preview opens a page with animations on (not reduced motion) at 412x915 and converts the video to a small GIF."""
import pathlib, subprocess, tempfile, shutil
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent.parent
OUT = D / 'motion'
JOBS = [  # name, html (relative to docs/design), seconds
    ('shelf-pageturn', 'motion/demos/shelf-pageturn.html', 4.4),
    ('tile-to-player', 'motion/demos/tile-to-player.html', 3.4),
    ('shorts-swipe', 'mockups/child-reel.html', 3.4),
    ('all-done', 'mockups/child-all-done.html', 3.6),
    ('rest', 'mockups/child-rest.html', 5.0),
]
def main():
    OUT.mkdir(exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        try: b = p.chromium.launch()
        except Exception: b = p.chromium.launch(channel='chrome')
        for name, html, secs in JOBS:
            ctx = b.new_context(viewport={'width': 412, 'height': 915}, record_video_dir=str(tmp), record_video_size={'width': 412, 'height': 915})
            pg = ctx.new_page(); pg.goto((D / html).resolve().as_uri()); pg.wait_for_timeout(int(secs * 1000) + 500)
            video = pg.video.path(); ctx.close()
            gif = OUT / f'{name}.gif'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.45', '-t', str(secs), '-i', video, '-vf',
                            'fps=12,scale=270:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4', str(gif)], check=True)
            print(name, round(gif.stat().st_size / 1024), 'KB')
        b.close()
    shutil.rmtree(tmp, ignore_errors=True)
main()
