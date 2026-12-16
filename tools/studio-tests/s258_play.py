"""S-258 in headless Chrome: Twin Laser's second beam does damage. Usage: python3 -I s258_play.py [PORT]"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
if len(sys.argv) > 1: W.URL = f"http://localhost:{sys.argv[1]}/rift-runners-studio/"
RUN = """([spec, types]) => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.crystals = 99999; e.phase = 'wave';
  const t = e.paths[0].pointAt(0.5); let spot = null; for (let r = 60; r < 260 && !spot; r += 10) for (let a = 0; a < 6.3 && !spot; a += 0.3) { const x = t.x + r * Math.cos(a), y = t.y + r * Math.sin(a); if (e.evaluateFreePlacement(x, y, 'laser').valid) spot = { x, y }; }
  const q = { id: 'q' + Math.random(), kind: 'tower', x: spot.x, y: spot.y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'laser'); const d = e.defenders[0];
  e.selectedDef = d; e.upgradeSelected(); e.upgradeSelected(); if (spec) e.upgradeSelected(spec); e.selectedDef = null;
  window.__c = types.map((ty, i) => { e.spawnCreature(ty, 1, 0.5 + i * 0.005, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 1000000; return c; });
  return { level: d.level, spec: d.spec || null }; }"""
LOST = "() => window.__c.map(c => Math.round(1000000 - c.hp))"
R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + "  " + str(d))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, 1366, 768, world=5, level=1, diff='Normal'); await pg.wait_for_timeout(1200)
    async def run(spec, types):
      d = await pg.evaluate(RUN, [spec, types]); await pg.wait_for_timeout(3000); return d, await pg.evaluate(LOST)
    d, a = await run('a', ['wisp', 'wisp'])
    ck("Twin Laser hurts two creatures", d['spec'] == 'a' and a[0] > 0 and a[1] > 0, a)
    ck("the second takes about 86%", a[0] and 0.80 < min(a) / max(a) < 0.92, round(min(a) / max(a), 3) if a[0] else a)
    d, a = await run('a', ['wisp', 'wisp', 'wisp'])
    ck("a third creature is not hurt", sorted(a)[0] == 0 and sorted(a)[1] > 0, a)
    d, a = await run('a', ['wisp'])
    ck("with one creature it hurts that one", a[0] > 0, a)
    d, a = await run('b', ['wisp', 'wisp'])
    ck("Focus Laser still hurts only one", sorted(a)[0] == 0 and sorted(a)[1] > 0, a)
    d, a = await run(None, ['wisp', 'wisp'])
    ck("a plain Laser still hurts only one", sorted(a)[0] == 0 and sorted(a)[1] > 0, a)
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:3])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
