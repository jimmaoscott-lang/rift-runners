"""S-440 looks in headless Chrome (Keeper Throne): flashing, calm motion, line start, drawing time. Usage: python3 s440_looks.py WIDTH HEIGHT PORT PARTS
n = the sniper line (start at the barrel tip, both facings, Void Round; it fades out); k = the Keeper to sand and back, normal and calm;
f = the Keeper's fall, normal and calm; d = the Vault Drake flying, as sand and solid; c = drawing cost (run it alone).
The measuring is s403_looks.py's (w7l3): brightness of the real pixels after every drawn frame; one flash = up and back by 0.1.
PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l5_play.py')).read(); exec(src[src.index('R = []'):src.index('def counts')])
old = open(os.path.join(HERE, '..', 'w7l3', 's403_looks.py')).read()
exec(old[old.index('SPOTS = '):old.index('async def glow')].replace("'gammaray'", "'ion'")); exec(old[old.index('M = """'):old.index('async def cost')])
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
Wd, Ht, PORT, PARTS = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s440'); os.makedirs(OUT, exist_ok=True)
async def level(b, calm=False):
  pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal', reduced=calm); await pg.wait_for_timeout(4500); await pg.evaluate(CLEAR); return pg
# a crop of the canvas round a world point, taken in the page so that the frame is exact
async def crop(pg, name, x, y, w=300, h=230):
  r = await pg.evaluate("([x, y, w, h]) => { const e = window.__eng, a = e.worldToScreen(x - w / 2, y - h * .8), b = e.worldToScreen(x + w / 2, y + h * .2), q = document.querySelector('canvas').getBoundingClientRect(); return { x: Math.max(0, a.x + q.x), y: Math.max(0, a.y + q.y), width: b.x - a.x, height: b.y - a.y }; }", [x, y, w, h])
  await pg.screenshot(path=f"{OUT}/s440_{name}_{Wd}.png", clip=r)
STEADY = lambda v: (all(b >= a - 1e-6 for a, b in zip(v, v[1:])) or all(b <= a + 1e-6 for a, b in zip(v, v[1:])))
async def sniper(b):
  pg = await level(b)
  near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }")
  for spec, lv in ((None, 1), ('b', 3)):
    for side in (-1, 1):
      await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', near[0] / 1600, (near[1] + 115) / 900, spec])
      # a target far to one side on the long stretch
      s = await pg.evaluate("(d) => { const e = window.__eng, p = e.paths[0], x0 = e.defenders[0].pad.x; let best = .5, m = 0; for (let s = .3; s < .62; s += .005) { const q = p.pointAt(s); if (Math.abs(q.y - p.pointAt(.5).y) < 6 && (q.x - x0) * d > m && (q.x - x0) * d < 320) { m = (q.x - x0) * d; best = s; } } return best; }", side)
      await pg.evaluate(SPAWN, ['g', 'vaultguardian', s])
      r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, d = e.defenders[0]; const t0 = performance.now(); const f = () => { const a = e.lightningArcs.find(z => z.style === 'phasesniper'); if (a) { const sp = e.sprites.sprites.phasesniper, cv = sp.canvas, g = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data;
          let tx = 0, ty = 0, best = -1; for (let y = 0; y < cv.height; y++) for (let x = 0; x < cv.width; x++) if (g[(y * cv.width + x) * 4 + 3] > 120 && x - y > best) { best = x - y; tx = x / cv.width; ty = y / cv.height; }
          const life = a.life; a.age = 0; a.life = 1e6; res({ p0: a.points[0], life, width: a.width, left: d.facingLeft, pad: { x: d.pad.x, y: d.pad.y }, tip: [tx, ty], level: d.level, spec: d.spec }); } else if (performance.now() - t0 < 6000) requestAnimationFrame(f); else res(null); }; f(); })""")
      n = f"{'Void Round' if spec else 'plain'}, target to the {'left' if side < 0 else 'right'}"
      if not r: ck(f"sniper {n}: it fires", False); continue
      await pg.wait_for_timeout(120); await crop(pg, f"line_{spec or 'x'}_{'L' if side < 0 else 'R'}", near[0] + side * 60, near[1] + 130, 520, 330)
      ck(f"sniper {n}: faces the target; the line lasts under 0.3 s", r['left'] == (side < 0) and r['life'] < .3, r)
      await pg.evaluate("() => { window.__eng.lightningArcs = []; }")
  await pg.evaluate(CLEAR)
  for i, s in enumerate(await pg.evaluate(SPOTS, 3)): await pg.evaluate(AT, ['phasesniper', *s, 'b'])
  await pg.evaluate("() => { window.__eng.speed = 2; }"); await pg.evaluate(SPAWN, ['g', 'runegolem', .5]); r = await pg.evaluate(MEAS, [6000, 'g'])
  ck("three Void Rounds at 2x on one beast: at most three flashes a second and the screen does not light up", r['boxFlashesASecond'] <= 3 and r['screenMean'][1] - r['screenMean'][0] < .01 and r['biggestChangePct'] < 5, r)
  ck("sniper: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def keeper(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; tag = '_calm' if calm else ''
  await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .47, 1, 0, 4400]); await pg.wait_for_timeout(700)
  m = asyncio.create_task(pg.evaluate(MEAS, [5500, 'g']))
  v = await pg.evaluate("""() => new Promise(r => { const e = window.__eng, c = window.__c.g, o = [], t0 = e.clock; let n = 0, life = 0, txt = 0; const sf = e.spawnFloatingText.bind(e); e.spawnFloatingText = (x, y, s, ...a) => { if (s === 'TURNS TO SAND!') txt++; return sf(x, y, s, ...a); }; c.hp = 4400 * .65;
    const f = () => { const g = c.sandGrains || []; n = Math.max(n, g.length); for (const z of g) life = Math.max(life, z.life); o.push([+(e.clock - t0).toFixed(3), +(c.sandVis || 0).toFixed(3)]); if (e.clock - t0 < 4.6) requestAnimationFrame(f); else { e.spawnFloatingText = sf; r({ o, n, life, txt }); } }; f(); })""")
  r = await m; vis = [x[1] for x in v['o']]; tm = [x[0] for x in v['o']]; top = vis.index(max(vis)); end = max(i for i, x in enumerate(vis) if x >= max(vis))
  zero = next((i for i in range(end, len(vis)) if vis[i] == 0), len(vis) - 1)
  ck(f"Keeper to sand{t}: one rise over about half a second, one fall, text once", max(vis) == 1 and STEADY(vis[:top + 1]) and STEADY(vis[end:]) and vis[-1] == 0 and .3 <= tm[top] <= .8 and .3 <= tm[zero] - tm[end] <= .8 and v['txt'] == 1, [tm[top], tm[end], tm[zero], v['txt']])
  ck(f"Keeper as sand{t}: {'no grains' if calm else 'up to 8 grains, each gone in 0.6 s'}", v['n'] == 0 if calm else 1 <= v['n'] <= 8 and v['life'] <= .6, [v['n'], v['life']])
  ck(f"Keeper to sand and back{t}: no flash; the screen does not light up", r['boxFlashesASecond'] <= 1 and r['biggestChangePct'] < 5, r)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .45, 1, 0, 4400]); await pg.wait_for_timeout(500); c = await pg.evaluate("() => { const c = window.__c.g; c.hp = 4400 * .65; return [c.x, c.y]; }")
  for i in range(5): await pg.wait_for_timeout(110); await crop(pg, f"sand{tag}_{i}", c[0] + 8, c[1])
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .5, 0, 0, 1e6]); await pg.evaluate("() => { window.__c.g.hp = 6e5; }"); await pg.evaluate(AT, ['ion', *(await pg.evaluate(SPOTS, 1))[0], None]); await pg.wait_for_timeout(1500)
  r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"Keeper made solid by the beam{t}: at most three flashes a second", r['boxFlashesASecond'] <= 3, r)
  # the same with the white hit blink every creature has turned off: what is left is the edge
  await pg.evaluate("() => { const c = window.__c.g; Object.defineProperty(c, 'hitFlash', { get: () => 0, set: () => {} }); }"); r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"Keeper made solid by the beam{t}: the edge itself is steady", r['boxFlashesASecond'] == 0, r)
  ck(f"Keeper{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def fall(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; tag = '_calm' if calm else ''
  KILL = "() => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; c.hp = 1; c.summonsUsed = 2; e.damageCreature(c, 9999, { damageType: 'laser', source: 'ion' }); return [e.shakeTimer || 0, (e.rings || []).length, e.keeperBreakups.length, c.x, c.y]; }"
  await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .5, 0, 0, 4400]); await pg.wait_for_timeout(700)
  m = asyncio.create_task(pg.evaluate(MEAS, [2500, 'g'])); await pg.wait_for_timeout(300); k = await pg.evaluate(KILL)
  g = await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = e.clock, h = performance.now(); const f = () => { if (e.keeperBreakups.length && performance.now() - h < 4000) requestAnimationFrame(f); else r(+(e.clock - t0).toFixed(2)); }; f(); })"); r = await m
  ck(f"the fall{t}: about 1 second, no screen shake, no rings", k[2] == 1 and .85 <= g <= 1.25 and k[0] == 0 and k[1] == 0, [k, g])
  ck(f"the fall{t}: no flash; the screen does not light up", r['boxFlashesASecond'] <= 1 and r['biggestChangePct'] < 5, r)
  await pg.wait_for_timeout(700); ok = pg.get_by_role('button', name='OK', exact=True)  # the one-time kill crystals tip opens after the first kill
  if await ok.count(): await ok.first.click(); await pg.wait_for_timeout(400)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .5, 0, 0, 4400]); await pg.wait_for_timeout(500); k = await pg.evaluate(KILL)
  for i in range(6): await crop(pg, f"fall{tag}_{i}", k[3], k[4]); await pg.wait_for_timeout(90)
  ck(f"the fall{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def drake(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; tag = '_calm' if calm else ''
  await pg.evaluate(SPAWN, ['g', 'vaultdrake', .42, 1]); await pg.wait_for_timeout(900); m = asyncio.create_task(pg.evaluate(MEAS, [2500, 'g']))
  n = await pg.evaluate("() => new Promise(r => { const c = window.__c.g; let m = 0, life = 0; const t0 = performance.now(), f = () => { const s = c.sandGrains || []; m = Math.max(m, s.length); for (const x of s) life = Math.max(life, x.life); if (performance.now() - t0 < 2300) requestAnimationFrame(f); else r([m, life]); }; f(); })"); r = await m
  ck(f"Vault Drake{t}: {'no grains' if calm else 'one to four grains, gone in 0.6 s'}, no flash", (n[0] == 0 if calm else 1 <= n[0] <= 4 and n[1] <= .6) and r['boxFlashesASecond'] == 0, [n, r])
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultdrake', .5]); c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await pg.wait_for_timeout(700)
  for i in range(4): await crop(pg, f"drake{tag}_{i}", c[0], c[1], 190, 150); await pg.wait_for_timeout(230)
  await pg.evaluate("() => { window.__c.g.solidT = 1e6; }"); await pg.wait_for_timeout(800); r = await pg.evaluate(MEAS, [2500, 'g']); await crop(pg, f"drake_solid{tag}", c[0], c[1], 190, 150)
  ck(f"Vault Drake solid{t}: the edge is steady", r['boxFlashesASecond'] == 0, r); ck(f"Vault Drake{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def cost(b):
  pg = await level(b); out = {}; sp = await pg.evaluate(SPOTS, 3)
  for name, kinds, tw in (('older', ['runegolem', 'sandwraith'], 'ion'), ('new', ['vaultkeeper', 'vaultdrake'], 'phasesniper')):
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .015])
    for s in sp: await pg.evaluate(AT, [tw, *s])
    if name == 'new': await pg.evaluate("() => { let i = 0; for (const k in window.__c) { const c = window.__c[k]; if (c.type === 'vaultkeeper') { c.summonsUsed = 2; c.sandT = 1e6; } else if (i++ % 2) c.solidT = 1e6; } }")
    await pg.wait_for_timeout(800); out[name] = await pg.evaluate(M)
  ck("7 Keepers in sand, 7 drakes and three snipers add under 4 ms a frame (p95) [frames, median, p95, most]", out['new'][2] - out['older'][2] < 4, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1']); J = []
    if 'n' in PARTS: J += [sniper(b)]
    for k, f in (('k', keeper), ('f', fall), ('d', drake)):
      if k in PARTS: J += [f(b, False), f(b, True)]
    for i in range(0, len(J), 2): await asyncio.gather(*J[i:i + 2])
    if 'c' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
