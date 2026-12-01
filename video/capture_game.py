"""Steps game/index.html frame by frame in headless Chrome and saves each canvas frame as a PNG.

usage: python capture_game.py <out_dir> <seconds> [fps] [seed]
"""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
seconds = float(sys.argv[2])
fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30
seed = sys.argv[4] if len(sys.argv) > 4 else "7"
SUB = 4  # physics sub-steps per video frame

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    pg = b.new_page(viewport={"width": 540, "height": 960})
    pg.goto((ROOT / "game" / "index.html").as_uri() + f"?capture=1&seed={seed}")
    warmup = float(sys.argv[5]) if len(sys.argv) > 5 else 0
    if warmup:  # play unrecorded first, so the first frame is already full of stars
        pg.evaluate(f"game.step({int(warmup * fps * SUB)}, {1 / (fps * SUB)})")
    n = int(seconds * fps)
    for i in range(n):
        data = pg.evaluate(f"game.step({SUB}, {1 / (fps * SUB)}), document.getElementById('c').toDataURL('image/png')")
        (out / f"f{i:05d}.png").write_bytes(base64.b64decode(data.split(",", 1)[1]))
    st = pg.evaluate("(() => { const s = game.state(); return {t: s.t, score: s.score, lives: s.lives, over: s.over, best: s.best}; })()")
    print("frames", n, "state", st)
    b.close()
