"""S-297 in headless Chrome: the World 5 scout report cards ask their own questions. Usage: python3 -I w5scout_play.py WIDTH HEIGHT [PORT]
For each World 5 level from Lava Steps on: the card before Wave 3 shows the new text, asks its own question (every word a
button), offers the right three choices, and a wrong pick on Normal shows "Answer: ...". Needs dist served on PORT."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
from reports import R as REPORTS, question
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
RES = []
def ck(n, ok, d=""): RES.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for lvl, lid in [(2, 'w5-l2'), (3, 'w5-l3'), (4, 'w5-l4'), (5, 'w5-l5')]:
      rep = [r for r in REPORTS[lid] if r[1] == 3][0]
      rid, wave, kind, ans, others, text = rep
      qt_want = question(kind)[0]
      pg = await W.open_level(b, Wd, Ht, world=5, level=lvl, diff='Normal')
      await pg.wait_for_timeout(700)
      await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; e.crystals = 700; }")
      await pg.wait_for_timeout(900)
      card = pg.locator('[data-testid="scout-report-card"]')
      ck(f"{lid}: a scout report card opens before Wave 3", await card.count() == 1)
      if not await card.count(): await pg.context.close(); continue
      t = (await card.inner_text()).replace('\n', ' ')
      ck(f"{lid}: it shows the new Wave 3 text", text.split('.')[0] in t, t[:160])
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      q = pg.locator('[data-testid="scout-report-question"]')
      qt = (await q.inner_text()).replace('\n', ' ').strip()
      nb = await q.locator('button').count()
      ck(f"{lid}: it asks '{qt_want}', every word a button", qt == qt_want and nb == len(qt_want.split()), [qt, nb])
      ch = sorted([(await x.get_attribute('data-testid')).replace('scout-report-choice-', '') for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
      ck(f"{lid}: the choices are {sorted([ans] + others)}", ch == sorted([ans] + others), ch)
      await pg.screenshot(path=f"{OUT}/s297_{lid}_q_{Wd}.png")
      await pg.click(f'[data-testid="scout-report-choice-{others[0]}"]'); await pg.wait_for_timeout(500)
      pay = pg.locator('[data-testid="scout-report-pay"]')
      pt = (await pay.inner_text()).replace('\n', ' ') if await pay.count() else ''
      ck(f"{lid}: a wrong pick shows 'Answer: {ans}'", f'Answer: {ans}' in pt, pt)
      ck(f"{lid}: no sideways scroll, console clean", not await pg.evaluate("() => document.documentElement.scrollWidth > innerWidth") and not errs_of(pg), errs_of(pg)[:3])
      await pg.context.close()
    await b.close()
  bad = [n for n, ok in RES if not ok]
  print(f"{len(RES) - len(bad)} of {len(RES)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
