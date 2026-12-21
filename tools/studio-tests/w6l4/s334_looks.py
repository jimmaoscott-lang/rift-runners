"""S-334 looks in headless Chrome (Storm Gantry, Normal): close-up pictures of the Airship beside a Jet Trooper and a
Storm Mech, a Missile Silo missile in flight and its blast (Cluster and Bunker), a jammed tower with its badge and line,
and the Airship breaking apart. Also reads the drawn sizes and checks the console. Usage: python3 -I s334_looks.py WIDTH
HEIGHT [PORT]. Pictures go to $SHOTS. Needs dist served (vite preview) and w6l4_play.py beside it."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w6l4_play.py')).read()
exec(src[src.index('R = []'):src.index('def counts')])  # ck, CARDS, CLEAR, SPAWN, TOWER
exec(src[src.index('def errs_of'):src.index('async def main')])
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s334'); os.makedirs(OUT, exist_ok=True)
async def shot(pg, name, x, y, w=360, h=260):
  box = await pg.evaluate("""(a) => { const c = document.querySelector('canvas'); const r = c.getBoundingClientRect(); const k = r.width / 1600;
    return { x: r.left + a[0] * k, y: r.top + a[1] * k, k }; }""", [x, y])
  await pg.screenshot(path=f"{OUT}/{name}_{Wd}.png")
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal'); await pg.wait_for_timeout(6000)
    # Sizes side by side
    await pg.evaluate(CLEAR)
    for k, t, sv in [('a', 'airship', 0.5), ('j', 'jettrooper', 0.44), ('m', 'stormmech', 0.56)]: await pg.evaluate(SPAWN, [k, t, sv])
    pos = [0, 0]
    await pg.wait_for_timeout(700); await shot(pg, 'sizes', 800, 430, 480, 260)
    # Missile in flight and blast, Cluster (a) and Bunker (b)
    for spec in ['a', 'b']:
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['t', 'stormmech', 0.5])
      tgt = [0, 0]
      await pg.evaluate("""(a) => { const e = window.__eng, c = window.__c.t; let best = null, bd = 0;
        for (let u = 0.05; u < 0.96; u += 0.03) for (let v = 0.06; v < 0.95; v += 0.03) { const x = u * 1600, y = v * 900, d = Math.hypot(x - c.x, y - c.y);
          if (d > bd && d < 30 * 26 * 0.9 && e.evaluateFreePlacement(x, y, 'missile').valid) { bd = d; best = [x, y]; } }
        const q = { id: 'm' + a, kind: 'tower', x: best[0], y: best[1], s: 0, def: null };
        e.pads.push(q); e.placeDefender(q, 'missile'); const d = e.defenders[e.defenders.length - 1]; d.spec = a; d.cd = 0; }""", spec)
      for i, ms in enumerate([90, 90, 90, 90, 90, 90]):
        await pg.wait_for_timeout(ms)
        await shot(pg, f"missile_{spec}_{i}", 830, 420, 760, 420)
    # Jam
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'gundrone', 0.45]); await pg.evaluate(TOWER, ['archer', 'h', 0, -60])
    hp = await pg.evaluate("() => [window.__c.h.x, window.__c.h.y]")
    await pg.wait_for_timeout(120); await shot(pg, 'jam_line', hp[0], hp[1] - 50, 300, 240)
    await pg.wait_for_timeout(700); await shot(pg, 'jam_badge', hp[0], hp[1] - 50, 300, 240)
    jt = await pg.evaluate("() => window.__eng.defenders.map(d => +(d.jamTimer || 0).toFixed(2))")
    ck("the tower is jammed while the badge shows", jt and jt[0] > 0.5, jt)
    # Airship break-up
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['s', 'airship', 0.4])
    sp = await pg.evaluate("() => { const c = window.__c.s; c.x = 800; c.y = 470; return [c.x, c.y]; }")
    await pg.evaluate("() => { const e = window.__eng, c = window.__c.s; c.hp = 1; e.damageCreature(c, 1000, { damageType: 'physical', source: 'golem' }); }")
    for i, ms in enumerate([60, 120, 150, 300]):
      await pg.wait_for_timeout(ms); await shot(pg, f"breakup_{i}", sp[0], sp[1] - 40, 300, 220)
    ck("console clean", not errs_of(pg), errs_of(pg)[:3])
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed")
asyncio.run(main())
