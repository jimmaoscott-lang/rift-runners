"""S-403 looks in headless Chrome (Gilded Crypt): flashing, calm motion, drawing time. Usage: python3 s403_looks.py WIDTH HEIGHT PORT PARTS
g = the glow alone; r = the ray, several rays on one creature; w = a crowd under four rays, beside older towers and no towers; s = the spider breaking; c = drawing cost (run it alone).
Flashing is measured on the real pixels after every drawn frame: brightness (0 to 1) of the creature's box, and how much of the
battlefield changes by 0.1 or more. One flash = up and back down (or down and up) by 0.1 or more. The limit used in web
accessibility rules (WCAG 2.3.1) is three flashes in any second. PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l3_play.py')).read()
exec(src[src.index('R = []'):src.index('def counts')])
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
Wd, Ht, PORT, PARTS = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s403'); os.makedirs(OUT, exist_ok=True)
SPOTS = """(n) => { const e = window.__eng, q = e.paths[0].pointAt(.5), out = []; for (let r = 90; r < 300 && out.length < n; r += 15) for (let a = 0; a < 24 && out.length < n; a++) { const x = q.x + r * Math.cos(a * Math.PI / 12), y = q.y + r * Math.sin(a * Math.PI / 12);
  if (out.every(o => Math.hypot(o[0] * 1600 - x, o[1] * 900 - y) > 85) && Math.abs(y - q.y) > 60 && e.evaluateFreePlacement(x, y, 'gammaray').valid) out.push([x / 1600, y / 900]); } return out; }"""
# After each drawn frame: mean brightness of the box round creature g, and a 64 x 36 brightness grid of the whole battlefield.
MEAS = """(a) => new Promise(res => { const [ms, key] = a, e = window.__eng, cv = document.querySelector('canvas'), o = e.render.bind(e);
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c.getContext('2d', { willReadFrequently: true }); }; const b = mk(24, 24), f = mk(64, 36);
  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; const lum = d => { const r = []; for (let i = 0; i < d.length; i += 4) r.push(.2126 * lin(d[i]) + .7152 * lin(d[i + 1]) + .0722 * lin(d[i + 2])); return r; };
  const box = [], grid = [], t = [], T0 = performance.now(), k = cv.width / cv.getBoundingClientRect().width;
  e.render = (...x) => { o(...x); const c = window.__c && window.__c[key]; t.push(performance.now() - T0);
    if (c) { const p = e.worldToScreen(c.x - 50, c.y - 90), q = e.worldToScreen(c.x + 50, c.y + 12); b.clearRect(0, 0, 24, 24); b.drawImage(cv, p.x * k, p.y * k, (q.x - p.x) * k, (q.y - p.y) * k, 0, 0, 24, 24); const l = lum(b.getImageData(0, 0, 24, 24).data); box.push(l.reduce((s, v) => s + v, 0) / l.length); }
    f.drawImage(cv, 0, 0, 64, 36); grid.push(lum(f.getImageData(0, 0, 64, 36).data)); };
  setTimeout(() => { e.render = o; delete e.render;
    const flashes = v => { let n = 0, ext = v[0], dir = 0, at = [], lo = v[0], hi = v[0]; for (let i = 1; i < v.length; i++) { lo = Math.min(lo, v[i]); hi = Math.max(hi, v[i]);
        if (dir <= 0 && v[i] - lo >= .1) { at.push(t[i]); dir = 1; hi = v[i]; } else if (dir >= 0 && hi - v[i] >= .1) { at.push(t[i]); dir = -1; lo = v[i]; } } return at; };
    const worst = at => { let m = 0; for (let i = 0; i < at.length; i++) { let j = i; while (j < at.length && at[j] - at[i] < 1000) j++; m = Math.max(m, j - i); } return Math.floor(m / 2); };
    let area = 0; for (let i = 1; i < grid.length; i++) { let n = 0; for (let j = 0; j < 2304; j++) if (Math.abs(grid[i][j] - grid[i - 1][j]) >= .1) n++; area = Math.max(area, n); }
    let cells = 0, cm = 0; if (grid.length) for (let j = 0; j < 2304; j++) { const w = worst(flashes(grid.map(g => g[j]))); if (w > 3) cells++; cm = Math.max(cm, w); }
    const mean = grid.map(g => g.reduce((s, v) => s + v, 0) / 2304);
    res({ frames: t.length, box: box.length ? [Math.min(...box), Math.max(...box)].map(v => +v.toFixed(3)) : null, boxFlashesASecond: box.length ? worst(flashes(box)) : 0, screenMean: [Math.min(...mean), Math.max(...mean)].map(v => +v.toFixed(4)), biggestChangePct: +(area / 23.04).toFixed(1), cellsOver3: cells, worstCell: cm }); }, ms); })"""
async def level(b, calm=False, diff='Normal'):
  pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff=diff, reduced=calm); await pg.wait_for_timeout(4500); await pg.evaluate(CLEAR); return pg
async def glow(b, speed, calm, kind):
  pg = await level(b, calm); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.evaluate("s => { const e = window.__eng, c = window.__c.g; e.speed = s; c.glowDps = 42; c.glowT = 1e6; }", speed); await pg.wait_for_timeout(400)
  # The damage numbers are text of their own; measure with and without them
  r = await pg.evaluate(MEAS, [4000, 'g']); await pg.evaluate("() => { window.__eng.spawnFloatingText = () => {}; }"); await pg.wait_for_timeout(1200); q = await pg.evaluate(MEAS, [4000, 'g'])
  n = f"{kind}, {speed}x{' calm' if calm else ''}"; ck(f"the glow on a {n}: no flash", r['boxFlashesASecond'] == 0 and q['boxFlashesASecond'] == 0 and q['box'][1] - q['box'][0] < .05, [r, q])
  await pg.evaluate("() => { window.__eng.speed = 1; window.__c.g.glowT = .6; }")  # the end fades once
  v = await pg.evaluate("() => new Promise(r => { const c = window.__c.g, o = []; const f = () => { o.push(c.glowT); if (c.glowT > 0) requestAnimationFrame(f); else r(o); }; f(); })"); ck(f"the glow on a {n}: fades once", all(v[i] <= v[i - 1] for i in range(1, len(v))), len(v)); await pg.context.close()
async def ray(b, speed, calm, n, spec, tower='gammaray'):
  pg = await level(b, calm); sp = await pg.evaluate(SPOTS, n)
  for s in sp: await pg.evaluate(AT, [tower, *s, spec])
  await pg.evaluate("s => { const e = window.__eng; e.speed = s; e.defenders.forEach((d, i) => { d.cd = i * .27; }); }", speed); await pg.evaluate(SPAWN, ['g', 'gildedbeetle', .5]); await pg.wait_for_timeout(1500)
  hf = await pg.evaluate("""() => new Promise(r => { const c = window.__c.g, t0 = performance.now(); let n = 0, l = 0; const f = () => { if (c.hitFlash > 0 && !l) n++; l = c.hitFlash > 0; if (performance.now() - t0 < 4000) requestAnimationFrame(f); else r(n / 4); }; f(); })""")
  r = await pg.evaluate(MEAS, [5000, 'g']); r['whiteHitFlashesASecond'] = hf; r['rays'] = len(sp)
  if tower != 'gammaray': print('OLDER', tower, r, flush=True); await pg.context.close(); return
  name = f"{len(sp)} ray(s){' ' + {'a': 'Gamma Burst', 'b': 'Core Ray'}[spec] if spec else ''}, {speed}x{' calm' if calm else ''}"
  ck(f"{name}: the creature flashes at most three times a second", r['boxFlashesASecond'] <= 3, r); ck(f"{name}: the screen does not light up", r['screenMean'][1] - r['screenMean'][0] < .01 and r['biggestChangePct'] < 5, [r['screenMean'], r['biggestChangePct']])
  # Pause on the drawn frame just after a ray, so the ray and the ring are still there
  rings = await pg.evaluate("""() => new Promise(r => { const e = window.__eng, t0 = performance.now(), f = () => { if (e.lightningArcs.some(a => a.style === 'gammaray' && a.age < .06)) { e.paused = true; r(e.rings.filter(x => x.gammaStyle).length); } else if (performance.now() - t0 > 4000) r(-1); else requestAnimationFrame(f); }; f(); })""")
  await pg.wait_for_timeout(120); await pg.screenshot(path=f"{OUT}/s403_ray{n}{spec or ''}_{speed}x{'_calm' if calm else ''}_{Wd}.png")
  if spec == 'a': ck(f"{name}: {'no spreading ring' if calm else 'the ring shows'}", rings == 0 if calm else rings > 0, rings)
  await pg.context.close()
async def wave(b, name, tower, spec, prep='', calm=False):
  # A standing crowd, so walking does not count as flashing. Older towers are the yardstick.
  pg = await level(b, calm); sp = await pg.evaluate(SPOTS, 4)
  for s in sp: await pg.evaluate(AT, [tower, *s, spec])
  await pg.evaluate("""() => { const e = window.__eng, T = ['gildedbeetle', 'crystalspider', 'jettrooper', 'tombswarm']; e.speed = 2; e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); for (let i = 0; i < 16; i++) { e.spawnCreature(T[i % 4], 1, .40 + i * .013, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.hp = c.maxHp = 1e6; } }""")
  if prep: await pg.evaluate(prep)
  await pg.wait_for_timeout(500); r = await pg.evaluate(MEAS, [7000, 'none']); C[name] = r; CELL[0] = await pg.evaluate("() => { const q = document.querySelector('canvas').getBoundingClientRect(); return q.width * q.height / 2304; }")
  await pg.screenshot(path=f"{OUT}/s403_crowd_{name.replace(' ', '_')}_{Wd}.png"); ck(f"console clean, {name}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
C = {}; CELL = [0]
NOTEXT = "() => { window.__eng.spawnFloatingText = () => {}; }"
NOHIT = "() => { const e = window.__eng; e.spawnFloatingText = () => {}; const o = e.damageCreature; e.damageCreature = function (c, ...a) { const r = o.call(this, c, ...a); c.hitFlash = 0; return r; }; }"
async def split(b, calm):
  pg = await level(b, calm); await pg.evaluate(SPAWN, ['g', 'crystalspider', .5]); await pg.wait_for_timeout(300)
  r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, c = window.__c.g; c.maxHp = 260; c.hp = 1; e.damageCreature(c, 50, { damageType: 'physical', source: 'rocket' }); const chips = () => e.particles.filter(p => p.kind === 'crystalChip').length, n = chips(), t0 = e.clock, h = performance.now();
    const txt = Object.values(e).some(v => Array.isArray(v) && v.some(x => x && x.text === 'SPLIT!')); const texts = Object.values(e).filter(Array.isArray).flat().filter(x => x && x.text === 'SPLIT!').length;
    const f = () => { if (chips() || performance.now() - h < 100) requestAnimationFrame(f); else res({ n, txt, texts, gone: +(e.clock - t0).toFixed(2), rings: e.rings.length }); }; f(); })""")
  ck(f"the spider breaks{' calm' if calm else ''}: {'no chips' if calm else 'six to eight chips, gone in about half a second'}, one SPLIT!", (r['n'] == 0 if calm else 6 <= r['n'] <= 8 and r['gone'] <= .6) and r['texts'] == 1, r)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'crystalspider', .5]); await pg.wait_for_timeout(1500)
  await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; c.maxHp = 260; c.hp = 1; e.damageCreature(c, 50, { damageType: 'physical', source: 'rocket' }); setTimeout(() => { e.paused = true; }, 170); }"); await pg.wait_for_timeout(500); await pg.screenshot(path=f"{OUT}/s403_split{'_calm' if calm else ''}_{Wd}.png")
  await pg.evaluate("() => { window.__eng.paused = false; }"); m = {}
  for k in ('gildedbeetle', 'crystalspider'):
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', k, .1, 1]); await pg.wait_for_timeout(300)
    m[k] = await pg.evaluate("() => new Promise(r => { const c = window.__c.g, a = c.animPhase, t = window.__eng.clock; setTimeout(() => r((c.animPhase - a) / (window.__eng.clock - t)), 2500); })")
  print('     steps a second', {'beetle': round(m['gildedbeetle'] * .46 / 3.1416, 2), 'spider': round(m['crystalspider'] * 2.2 / 3.1416, 2)}); await pg.context.close()
M = """() => new Promise((res) => { const e = window.__eng, o = e.render.bind(e), t = []; e.render = (...a) => { const s = performance.now(); o(...a); t.push(performance.now() - s); }; setTimeout(() => { e.render = o; t.sort((a, b) => a - b); res([t.length, +t[t.length >> 1].toFixed(2), +t[Math.floor(t.length * .95)].toFixed(2), +t[t.length - 1].toFixed(1)]); }, 5000); })"""
async def cost(b):
  pg = await level(b); out = {}; sp = await pg.evaluate(SPOTS, 4)
  for name, kinds, tw in (('older', ['runegolem', 'glyphwisp'], 'arclance'), ('new', ['gildedbeetle', 'crystalspider'], 'gammaray')):
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .015])
    for s in sp: await pg.evaluate(AT, [tw, *s])
    if tw == 'gammaray': await pg.evaluate("() => { for (const k in window.__c) { window.__c[k].glowDps = 14; window.__c[k].glowT = 1e6; } }")
    out[name] = await pg.evaluate(M)
  ck("14 glowing creatures and four rays add under 4 ms a frame (p95)", out['new'][2] - out['older'][2] < 4, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1'])
    J = []
    if 'g' in PARTS: J += [glow(b, 1, False, 'gildedbeetle'), glow(b, 2, False, 'crystalspider'), glow(b, 1, True, 'crystalspider')]
    if 'r' in PARTS: J += [ray(b, 1, False, 1, None), ray(b, 2, False, 4, 'b'), ray(b, 1, False, 1, 'a'), ray(b, 1, True, 1, 'a'), ray(b, 2, False, 4, None, 'archer'), ray(b, 2, False, 4, 'b', 'arclance')]
    if 'w' in PARTS: J += [wave(b, 'four Core Rays', 'gammaray', 'b'), wave(b, 'four Core Rays no numbers', 'gammaray', 'b', NOTEXT), wave(b, 'four Core Rays no numbers no hit flash', 'gammaray', 'b', NOHIT), wave(b, 'four Arc Lances no numbers', 'arclance', 'b', NOTEXT), wave(b, 'four archers no numbers', 'archer', None, NOTEXT), wave(b, 'no towers', 'gammaray', 'b', '() => { window.__eng.defenders = []; }')]
    if 's' in PARTS: J += [split(b, False), split(b, True)]
    for i in range(0, len(J), 2): await asyncio.gather(*J[i:i + 2])
    if 'w' in PARTS:
      # WCAG 2.3.1 small safe area: under 21,824 px flashing together. Cells are counted as if they all flashed at once and touched.
      px = {k: round(v['cellsOver3'] * CELL[0]) for k, v in C.items()}; ck('a crowd under four Core Rays: the flickering spots add up to less than the 21,824 px limit', px['four Core Rays'] < 21824, {k: [px[k], v['cellsOver3'], v['biggestChangePct']] for k, v in C.items()})
    if 'c' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
