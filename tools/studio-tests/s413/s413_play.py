"""S-413 in headless Chrome: changed battle orders show their new choices. Usage: python3 s413_play.py WIDTH HEIGHT [PORT]
(PYTHONPATH=tools/studio-tests/pyshim here). STUDIO = the Studio copy that was built. Math.random is held still while a card
is picked, so the wanted order comes up."""
import asyncio, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); ST = os.path.abspath(os.environ['STUDIO'])
W.URL = f"http://localhost:{sys.argv[3] if len(sys.argv) > 3 else 8765}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s413_shots'); os.makedirs(OUT, exist_ok=True)
js = "import('%s/src/data/battleOrders.ts').then(m=>console.log(JSON.stringify(m.BATTLE_ORDER_BANKS)))" % ST
BANKS = json.loads(subprocess.run([ST + '/node_modules/.bin/tsx', '-e', js], capture_output=True, text=True, cwd=ST, check=True).stdout)
IDS = [('w3-l5', 'w3o47'), ('w4-l2', 'w4b35'), ('w5-l3', 'w5c05'), ('w6-l3', 'w6c40'), ('w6-l5', 'w6e32'), ('w7-l3', 'w7c21')]
R = []
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  ' + str(d)[:300]), flush=True)
sel = lambda x: f'[data-testid="battle-order-{x}"]'
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
async def one(b, lv, i):
  bank = BANKS[lv]; ix = [o['id'] for o in bank].index(i); o = bank[ix]
  pg = await W.open_level(b, Wd, Ht, world=int(lv[1]), level=int(lv[4]), diff='Normal'); await pg.wait_for_timeout(600)
  await pg.evaluate("(r) => { Math.random = () => r; }", (ix + 0.5) / len(bank))
  for w in range(1, 7):   # step the gaps until one owes an order; answer any scout report that comes first
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", w); await pg.wait_for_timeout(900)
    for _ in range(4):
      if await pg.locator(sel('card')).count() or not await pg.locator('[data-testid="scout-report-card"]').count(): break
      for t in ('ready', 'hide', 'keep'):
        y = pg.locator(f'[data-testid="scout-report-{t}"]')
        if await y.count(): await y.first.click(); await pg.wait_for_timeout(300)
      for _ in range(3):
        c = pg.locator('[data-testid^="scout-report-choice-"]:not([disabled])')
        if await c.count(): await c.first.click(); await pg.wait_for_timeout(400)
      y = pg.locator('[data-testid="scout-report-got-it"]')
      if await y.count(): await y.first.click()
      await pg.wait_for_timeout(1500)
    if await pg.locator(sel('card')).count(): break
  card = pg.locator(sel('card')); got = norm(await card.inner_text()) if await card.count() else ''
  ck(f'{i} shows: {o["text"]}', o['text'] in got, got)
  if got:
    await pg.click(sel('ready')); await pg.wait_for_timeout(400)
    ck(f'{i} one blank, answer not on the card', await pg.locator(sel('blank')).count() == 1 and o['key'] not in re.findall('[a-z]+', norm(await card.locator('p').first.inner_text()).lower()))
    ch = sorted([(await x.get_attribute('data-testid')).split('-')[-1] for x in await pg.locator('[data-testid^="battle-order-choice-"]').all()])
    ck(f'{i} choices {ch}', ch == sorted([o['key'], *o['others']]), o)
    last = await pg.evaluate("() => Math.max(...[...document.querySelectorAll('[data-testid^=\"battle-order-choice-\"]')].map(x => x.getBoundingClientRect().bottom))")
    ck(f'{i} choices fit the screen', last <= Ht + 1, last)
    await pg.screenshot(path=f'{OUT}/{i}_{Wd}.png')
    await pg.click(sel('choice-' + o['key'])); await pg.wait_for_timeout(300)
    ck(f'{i} right answer pays', await pg.locator(sel('pay')).count() == 1)
    await pg.wait_for_timeout(1800); ck(f'{i} card closes', await card.count() == 0)
  e = [x for x in pg._errs if not re.search('speech|worker|Failed to load resource', x, re.I)]; ck(f'{i} console clean', not e, e[:3])
  await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k in range(0, len(IDS), 3): await asyncio.gather(*(one(b, lv, i) for lv, i in IDS[k:k + 3]))   # three pages at a time
    await b.close()
  print(f'{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
