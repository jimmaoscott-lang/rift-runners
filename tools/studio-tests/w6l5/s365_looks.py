"""S-365 looks in headless Chrome (Overlord Spire). Usage: python3 -I s365_looks.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default frc): f = frames (beam, sweep, Escort Call, fall, gunship close up); r = the shell ring under steady fire
(how many brightenings a second, normal and calm motion); c = drawing cost of a full Final Wave (ms per drawn frame).
Pictures go to $SHOTS. Needs dist served. Run part c with nothing else running."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w6l5_play.py')).read()
exec(src[src.index('R = []'):src.index('def counts')])
exec(src[src.index('def errs_of'):src.index('async def shot')])
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'frc'
OUT = os.environ.get('SHOTS', '/tmp/s365'); os.makedirs(OUT, exist_ok=True)
# The kill crystals tip opens once per student and would cover the fall
NOTIP = f"(() => {{ const d = JSON.parse(localStorage.getItem('{W.KEY}')); d.seenKillCapTip = true; localStorage.setItem('{W.KEY}', JSON.stringify(d)); }})()"
async def crop(pg, name, x, y, w, h):
  r = await pg.evaluate("(a) => { const c = document.querySelector('canvas').getBoundingClientRect(); const k = c.width / 1600; return { x: c.left + a[0] * k, y: c.top + a[1] * (c.height / 900), k }; }", [x, y])
  bx = max(0, r['x'] - w / 2); by = max(0, r['y'] - h / 2)
  await pg.screenshot(path=f"{OUT}/{name}_{Wd}.png", clip={'x': bx, 'y': by, 'width': min(w, Wd - bx), 'height': min(h, Ht - by)})
async def frames(b, calm):
  t = 'calm_' if calm else ''
  pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal', reduced=calm, init_script=NOTIP); await pg.wait_for_timeout(4500)
  await pg.evaluate(CLEAR); g = await pg.evaluate(SPAWN, ['g', 'gunship', 0.5])
  for i in range(3): await pg.wait_for_timeout(130); await crop(pg, f'{t}gunship_{i}', g['x'], g['y'] - 30, 160, 130)
  await pg.evaluate(CLEAR); o = await pg.evaluate(SPAWN, ['o', 'overlord', 0.42, 3600]); await pg.wait_for_timeout(300)
  await pg.evaluate("() => { window.__c.o.hp = 3600 * 0.65; }")
  for i, ms in enumerate([40, 120, 150, 200, 400]):
    await pg.wait_for_timeout(ms); await crop(pg, f'{t}call_{i}', o['x'], o['y'] - 60, 330, 260)
  gs = await pg.evaluate("() => { const e = window.__eng; e.creatures = e.creatures.filter(c => c.type !== 'gunship'); return 0; }")
  await pg.evaluate("() => { const e = window.__eng, c = window.__c.o; c.hp = 1; e.damageCreature(c, 9999, { damageType: 'laser', source: 'orbital' }); }")
  for i, ms in enumerate([60, 200, 200, 200, 200]):
    await pg.wait_for_timeout(ms); await crop(pg, f'{t}fall_{i}', o['x'], o['y'] - 60, 330, 260)
  ck(f"{t}console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def ring(b, calm, speed=1):
  pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal', reduced=calm); await pg.wait_for_timeout(800)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['o', 'overlord', 0.42, 3600000])
  for i in range(14): await pg.evaluate(AT, ['archer' if i < 10 else 'harpoon', .36 + .03 * (i % 7), .36 if i < 7 else .45])
  await pg.evaluate("() => window.__eng.defenders.forEach(d => { d.level = 3; d.spec = 'a'; })")
  await pg.evaluate('s => { window.__eng.speed = s; }', speed)
  await pg.evaluate("""() => new Promise((res) => { const t0 = performance.now(), c = window.__c.o; let last = 0, n = 0; const f = () => { const v = c.shieldShimmerTimer || 0; if (v > last) n++; last = v; if (performance.now() - t0 < 5000) requestAnimationFrame(f); else { window.__n = n / 5; res(0); } }; f(); })""")
  n = await pg.evaluate('() => window.__n')
  ck(f"the shell ring brightens at most once a second with 10 Archers and 4 Harpoon Guns firing ({'calm' if calm else 'normal'} motion, {speed}x speed)", n <= (0 if calm else 1.21), f'{n:.1f} a second'); await pg.context.close()
async def cost(b):
  pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal'); await pg.wait_for_timeout(800)
  M = """() => new Promise((res) => { const e = window.__eng, o = e.render.bind(e), t = []; e.render = (...a) => { const s = performance.now(); o(...a); t.push(performance.now() - s); }; setTimeout(() => { e.render = o; t.sort((a, b) => a - b); res([t.length, +t[t.length >> 1].toFixed(2), +t[Math.floor(t.length * .95)].toFixed(2)]); }, 6000); })"""
  await pg.evaluate(CLEAR)
  for i in range(10): await pg.evaluate(SPAWN, [f'j{i}', 'jettrooper', 0.1 + i * 0.05])
  base = await pg.evaluate(M)
  await pg.evaluate(SPAWN, ['o', 'overlord', 0.42]); 
  for i in range(4): await pg.evaluate(SPAWN, [f'g{i}', 'gunship', 0.3 + i * 0.08])
  for u, v in [(0.42, 0.45), (0.5, 0.45), (0.62, 0.36), (0.36, 0.36)]: await pg.evaluate(AT, ['orbital', u, v])
  await pg.evaluate("() => window.__eng.defenders.forEach(d => { d.level = 3; d.spec = 'a'; })"); await pg.wait_for_timeout(1500)
  full = await pg.evaluate(M); print('INFO draw ms per frame [frames, middle, p95]: 10 jets', base, '; plus boss, 4 gunships, 4 Sweeping Orbits', full)
  ck("the new looks add under 4 ms to a frame (p95)", full[2] - base[2] < 4); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1'])
    if 'f' in PARTS: await asyncio.gather(frames(b, False), frames(b, True))
    if 'r' in PARTS: await asyncio.gather(ring(b, False), ring(b, False, 2), ring(b, True))
    if 'c' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed")
asyncio.run(main())
