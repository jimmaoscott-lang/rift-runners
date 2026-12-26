"""S-455 looks in headless Chrome (Rift Edge): flashing, calm motion, ring size, drawing time. Usage: python3 s455_looks.py WIDTH HEIGHT PORT PARTS
p = the light and its blast, plain, Burst and Lance; w = the wraith; h = the hulk (each walk and fall, normal and calm); c = drawing cost (run it alone).
Uses s440_looks.py's tools (w7l5). PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'w7l5'); sys.path.insert(0, os.path.dirname(HERE))
s = open(os.path.join(D, 's440_looks.py')).read(); __file__ = os.path.join(D, 's440_looks.py')
exec(s[s.index('import asyncio'):s.index('async def sniper')].replace('world=7, level=5', 'world=8, level=1').replace('s440_', 's455_'))
RING = "(calm) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let g = null, rs = []; const f = () => { const z = e.rings.find(q => q.photonStyle); if (z && !g) g = z; if (g && !e.rings.includes(g)) return r({ r0: g.r0, r1: g.r1, still: g.still, life: g.life, fill: g.fillAlpha, shake: e.shakeTimer || 0 }); if (performance.now() - t0 > 9000) r(null); else requestAnimationFrame(f); }; f(); })"
async def photon(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; sp = (await pg.evaluate(SPOTS, 1))[0]
  for spec, n in ((None, 'plain'), ('a', 'Burst'), ('b', 'Lance')):
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photon', *sp[:2], spec]); await pg.evaluate(SPAWN, ['g', 'voidhulk', .5, 0, 0, 1e6])
    want = await pg.evaluate("() => { const e = window.__eng, d = e.defenders[0]; return e.RANGE_UNIT_PX ?? null; }")
    first = await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => { const p = e.projectiles.find(q => q.kind === 'photon'); if (p) { const d = e.defenders[0]; r({ splash: p.splashRadius, tail: (p.trailPts || []).length, dx: Math.round(p.x - d.pad.x), dy: Math.round(p.y - d.pad.y), left: d.facingLeft }); } else if (performance.now() - t0 > 6000) r(null); else requestAnimationFrame(f); }; f(); })")
    q = await pg.evaluate(RING, calm); ck(f"{n}{t}: the ring ends at the blast's edge, half a second, no shake" + (', one still ring' if calm else ''), q and first and abs(q['r1'] - first['splash']) < .01 and q['life'] == .5 and not q['shake'] and (q['still'] and q['r0'] == q['r1'] and not q['fill'] if calm else q['r0'] < q['r1']), [first, q])
    r = await pg.evaluate(MEAS, [5000, 'g']); ck(f"{n}{t}: at most three flashes a second on the beast; the screen does not light up", r['boxFlashesASecond'] <= 3 and r['biggestChangePct'] < 5, r)
    await pg.evaluate("() => { const c = window.__c.g; Object.defineProperty(c, 'hitFlash', { get: () => 0, set: () => {} }); }"); r = await pg.evaluate(MEAS, [5000, 'g']); print('   without the old white hit blink:', r)
    c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]")
    await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.projectiles.some(p => p.kind === 'photon') || performance.now() - t0 > 4000) ? r() : requestAnimationFrame(f); f(); })"); await crop(pg, f"{n}_shot{'_calm' if calm else ''}", c[0], c[1], 420, 330)
    await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.rings.some(p => p.photonStyle && p.age > .12) || performance.now() - t0 > 4000) ? r() : requestAnimationFrame(f); f(); })"); await crop(pg, f"{n}_ring{'_calm' if calm else ''}", c[0], c[1] + 40, 420, 330)
  ck(f"light{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def beast(b, kind, arr, life, calm):
  pg = await level(b, calm); t = f" {kind}{' (calm)' if calm else ''}"; tag = kind + ('_calm' if calm else '')
  await pg.evaluate(SPAWN, ['g', kind, .3, 1, 0, 1e5]); await pg.wait_for_timeout(700); m = asyncio.create_task(pg.evaluate(MEAS, [4000, 'g']))
  n = await pg.evaluate("() => new Promise(r => { const e = window.__eng, c = window.__c.g; let w = 0, d = 0; const t0 = performance.now(), f = () => { w = Math.max(w, (c.sandGrains || []).length); d = Math.max(d, (e.particles || []).filter(p => p.kind === 'smoke').length); if (performance.now() - t0 < 3800) requestAnimationFrame(f); else r([w, d, e.shakeTimer || 0]); }; f(); })"); r = await m
  ok = n[:2] == [0, 0] if calm else (1 <= n[0] <= 4 if kind == 'riftwraith' else n[1] > 0); ck(f"walk{t}: {'no wisps, no dust' if calm else 'wisps or dust as asked'}, no shake, no flash", ok and not n[2] and r['boxFlashesASecond'] == 0, [n, r])
  c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, tag + '_walk', c[0], c[1], 260, 210)
  if kind == 'riftwraith':
    await pg.evaluate("() => { window.__c.g.solidT = 1e6; }"); await pg.wait_for_timeout(800); r = await pg.evaluate(MEAS, [2000, 'g']); c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, tag + '_solid', c[0], c[1], 260, 210); ck(f"solid{t}: the edge is steady", r['boxFlashesASecond'] == 0, r)
  for rnd in (0, 1):
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.wait_for_timeout(500)
    if rnd == 0: m = asyncio.create_task(pg.evaluate(MEAS, [1800, 'g'])); await pg.wait_for_timeout(250)
    k = await pg.evaluate("(a) => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; e.damageCreature(c, 1e6, { damageType: 'true', source: 'photon' }); window.__t = e.clock; return [e[a].length, e.shakeTimer || 0, c.x, c.y]; }", arr)
    if rnd == 0:
      g = await pg.evaluate("(a) => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e[a].length && performance.now() - h < 3000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })", arr); r = await m
      ck(f"fall{t}: about 0.6 seconds, no shake, no flash", k[0] == 1 and not k[1] and .5 <= g <= .8 and r['boxFlashesASecond'] <= 1 and r['biggestChangePct'] < 5, [k, g, r]); await pg.wait_for_timeout(500)
      o = pg.get_by_role('button', name='OK', exact=True)
      if await o.count(): await o.first.click(); await pg.wait_for_timeout(300)
    else:
      for i in range(4): await crop(pg, f"{tag}_fall{i}", k[2], k[3], 260, 210); await pg.wait_for_timeout(60)
  ck(f"console clean{t}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def cost(b):
  pg = await level(b); sp = await pg.evaluate(SPOTS, 3); out = {}
  for name, kinds, tw in (('older', ['vaultguardian', 'sandwraith'], 'plasma'), ('new', ['voidhulk', 'riftwraith'], 'photon')):
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .015, 0, 0, 1e6])
    for q in sp: await pg.evaluate(AT, [tw, *q[:2], None])
    await pg.wait_for_timeout(1500)
    out[name] = await pg.evaluate("() => new Promise(r => { const e = window.__eng, o = []; const f = () => { const t = performance.now(); e.render(); o.push(performance.now() - t); if (o.length < 150) requestAnimationFrame(f); else { o.sort((a, b) => a - b); r([o[75], o[142]].map(x => +x.toFixed(2))); } }; f(); })")
  ck("drawing 14 new beasts and three cannons costs about what 14 older ones do (middle, slow; ms)", out['new'][0] < out['older'][0] * 1.6 + .3, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); jobs = []
    if 'p' in PARTS: jobs += [photon(b, False), photon(b, True)]
    if 'w' in PARTS: jobs += [beast(b, 'riftwraith', 'wraithBreakups', .62, c) for c in (False, True)]
    if 'h' in PARTS: jobs += [beast(b, 'voidhulk', 'hulkBreakups', .62, c) for c in (False, True)]
    if 'c' in PARTS: jobs += [cost(b)]
    for j in jobs: await j
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})")
asyncio.run(main())
