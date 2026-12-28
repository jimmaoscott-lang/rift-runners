"""S-508 looks in headless Chrome (Blackout Hollow): flashing, calm motion, falls, contrast, drawing time. Usage: python3 s508_looks.py WIDTH HEIGHT PORT PARTS
n = the Nova Bomb loading, its shell and ring (plain, Supernova, Nova Shell); j = a moth jams a tower; m = Gloom Moth walk and fall; d = Prism Drake flight and fall
(each normal and calm); g = how well the ring stands out on the road, the floor and the rim; c = drawing cost with a full Wave 7 (run it alone).
Uses s440_looks.py's tools (w7l5). PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS. Flash = the box round a thing brightens and darkens by 0.1."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'w7l5'); sys.path.insert(0, os.path.dirname(HERE))
s = open(os.path.join(D, 's440_looks.py')).read(); __file__ = os.path.join(D, 's440_looks.py')
exec(s[s.index('import asyncio'):s.index('async def sniper')].replace('world=7, level=5', 'world=8, level=4').replace('s440_', 's508_'))
src = open(os.path.join(D, 'w7l5_play.py')).read(); exec(src[src.index('LIVE = """'):src.index('HITS = ')].split('\ndef ')[0].split('\nasync def ')[0])
QUIET = lambda r, n=0: r['boxFlashesASecond'] <= n and r['biggestChangePct'] < 5
# watch the tower: the brightness of the middle of its glass ball, frame by frame, with the time to the next shot
CORE = """(ms) => new Promise(r => { const e = window.__eng, d = e.defenders[0], cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), o = [], t0 = performance.now(); c.canvas.width = 9; c.canvas.height = 9;
  const f = () => { const p = e.worldToScreen(window.__ball[0], window.__ball[1]); c.drawImage(cv, p.x * k - 4, p.y * k - 4, 9, 9, 0, 0, 9, 9); const q = c.getImageData(0, 0, 9, 9).data; let s = 0; for (let i = 0; i < q.length; i += 4) s += .2126 * q[i] + .7152 * q[i + 1] + .0722 * q[i + 2]; o.push([+e.clock.toFixed(2), +Math.max(0, d.cd).toFixed(2), Math.round(s / 81)]); performance.now() - t0 < ms ? requestAnimationFrame(f) : r(o); }; f(); })"""
async def nova(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; sp = (await pg.evaluate(SPOTS, 1))[0]
  for spec, n, r1 in ((None, 'plain', 130), ('a', 'Supernova', 156), ('b', 'Nova Shell', 91)):
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.rings = []; }"); await pg.evaluate(AT, ['nova', *sp, spec]); await pg.evaluate(SPAWN, ['g', 'voidhulk', .5, 0, 0, 1e6])
    # the glow is watched on the tower itself, and the flash measure sits on the tower too
    await pg.evaluate("() => { const e = window.__eng, d = e.defenders[0]; window.__c.t = { x: d.pad.x, y: d.pad.y }; window.__ball = [d.pad.x, d.pad.y - 62]; }")
    m = asyncio.create_task(pg.evaluate(MEAS, [8000, 't'])); core = asyncio.create_task(pg.evaluate(CORE, 8000))
    r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, t0 = performance.now(); let shake = 0; const seen = new Set(), rings = []; const f = () => { shake = Math.max(shake, e.shakeTimer || 0); for (const g of e.rings) if (g.novaStyle && !seen.has(g)) { seen.add(g); rings.push([Math.round(g.r1), g.life, !!g.still, Math.round(g.r0)]); } performance.now() - t0 < 7800 ? requestAnimationFrame(f) : res({ rings, shake }); }; f(); })""")
    m = await m; core = await core
    ck(f"{n}{t}: one ring a shot to the edge of the blast ({r1}), 0.7 seconds, no shake", r['rings'] and all(x[0] == r1 and x[1] == .7 and x[2] == calm and (not calm or x[3] == r1) for x in r['rings']) and len(r['rings']) <= 2 and not r['shake'], r)
    ck(f"{n}{t}: the tower does not flash and the screen does not light up", QUIET(m, 0), m)
    # between two shots the ball only gets brighter
    cut = [i for i in range(1, len(core)) if core[i][1] > core[i - 1][1] + 2]; a = cut[0] + 3 if cut else 0; e = cut[1] if len(cut) > 1 else len(core); seg = [x[2] for x in core[a:e]]; third = max(1, len(seg) // 3)
    mid = lambda v: sorted(v)[len(v) // 2]; q = [mid(seg[i * third:(i + 1) * third]) for i in range(3)] if len(seg) > 9 else []
    ck(f"{n}{t}: the core {'stays still' if calm else 'grows brighter as it loads'}", q and (abs(q[2] - q[0]) <= 6 if calm else q[0] <= q[1] <= q[2] and q[2] - q[0] >= 8), [q, core[a][:3] if core else 0, core[e - 1][:3]])
    c = await pg.evaluate("() => { const d = window.__eng.defenders[0]; return [d.pad.x, d.pad.y]; }")
    if spec is None:
      for nm, cond in (('dim', 'd.cd > 4.6'), ('mid', 'd.cd < 3 && d.cd > 1.5'), ('full', 'd.cd < .5 && d.cd > .05')):
        await pg.evaluate("() => new Promise(r => { const e = window.__eng, d = e.defenders[0], t0 = performance.now(); const f = () => ((" + cond + ") || performance.now() - t0 > 9000) ? r() : requestAnimationFrame(f); f(); })"); await crop(pg, f"nova_{nm}{'_calm' if calm else ''}", c[0], c[1], 170, 150)
    await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.projectiles.some(p => p.kind === 'nova' && p.progress > .5) || performance.now() - t0 > 9000) ? r() : requestAnimationFrame(f); f(); })"); g = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, f"nova_{n}_fly{'_calm' if calm else ''}", g[0], g[1] + 40, 420, 380)
    await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.rings.some(p => p.novaStyle && p.age > .2) || performance.now() - t0 > 9000) ? r() : requestAnimationFrame(f); f(); })"); await crop(pg, f"nova_{n}_ring{'_calm' if calm else ''}", g[0], g[1] + 40, 420, 380)
  ck(f"nova{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def jam(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; sp = (await pg.evaluate(SPOTS, 1))[0]
  await pg.evaluate(AT, ['nova', *sp, None]); await pg.evaluate(SPAWN, ['g', 'gloommoth', .5, 0, 0, 1e6]); await pg.evaluate("() => { const d = window.__eng.defenders[0]; window.__c.g.speed = 0; window.__c.g.baseSpeed = 0; window.__c.t = { x: d.pad.x, y: d.pad.y }; }")
  m = asyncio.create_task(pg.evaluate(MEAS, [9000, 't']))
  r = await pg.evaluate("""() => new Promise(res => { const e = window.__eng, t0 = performance.now(), seen = new Set(), o = []; let j = 0, was = false; const f = () => { for (const a of e.lightningArcs) if (a.style === 'hornet_jam' && !seen.has(a)) { seen.add(a); o.push([a.life, a.color, Math.round(Math.hypot(a.points[0].x - window.__c.g.x, a.points[0].y - window.__c.g.y))]); } const n = e.defenders[0].jamTimer > 0; if (n && !was) j++; was = n; performance.now() - t0 < 8800 ? requestAnimationFrame(f) : res({ o, j }); }; f(); })"""); m = await m
  ck(f"a jam{t}: one thin yellow line from the moth each time, gone in 0.3 seconds", r['j'] >= 2 and len(r['o']) == r['j'] and all(x[0] == .3 and x[1] == '#facc15' and x[2] < 40 for x in r['o']), r); ck(f"a jam{t}: no flash", QUIET(m, 1), m)
  await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.lightningArcs.some(a => a.style === 'hornet_jam' && a.age > .05) || performance.now() - t0 > 6000) ? r() : requestAnimationFrame(f); f(); })"); c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, 'jam' + ('_calm' if calm else ''), c[0], c[1] + 40, 420, 330); await pg.context.close()
async def beast(b, kind, arr, calm):
  pg = await level(b, calm); t = f" {kind}{' (calm)' if calm else ''}"; tag = kind + ('_calm' if calm else '')
  await pg.evaluate(SPAWN, ['g', kind, .46, 1, 0, 1e5]); await pg.wait_for_timeout(900); r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"moves{t}: no flash", QUIET(r, 1), r)
  for i in range(3): c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, f"{tag}_walk{i}", *c, 200, 160); await pg.wait_for_timeout(180)
  if kind == 'gloommoth':
    await pg.evaluate(CLEAR)
    for i in range(10): await pg.evaluate(SPAWN, [f'm{i}', kind, .42 + i * .02, 1, 0, 1e5])
    q = await pg.evaluate("() => { const e = window.__eng; return [new Set(e.creatures.map(c => (c.scuttleOffset || 0).toFixed(2))).size, new Set(e.creatures.map(c => (c.scuttleRate || 0).toFixed(3))).size]; }"); ck(f"ten moths do not step together{t}", q[0] >= 9 and q[1] >= 8, q); await pg.wait_for_timeout(400); c = await pg.evaluate("() => [window.__c.m5.x, window.__c.m5.y]"); await crop(pg, tag + '_swarm', *c, 520, 200)
  for rnd in (0, 1):
    await pg.evaluate("() => { const e = window.__eng; e.creatures = []; window.__c = {}; }"); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.wait_for_timeout(500)
    if rnd == 0: m = asyncio.create_task(pg.evaluate(MEAS, [1800, 'g'])); await pg.wait_for_timeout(250)
    k = await pg.evaluate("(a) => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; e.particles = []; e.damageCreature(c, 1e6, { damageType: 'true', source: 'starfall' }); window.__t = e.clock; return [e[a].length, e.shakeTimer || 0, c.x, c.y, e.particles.length]; }", arr)
    if rnd == 0:
      g = await pg.evaluate("(a) => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e[a].length && performance.now() - h < 3000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })", arr); r = await m
      ck(f"fall{t}: about {'0.5' if kind == 'gloommoth' else '0.6'} seconds, no burst, no shake, no flash", k[0] == 1 and not k[1] and not k[4] and abs(g - (.52 if kind == 'gloommoth' else .62)) < .12 and QUIET(r, 1), [k, g, r]); await pg.wait_for_timeout(300)
      o = pg.get_by_role('button', name='OK', exact=True)
      if await o.count(): await o.first.click(); await pg.wait_for_timeout(300)
    else:
      # stopped at four moments of the fall, so each picture is exact
      await pg.evaluate("() => { window.__eng.paused = true; }")
      for i, f in enumerate((.1, .35, .6, .85)): await pg.evaluate("([a, f]) => { const x = window.__eng[a][0]; if (x) x.age = x.life * f; }", [arr, f]); await pg.wait_for_timeout(80); await crop(pg, f"{tag}_fall{i}", k[2], k[3], 200, 160)
  ck(f"console clean{t}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
G = """([where, still, spec]) => { const e = window.__eng, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  e.creatures = []; e.particles = []; e.floatingTexts = []; e.ambientMotes = []; e.projectiles = []; e.rings = []; const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }, L = d => .2126 * lin(d[0]) + .7152 * lin(d[1]) + .0722 * lin(d[2]);
  // a strip two pixels wide down through the ring's lower edge, long enough to hold it wherever it is; the ring without and with, pixel by pixel
  const q = e.paths[0].pointAt(.5), r1 = spec === 'b' ? 91 : spec === 'a' ? 156 : 130, a = where === 'road' ? { x: q.x, y: q.y - r1 * .9 } : where === 'floor' ? { x: 1120, y: 240 } : { x: 480, y: 60 }, s = e.worldToScreen(a.x, a.y), H = Math.round(r1 * 1.1 * k * (e.worldToScreen(0, 100).y - e.worldToScreen(0, 0).y) / 100);
  const grab = () => { e.render(); c.canvas.width = 2; c.canvas.height = H; c.drawImage(cv, s.x * k, s.y * k, 2, H, 0, 0, 2, H); const d = c.getImageData(0, 0, 2, H).data, o = []; for (let i = 0; i < d.length; i += 4) o.push(L([d[i], d[i + 1], d[i + 2]])); return o; };
  const off = grab(), lw = still ? (spec === 'b' ? (window.__calmLw || [1.8, 2.1])[0] : (window.__calmLw || [1.8, 2.1])[1]) : spec === 'b' ? 2.6 : spec === 'a' ? 4.6 : 3.8;
  e.rings = [{ x: a.x, y: a.y, r0: still ? r1 : 18, r1, color: '#cfe8ff', lineWidth: lw, age: .3, life: .7, fillAlpha: still ? 0 : .11, still, photonStyle: true, novaStyle: true, novaTight: spec === 'b' }];
  const on = grab(); e.rings = []; let m = 1; for (let i = 0; i < on.length; i++) m = Math.max(m, (Math.max(on[i], off[i]) + .05) / (Math.min(on[i], off[i]) + .05)); return +m.toFixed(2); }"""
async def contrast(b):
  pg = await level(b); await pg.evaluate("(w) => { window.__calmLw = w; }", [3, 3.4] if os.environ.get('S518') else None); r = {f"{w} {n}{' calm' if st else ''}": await pg.evaluate(G, [w, st, n]) for w in ('road', 'floor', 'rim') for st in (False, True) for n in ('plain', 'a', 'b')}
  ck("the ring stands out by 2.4 or more on the road", min(v for k, v in r.items() if k.startswith('road')) >= 2.4, r); print('   contrast', r); await pg.context.close()
async def cost(b):
  pg = await level(b); sp = await pg.evaluate(SPOTS, 3); out = {}
  M = "() => new Promise(r => { const e = window.__eng, o = []; const f = () => { const t = performance.now(); e.render(); o.push(performance.now() - t); if (o.length < 150) requestAnimationFrame(f); else { o.sort((a, b) => a - b); r([+o[75].toFixed(2), +o[142].toFixed(2)]); } }; f(); })"
  for name, kinds, tw in (('older', ['tombswarm', 'vaultdrake'], 'photon'), ('new', ['gloommoth', 'prismdrake'], 'nova')):
    await pg.evaluate(CLEAR)
    for i in range(16): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .013, 0, 0, 1e6])
    for q in sp: await pg.evaluate(AT, [tw, *q[:2], None])
    await pg.wait_for_timeout(1500); out[name] = await pg.evaluate(M)
  ck("drawing 16 new beasts and three Nova Bombs costs about what 16 older ones do (middle, slow; ms)", out['new'][0] < out['older'][0] * 1.6 + .3, out)
  await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); out['wave 7'] = await pg.evaluate(M); ck("a full Wave 7 draws in under 8 ms a frame here", out['wave 7'][1] < 8, out); print('   cost', out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); J = []
    for c in (False, True):
      if 'n' in PARTS: J.append(nova(b, c))
      if 'j' in PARTS: J.append(jam(b, c))
      if 'm' in PARTS: J.append(beast(b, 'gloommoth', 'mothBreakups', c))
      if 'd' in PARTS: J.append(beast(b, 'prismdrake', 'drakeBreakups', c))
    if 'g' in PARTS: J.append(contrast(b))
    if 'c' in PARTS: J.append(cost(b))
    for j in J: await j
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})")
asyncio.run(main())
