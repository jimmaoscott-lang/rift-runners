"""S-423 looks in headless Chrome (Shifting Sands): flashing, calm motion, drawing time. Usage: python3 s423_looks.py WIDTH HEIGHT PORT PARTS
b = the beam on one creature (1 beam, 4 Ion Spears); w = the Sand Wraith as sand and turning solid; t = the Shadow Twin breaking;
c = a standing crowd under four Ion Spears, beside no towers; k = drawing cost (run it alone).
The measuring is s403_looks.py's (w7l3): brightness of the real pixels after every drawn frame; one flash = up and back by 0.1.
PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l4_play.py')).read(); exec(src[src.index('R = []'):src.index('def counts')])
old = open(os.path.join(HERE, '..', 'w7l3', 's403_looks.py')).read()
exec(old[old.index('SPOTS = '):old.index('async def level')].replace("'gammaray'", "'ion'")); exec(old[old.index('M = """'):old.index('async def cost')])
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
Wd, Ht, PORT, PARTS = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s423'); os.makedirs(OUT, exist_ok=True)
async def level(b, calm=False):
  pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff='Normal', reduced=calm); await pg.wait_for_timeout(4500); await pg.evaluate(CLEAR); return pg
COUNT = """(ms) => new Promise(r => { const e = window.__eng, c = window.__c.g, t0 = performance.now(); let n = 0, l = 0, txt = 0; const o = e.spawnFloatingText.bind(e); e.spawnFloatingText = (...a) => { txt++; return o(...a); };
  const f = () => { if (c.hitFlash > 0 && !l) n++; l = c.hitFlash > 0; if (performance.now() - t0 < ms) requestAnimationFrame(f); else { e.spawnFloatingText = o; r({ white: n / (ms / 1000), numbers: txt / (ms / 1000), stacks: Math.max(...e.defenders.map(d => d.beamStacks || 0)) }); } }; f(); })"""
async def beam(b, speed, calm, n, spec, kind='runegolem'):
  pg = await level(b, calm); sp = await pg.evaluate(SPOTS, n)
  for s in sp: await pg.evaluate(AT, ['ion', *s, spec])
  await pg.evaluate("s => { const e = window.__eng; e.speed = s; e.defenders.forEach((d, i) => { d.cd = i * .11; }); }", speed); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.wait_for_timeout(2500)
  h = await pg.evaluate(COUNT, 4000); r = await pg.evaluate(MEAS, [5000, 'g']); r.update(h)
  name = f"{len(sp)} {'Ion Spear' if spec == 'b' else 'Ion Beam'}(s) on a {kind}, {speed}x{' calm' if calm else ''}"
  ck(f"{name}: the creature flashes at most three times a second", r['boxFlashesASecond'] <= 3, r)
  ck(f"{name}: the screen does not light up", r['screenMean'][1] - r['screenMean'][0] < .01 and r['biggestChangePct'] < 5, [r['screenMean'], r['biggestChangePct']])
  ck(f"{name}: the beam is on and at full strength", r['stacks'] >= 7, r['stacks'])
  print('     white hit blinks a second', r['white'], ' numbers a second', r['numbers'], flush=True)
  await pg.evaluate("() => { window.__eng.paused = true; }"); await pg.wait_for_timeout(150); await pg.screenshot(path=f"{OUT}/s423_beam{n}{spec or ''}_{kind}_{speed}x{'_calm' if calm else ''}_{Wd}.png")
  ck(f"{name}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def wraith(b, calm):
  pg = await level(b, calm); tag = ' calm' if calm else ''
  await pg.evaluate(SPAWN, ['g', 'sandwraith', .2, 1]); await pg.wait_for_timeout(1200)
  r = await pg.evaluate(MEAS, [3000, 'g'])
  g = await pg.evaluate("() => new Promise(r => { const c = window.__c.g; let m = 0, life = 0; const t0 = performance.now(), f = () => { const s = c.sandGrains || []; m = Math.max(m, s.length); for (const x of s) life = Math.max(life, x.life); if (performance.now() - t0 < 2500) requestAnimationFrame(f); else r({ most: m, life }); }; f(); })")
  ck(f"a Sand Wraith as sand{tag}: {'no grains' if calm else 'one to four grains, each gone in 0.6 s'}", g['most'] == 0 if calm else 1 <= g['most'] <= 4 and g['life'] <= .6, g)
  ck(f"a Sand Wraith as sand{tag}: it does not flash", r['boxFlashesASecond'] == 0, r)
  await pg.evaluate("() => { window.__eng.paused = true; }"); await pg.wait_for_timeout(120); await pg.screenshot(path=f"{OUT}/s423_sand{'_calm' if calm else ''}_{Wd}.png"); await pg.evaluate("() => { window.__eng.paused = false; }")
  # standing, one Ion Beam hit: solid for 3 seconds, then sand again; the look goes up once and down once
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'sandwraith', .5]); sp = await pg.evaluate(SPOTS, 1); await pg.evaluate(AT, ['ion', *sp[0], None]); await pg.wait_for_timeout(200)
  v = await pg.evaluate("""() => new Promise(r => { const e = window.__eng, c = window.__c.g, o = [], t0 = e.clock; let texts = 0, cut = false; const sf = e.spawnFloatingText.bind(e); e.spawnFloatingText = (x, y, t, ...a) => { if (t === 'SOLID!') texts++; return sf(x, y, t, ...a); };
    const f = () => { o.push([+(e.clock - t0).toFixed(2), +(c.solidVis || 0).toFixed(3), (c.solidT || 0) > 0 ? 1 : 0]); if (!cut && (c.solidVis || 0) >= 1 && e.clock - t0 > 1.5) { e.defenders = []; cut = e.clock - t0; }
      if (e.clock - t0 < 9 && !(cut && (c.solidVis || 0) === 0)) requestAnimationFrame(f); else { e.spawnFloatingText = sf; r({ o, texts, cut }); } }; f(); })""")
  vis = [x[1] for x in v['o']]; top = vis.index(max(vis)); last1 = max(i for i, x in enumerate(vis) if x >= 1) if max(vis) >= 1 else -1
  up = all(vis[i] >= vis[i - 1] for i in range(1, top + 1)); down = all(vis[i] <= vis[i - 1] for i in range(last1 + 1, len(vis)))
  ck(f"a wraith under an Ion Beam{tag}: it turns solid, the look rises once, and falls once after the beam is gone", max(vis) >= 1 and up and down and vis[-1] == 0, [v['cut'], v['o'][-1], len(vis)])
  ck(f"a wraith under an Ion Beam{tag}: SOLID! shows once", v['texts'] == 1, v['texts'])
  solid_for = v['o'][-1][0] - v['cut'] if v['cut'] else 0
  ck(f"a wraith under an Ion Beam{tag}: sand again about 3 seconds after the last hit", 2.6 <= solid_for <= 3.9, solid_for)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'sandwraith', .5]); await pg.evaluate(AT, ['ion', *sp[0], None]); await pg.wait_for_timeout(1500)
  r = await pg.evaluate(MEAS, [4000, 'g']); ck(f"a solid wraith under the beam{tag}: the edge is steady", r['boxFlashesASecond'] == 0 and r['box'][1] - r['box'][0] < .08, r)
  await pg.evaluate("() => { window.__eng.paused = true; }"); await pg.wait_for_timeout(120); await pg.screenshot(path=f"{OUT}/s423_solid{'_calm' if calm else ''}_{Wd}.png")
  ck(f"wraith{tag}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def twin(b, calm):
  pg = await level(b, calm); await pg.evaluate(SPAWN, ['g', 'shadowtwin', .5]); await pg.wait_for_timeout(300)
  r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, c = window.__c.g; let texts = 0; const sf = e.spawnFloatingText.bind(e); e.spawnFloatingText = (x, y, t, ...a) => { if (t === 'SPLIT!') texts++; return sf(x, y, t, ...a); };
    c.maxHp = 260; c.hp = 1; c.revealT = 9; e.damageCreature(c, 50, { damageType: 'energy', source: 'laser' }); const smoke = () => e.particles.filter(p => p.kind === 'smoke').length, n = smoke(), t0 = e.clock, h = performance.now();
    const f = () => { if (smoke() || performance.now() - h < 100) requestAnimationFrame(f); else res({ n, texts, gone: +(e.clock - t0).toFixed(2), wisps: e.creatures.filter(x => x.type === 'glyphwisp').length }); }; f(); })""")
  ck(f"the Shadow Twin breaks{' calm' if calm else ''}: {'no smoke' if calm else 'seven puffs, gone in about half a second'}, one SPLIT!, two Glyph Wisps", (r['n'] == 0 if calm else r['n'] == 7 and r['gone'] <= .62) and r['texts'] == 1 and r['wisps'] == 2, r)
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'shadowtwin', .5]); await pg.wait_for_timeout(600)
  await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; c.maxHp = 260; c.hp = 1; e.damageCreature(c, 50, { damageType: 'energy', source: 'laser' }); setTimeout(() => { e.paused = true; }, 170); }"); await pg.wait_for_timeout(500); await pg.screenshot(path=f"{OUT}/s423_twin{'_calm' if calm else ''}_{Wd}.png")
  ck(f"twin{' calm' if calm else ''}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
C = {}; CELL = [0]
async def crowd(b, name, towers, prep=''):
  pg = await level(b); sp = await pg.evaluate(SPOTS, 4)
  if towers:
    for s in sp: await pg.evaluate(AT, ['ion', *s, 'b'])
  await pg.evaluate("""() => { const e = window.__eng, T = ['sandwraith', 'shadowtwin', 'jettrooper', 'tombswarm']; e.speed = 2; e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); for (let i = 0; i < 16; i++) { e.spawnCreature(T[i % 4], 1, .40 + i * .013, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.hp = c.maxHp = 1e6; } }""")
  if prep: await pg.evaluate(prep)
  await pg.wait_for_timeout(500); r = await pg.evaluate(MEAS, [7000, 'none']); C[name] = r; CELL[0] = await pg.evaluate("() => { const q = document.querySelector('canvas').getBoundingClientRect(); return q.width * q.height / 2304; }")
  await pg.screenshot(path=f"{OUT}/s423_crowd_{name.replace(' ', '_')}_{Wd}.png"); ck(f"console clean, {name}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
NOTEXT = "() => { window.__eng.spawnFloatingText = () => {}; }"
async def cost(b):
  pg = await level(b); out = {}; sp = await pg.evaluate(SPOTS, 4)
  for name, kinds, tw in (('older', ['runegolem', 'glyphwisp'], 'arclance'), ('new', ['sandwraith', 'shadowtwin'], 'ion')):
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .015])
    for s in sp: await pg.evaluate(AT, [tw, *s])
    if tw == 'ion': await pg.evaluate("() => { let i = 0; for (const k in window.__c) { if (i++ % 4 === 0) window.__c[k].solidT = 1e6; } }")
    await pg.wait_for_timeout(800); out[name] = await pg.evaluate(M)
  ck("14 wraiths and twins (some solid) and four beams add under 4 ms a frame (p95)", out['new'][2] - out['older'][2] < 4, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1'])
    J = []
    if 'b' in PARTS: J += [beam(b, 1, False, 1, None), beam(b, 2, False, 4, 'b'), beam(b, 1, True, 1, None), beam(b, 2, False, 4, 'b', 'sandwraith')]
    if 'w' in PARTS: J += [wraith(b, False), wraith(b, True)]
    if 't' in PARTS: J += [twin(b, False), twin(b, True)]
    if 'c' in PARTS: J += [crowd(b, 'four Ion Spears', True), crowd(b, 'four Ion Spears no numbers', True, NOTEXT), crowd(b, 'no towers', False)]
    for i in range(0, len(J), 2): await asyncio.gather(*J[i:i + 2])
    if 'c' in PARTS:
      px = {k: round(v['cellsOver3'] * CELL[0]) for k, v in C.items()}; ck('a crowd under four Ion Spears: the flickering spots add up to less than the 21,824 px limit', px['four Ion Spears'] < 21824, {k: [px[k], v['cellsOver3'], v['biggestChangePct']] for k, v in C.items()})
    if 'k' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
