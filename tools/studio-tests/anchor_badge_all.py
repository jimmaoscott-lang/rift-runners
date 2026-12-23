"""Is the Rift Anchor badge clear of the Rift Locks bar on every level? Usage: python3 anchor_badge_all.py WIDTH HEIGHT PORT WORLDS (e.g. 1,2)
Heights 650 and 500 are a real Chromebook window (browser bars showing) at 100% and 125% zoom. The Teacher Mode bar is 70 px wider."""
import asyncio, sys, os, re
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'w7l2', 's389_looks.py')).read()
exec(src[src.index('BOX = '):src.index('async def badge')])
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
N = {1: 5, 2: 5, 3: 5, 4: 5, 5: 5, 6: 5, 7: 3}; OUT = os.environ.get('SHOTS')
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for w in map(int, sys.argv[4].split(',')):
      for l in range(1, N[w] + 1):
        try:
          pg = await W.open_level(b, Wd, Ht, world=w, level=l); await pg.wait_for_timeout(700); i = await pg.evaluate("() => window.__eng.level.id")
          r = await asyncio.wait_for(pg.evaluate(BOX, [0, 0]), 8); cover = r['badgeBottom'] - r['barTop']
          s = 'clear' if cover <= 0 or r['badgeLeft'] >= r['barRight'] + 70 else ('TEACHER ONLY' if r['badgeLeft'] >= r['barRight'] else 'COVERED')
          print(i, s, r, flush=True)
          if OUT and s != 'clear': await pg.screenshot(path=f'{OUT}/all_{i}_{Wd}x{Ht}.png')
          await pg.context.close()
        except Exception as e: print(f'w{w}-l{l} ERROR', str(e)[:120], flush=True)
    await b.close()
asyncio.run(main())
