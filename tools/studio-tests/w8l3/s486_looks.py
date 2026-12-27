"""S-486 looks in headless Chrome (Hydra Pools): flashing, calm motion, falls, the split, contrast, drawing time. Usage: python3 s486_looks.py WIDTH HEIGHT PORT PARTS
s = the Starfall Array's bolts and ring, plain, Meteor Rain and Star Spear; h = the Rift Hydra's walk and split; l = the Shade Lord's walk, hits, fall and how it shows in a Radar ring
(each normal and calm); g = how well the streaks stand out on the road, the rock and the water; c = drawing cost (run it alone).
Uses s440_looks.py's tools (w7l5). PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS. Flash = the box round a beast brightens and darkens by 0.1."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'w7l5'); sys.path.insert(0, os.path.dirname(HERE))
s = open(os.path.join(D, 's440_looks.py')).read(); __file__ = os.path.join(D, 's440_looks.py')
exec(s[s.index('import asyncio'):s.index('async def sniper')].replace('world=7, level=5', 'world=8, level=3').replace('s440_', 's486_'))
QUIET = lambda r, n=0: r['boxFlashesASecond'] <= n and r['biggestChangePct'] < 5
SHOW = "() => window.__c.g.camoVisAlpha"
async def star(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; sp = (await pg.evaluate(SPOTS, 1))[0]
  for spec, n in ((None, 'plain'), ('a', 'Rain'), ('b', 'Spear')):
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.rings = []; }"); await pg.evaluate(AT, ['starfall', *sp, spec]); await pg.evaluate(SPAWN, ['g', 'voidhulk', .5, 0, 0, 1e6])
    r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, t0 = performance.now(); let ring = null, shake = 0, shots = 0, seen = new Set(); const f = () => { shake = Math.max(shake, e.shakeTimer || 0); for (const p of e.projectiles) if (p.kind === 'starfall' && !seen.has(p)) { seen.add(p); shots++; } const g = e.rings.find(x => x.starfallStyle); if (g && !ring) ring = { r0: g.r0, r1: g.r1, life: g.life, still: !!g.still };
      performance.now() - t0 < 6000 ? requestAnimationFrame(f) : res({ ring, shake, shots, splash: window.__d.spec }); }; f(); })""")
    ck(f"{n}{t}: fires, one ring for half a second, no shake", r['shots'] and r['ring'] and r['ring']['life'] == .5 and r['ring']['still'] == calm and not r['shake'], r)
    m = await pg.evaluate(MEAS, [5000, 'g']); ck(f"{n}{t}: at most three flashes a second on the beast; the screen does not light up", QUIET(m, 3), m)
    c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]")
    await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.projectiles.some(p => p.kind === 'starfall' && p.progress > .6) || performance.now() - t0 > 6000) ? r() : requestAnimationFrame(f); f(); })"); await crop(pg, f"star_{n}{'_calm' if calm else ''}", c[0], c[1] + 50, 420, 380)
  ck(f"star{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def ok_tip(pg):
  o = pg.get_by_role('button', name='OK', exact=True)
  if await o.count(): await o.first.click(); await pg.wait_for_timeout(300)
async def beast(b, kind, arr, calm):
  pg = await level(b, calm); t = f" {kind}{' (calm)' if calm else ''}"; tag = kind + ('_calm' if calm else '')
  shade = kind == 'shadelord'; sp = (await pg.evaluate(SPOTS, 1))[0]
  if shade:
    await pg.evaluate(SPAWN, ['g', kind, .5, 0, 0, 1e5]); await pg.wait_for_timeout(700); a0 = await pg.evaluate(SHOW); await crop(pg, tag + '_hidden', *(await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]")), 260, 210)
    v = asyncio.create_task(pg.evaluate("() => new Promise(r => { const o = [], t0 = performance.now(), f = () => { o.push(window.__c.g.camoVisAlpha); performance.now() - t0 < 2500 ? requestAnimationFrame(f) : r(o); }; f(); })")); await pg.evaluate(AT, ['radar', *sp, None]); v = [x for x in await v if x is not None]
    ck(f"a Radar ring shows it smoothly{t}", v and max(v) >= .95 and STEADY(v), [a0, v[:1], v[-1:]])
  await pg.evaluate("() => { const e = window.__eng; e.creatures = []; window.__c = {}; }"); await pg.evaluate(SPAWN, ['g', kind, .46, 1, 0, 1e5]); await pg.wait_for_timeout(900); r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"walk{t}: no flash", QUIET(r, 1), r)
  c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, tag + '_walk', *c, 260, 210)
  if shade:
    m = asyncio.create_task(pg.evaluate(MEAS, [2500, 'g']))
    for _ in range(8): await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; e.damageCreature(c, 100, { damageType: 'physical', source: 'archer' }); }"); await pg.wait_for_timeout(260)
    r = await m; ck(f"shield hit about four times a second{t}: at most three flashes a second", QUIET(r, 3), r)
  for rnd in (0, 1):
    await pg.evaluate("() => { const e = window.__eng; e.creatures = []; window.__c = {}; }"); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.wait_for_timeout(900 if shade else 500)
    if rnd == 0: m = asyncio.create_task(pg.evaluate(MEAS, [1800, 'g'])); await pg.wait_for_timeout(250)
    k = await pg.evaluate("(a) => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; e.damageCreature(c, 1e6, { damageType: 'true', source: 'starfall' }); window.__t = e.clock; return [e[a].length, e.shakeTimer || 0, c.x, c.y, e.creatures.filter(z => z.type === 'nullswarm').length]; }", arr)
    if rnd == 0:
      g = await pg.evaluate("(a) => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e[a].length && performance.now() - h < 3000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })", arr); r = await m
      ck(f"fall{t}: about half a second, no shake, no flash", k[0] == 1 and not k[1] and .4 <= g <= .8 and QUIET(r, 1), [k, g, r]); await pg.wait_for_timeout(500); await ok_tip(pg)
    else:
      for i in range(4): await crop(pg, f"{tag}_fall{i}", k[2], k[3], 260, 210); await pg.wait_for_timeout(60)
  if not shade:
    # can a student count three? where the three stand and how much of each picture is covered, on a flat stretch and on a steep one
    for name, at in (('flat', .4), ('steep', .76)):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', kind, at, 1, 0, 1e5]); await pg.wait_for_timeout(400); await pg.evaluate("() => { const e = window.__eng; e.damageCreature(window.__c.g, 1e6, { damageType: 'true', source: 'starfall' }); }"); await pg.wait_for_timeout(700)
      q = await pg.evaluate("() => window.__eng.creatures.filter(z => z.type === 'nullswarm').map(z => [Math.round(z.x), Math.round(z.y)])"); ck(f"three small beasts come out{t}, {name} road", len(q) == 3, q); print('   three stand at', name, q)
      if len(q) == 3: await crop(pg, f"{tag}_three_{name}", q[1][0], q[1][1], 260, 210)
  ck(f"console clean{t}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
G = """([spec, where]) => { const e = window.__eng, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  e.creatures = []; e.particles = []; e.floatingTexts = []; e.ambientMotes = []; e.projectiles = []; e.rings = []; const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }, L = d => .2126 * lin(d[0]) + .7152 * lin(d[1]) + .0722 * lin(d[2]);
  const q = e.paths[0].pointAt(.5), a = where === 'road' ? q : where === 'rock' ? { x: 700, y: 740 } : { x: 720, y: 460 }, s = e.worldToScreen(a.x, a.y - (where === 'road' ? 2 : 20));
  const grab = () => { e.render(); c.canvas.width = 31; c.canvas.height = 15; c.drawImage(cv, s.x * k - 15, s.y * k - 7, 31, 15, 0, 0, 31, 15); const d = c.getImageData(0, 0, 31, 15).data, o = []; for (let i = 0; i < d.length; i += 4) o.push(L([d[i], d[i + 1], d[i + 2]])); return o; };
  const off = grab(); e.projectiles = [{ kind: 'starfall', x: a.x, y: a.y, sx: a.x, sy: a.y, tx: a.x, ty: a.y + 14, progress: 1, splashRadius: 90, sourceDef: { spec: spec === 'n' ? undefined : spec } }]; const on = grab(); e.projectiles = [];
  let m = 1; for (let i = 0; i < on.length; i++) m = Math.max(m, (Math.max(on[i], off[i]) + .05) / (Math.min(on[i], off[i]) + .05)); return +m.toFixed(2); }"""
async def contrast(b):
  for calm in (False, True):
    pg = await level(b, calm); r = {f'{n} {w}': await pg.evaluate(G, [n, w]) for n in 'nab' for w in ('road', 'rock', 'pool')}; ck(f"streaks stand out by 2.4 or more{' (calm)' if calm else ''}", min(r.values()) >= 2.4, r); print('   contrast', r); await pg.context.close()
async def cost(b):
  pg = await level(b); sp = await pg.evaluate(SPOTS, 3); out = {}
  for name, kinds, tw in (('older', ['voidhulk', 'obsidianknight'], 'photon'), ('new', ['rifthydra', 'shadelord'], 'starfall')):
    await pg.evaluate(CLEAR)
    for i in range(16): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .013, 0, 0, 1e6])
    for q in sp: await pg.evaluate(AT, [tw, *q[:2], None])
    await pg.wait_for_timeout(1500)
    out[name] = await pg.evaluate("() => new Promise(r => { const e = window.__eng, o = []; const f = () => { const t = performance.now(); e.render(); o.push(performance.now() - t); if (o.length < 150) requestAnimationFrame(f); else { o.sort((a, b) => a - b); r([+o[75].toFixed(2), +o[142].toFixed(2)]); } }; f(); })")
  ck("drawing 16 new beasts and three Starfalls costs about what 16 older ones do (middle, slow; ms)", out['new'][0] < out['older'][0] * 1.6 + .3, out); print('   cost', out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); J = []
    for c in (False, True):
      if 's' in PARTS: J.append(star(b, c))
      if 'h' in PARTS: J.append(beast(b, 'rifthydra', 'hydraBreakups', c))
      if 'l' in PARTS: J.append(beast(b, 'shadelord', 'shadeLordBreakups', c))
    if 'g' in PARTS: J.append(contrast(b))
    if 'c' in PARTS: J.append(cost(b))
    for j in J: await j
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})")
asyncio.run(main())
