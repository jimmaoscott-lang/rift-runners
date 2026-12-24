"""S-412 in headless Chrome: every changed scout card a student sees. Usage: python3 s412_play.py WIDTH HEIGHT [PORT]
(PYTHONPATH=tools/studio-tests/pyshim here). Reads the expected text from the Studio copy in env STUDIO. Checks the text,
question, three choices, Hide and a miss (Look back) from W6-L2, the right answer closes, the card fits, console clean."""
import asyncio, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
W.URL = f"http://localhost:{sys.argv[3] if len(sys.argv) > 3 else 8765}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s412_shots'); os.makedirs(OUT, exist_ok=True)
SRC = open(os.environ['STUDIO'] + '/src/data/scoutReports.ts', encoding='utf8').read()
IDS = [('w5t03', 5, 3), ('w6t04', 6, 2), ('w6u02', 6, 3), ('w6u04', 6, 3), ('w6u06', 6, 3), ('w6v02', 6, 4), ('w6v04', 6, 4), ('w6v06', 6, 4), ('w6x02', 6, 5), ('w6x04', 6, 5), ('w7a06', 7, 1)]
R = []
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  ' + str(d)[:400]), flush=True)
sel = lambda x: f'[data-testid="scout-report-{x}"]'
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for i, w, l in IDS:
      m = re.search(r"id: '%s', wave: (\d).*?question: '([^']*)'.*?answer: '(\w+)', others: \['(\w+)', '(\w+)'\],\s*text: '([^']*)'" % i, SRC, re.S)
      wave, q, ans, o1, o2, text = int(m[1]), *m.groups()[1:]
      pg = await W.open_level(b, Wd, Ht, world=w, level=l, diff='Normal'); await pg.wait_for_timeout(600)
      await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", wave - 1); await pg.wait_for_timeout(900)
      # a gap missed before this one owes a battle order: close it first
      for _ in range(4):
        if await pg.locator(sel('card')).count(): break
        x = pg.locator('[data-testid="battle-order-card"] button').last
        if await x.count():
          for t in ('battle-order-ready', 'battle-order-got-it'):
            y = pg.locator(f'[data-testid="{t}"]')
            if await y.count(): await y.first.click()
          c = pg.locator('[data-testid^="battle-order-choice-"]')
          if await c.count(): await c.first.click()
        await pg.wait_for_timeout(3600)
      got = norm(await pg.locator(sel('text')).inner_text()) if await pg.locator(sel('text')).count() else ''
      ck(f'{i} new text shows', text in got, got)
      if not got: await pg.screenshot(path=f'{OUT}/{i}_none_{Wd}.png'); await pg.context.close(); continue
      await pg.click(sel('ready')); await pg.wait_for_timeout(400)
      bonus = await pg.locator(sel('hide')).count()
      if bonus: await pg.click(sel('hide')); await pg.wait_for_timeout(400)
      gq = norm(await pg.locator(sel('question')).inner_text()); ck(f'{i} asks "{q}"', q in gq, gq)
      ch = sorted([(await x.get_attribute('data-testid')).split('-')[-1] for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
      ck(f'{i} choices', ch == sorted([ans, o1, o2]), ch)
      if bonus: await pg.click(sel('choice-' + o1)); await pg.wait_for_timeout(500); ck(f'{i} a miss brings the report back', text in norm(await pg.locator(sel('text')).inner_text()))
      box = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }")
      last = await pg.evaluate("() => Math.max(...[...document.querySelectorAll('[data-testid^=\"scout-report-choice-\"]')].map(x => x.getBoundingClientRect().bottom))")
      ck(f'{i} card and choices fit the screen', box[0] >= 0 and last <= box[2] + 1, [box, last])
      await pg.screenshot(path=f'{OUT}/{i}_{Wd}.png')
      await pg.click(sel('choice-' + ans)); await pg.wait_for_timeout(4200)
      g = pg.locator(sel('got-it'))
      if await g.count(): await g.first.click(); await pg.wait_for_timeout(400)
      ck(f'{i} right answer closes the card', await pg.locator(sel('card')).count() == 0)
      e = [x for x in pg._errs if not re.search('speech|worker|Failed to load resource', x, re.I)]; ck(f'{i} console clean', not e, e[:3])
      await pg.context.close()
    await b.close()
  print(f'{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
