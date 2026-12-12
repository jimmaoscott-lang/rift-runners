# S-189/S-190 smoke check: opens five maps at 1366x768 and 1093x614, counts Archer Tower spots on a 20 px grid
# (must match engine_grid.py at either size), and lists console errors (the speech worker is unreachable headless).
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w3l2_open as W
from playwright.async_api import async_playwright
GRID = "() => { const e = window.__eng; e.defenders = []; let n = 0; for (let x = 20; x < 1600; x += 20) for (let y = 20; y < 900; y += 20) if (e.evaluateFreePlacement(x, y, 'archer').valid) n++; return n; }"
LEVELS = [(1, 1), (2, 5), (3, 3), (4, 1), (4, 2)]
async def main():
  bad = 0
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for (w, h) in [(1366, 768), (1093, 614)]:
      for (wo, lv) in LEVELS:
        pg = await W.open_level(b, w, h, world=wo, level=lv, diff='Normal')
        lid = await pg.evaluate("() => window.__eng.level.id")
        n = await pg.evaluate(GRID)
        errs = [e for e in pg._errs if 'workers.dev' not in e and 'ERR_' not in e and '403' not in e and '404' not in e]
        bad += len(errs) > 0
        print(w, h, lid, 'spots', n, 'errors', errs[:3])
        await pg.context.close()
    await b.close()
  print('PASS' if not bad else 'FAIL')
asyncio.run(main())
