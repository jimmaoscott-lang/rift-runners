"""S-234 on Cinder Gate (W5-L1), headless. Usage: python3 -I s234_orders.py WIDTH HEIGHT [PORT].
Serve the built dist under /rift-runners-studio/ (port 8765). Three battles: the first order card (before Wave 3) shows,
is one of the 48 Cinder Gate orders, shows three choices and fits the screen. Plays no audio."""
import asyncio, sys, re, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
TS = subprocess.run([sys.executable, '-I', os.path.join(HERE, '..', 'battle-orders', 'w5l1_orders.py'), '--ts'], capture_output=True, text=True, check=True).stdout
ORDERS = re.findall(r'text: "([^"]*)"', TS)
R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
flat = lambda x: ' '.join(re.sub(r'[^a-z ]', ' ', x.lower()).split())
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for rep in range(3):
      pg = await W.open_level(b, Wd, Ht, world=5, level=1, diff='Normal', extra_settings={"seenKillCapTip": True})
      await pg.wait_for_timeout(600)
      await pg.evaluate("() => { const e = window.__eng; e.creatures.length = 0; e.wave = 2; e.phase = 'between'; e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }")
      card = pg.locator('[data-testid="battle-order-card"]')
      for _ in range(40):  # Dec 30: the card can take 7 seconds on a slow machine
        if await card.count(): break
        await pg.wait_for_timeout(300)
      await pg.wait_for_timeout(400)
      seen = await card.count() > 0 and await card.first.is_visible()
      txt = (await card.first.inner_text()).replace('\n', ' ') if seen else ''
      hit = [o for o in ORDERS if flat(o) in flat(txt)]
      ck(f"battle {rep + 1}: the order card before Wave 3 is a Cinder Gate order", seen and len(hit) == 1, txt[:90])
      if seen:
        box = await card.first.bounding_box()
        ck(f"battle {rep + 1}: the card fits the screen", box and box['x'] >= 0 and box['y'] >= 0 and box['x'] + box['width'] <= Wd + 1 and box['y'] + box['height'] <= Ht + 1, box)
        rd = pg.locator('[data-testid="battle-order-ready"]')
        if await rd.count() and await rd.first.is_visible(): await rd.first.click(); await pg.wait_for_timeout(400)
        n = await pg.locator('[data-testid^="battle-order-choice-"]').count()
        ck(f"battle {rep + 1}: three choices", n == 3, n)
        if rep == 0: await pg.screenshot(path=os.path.join(os.environ.get('SHOTS', '/tmp'), f's234_order_{Wd}.png'))
      await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
