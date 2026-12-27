"""S-472 looks in headless Chrome (Null Field): flashing, calm motion, drawing time. Usage: python3 s472_looks.py WIDTH HEIGHT PORT PARTS
p = the Photon Spire's chain, plain, Web and Arc; w = the Null Swarm; k = the Mirror Knight (each walk and fall, normal and calm); x and y = the same measures beside an older creature, with and without the old white hit blink; c = drawing cost (run it alone).
Uses s440_looks.py's tools (w7l5). PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'w7l5'); sys.path.insert(0, os.path.dirname(HERE))
s = open(os.path.join(D, 's440_looks.py')).read(); __file__ = os.path.join(D, 's440_looks.py')
exec(s[s.index('import asyncio'):s.index('async def sniper')].replace('world=7, level=5', 'world=8, level=2').replace('s440_', 's472_'))
KINDS = ['nullswarm', 'mirrorknight', 'nullswarm', 'nullswarm', 'mirrorknight', 'nullswarm', 'nullswarm']
ARC = "(ms) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let n = 0, w = 0, life = 0, shake = 0; const f = () => { const a = e.lightningArcs.filter(x => x.style === 'photonspire'); if (a.length > n) { n = a.length; w = Math.max(...a.map(x => x.width)); life = a[0].life; } shake = Math.max(shake, e.shakeTimer || 0); performance.now() - t0 < ms ? requestAnimationFrame(f) : r({ n, w: +w.toFixed(2), life, shake }); }; f(); })"
WAITARC = "() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.lightningArcs.some(x => x.style === 'photonspire' && x.age < .06) || performance.now() - t0 > 4000) ? r() : requestAnimationFrame(f); f(); })"
async def chain(b, calm):
  pg = await level(b, calm); t = ' (calm)' if calm else ''; sp = (await pg.evaluate(SPOTS, 1))[0]
  for spec, n, hits in ((None, 'plain', 4), ('a', 'Web', 6), ('b', 'Arc', 2)):
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.lightningArcs = []; }"); await pg.evaluate(AT, ['photonspire', *sp[:2], spec])
    for i, k in enumerate(KINDS): await pg.evaluate(SPAWN, ['gabcdef'[i], k, .5 + .012 * i, 0, 0, 1e6])
    a = await pg.evaluate(ARC, 1500); ck(f"{n}{t}: {hits} thin lines, a quarter second, no shake", a['n'] >= hits and a['w'] <= 3.6 and a['life'] == .25 and not a['shake'], a)
    r = await pg.evaluate(MEAS, [4000, 'g']); ck(f"{n}{t}: at most three flashes a second on a creature; the screen does not light up", r['boxFlashesASecond'] <= 3 and r['biggestChangePct'] < 5, r)
    c = await pg.evaluate("() => [window.__c.b.x, window.__c.b.y]"); await pg.evaluate(WAITARC); await crop(pg, f"chain_{n}{'_calm' if calm else ''}", c[0], c[1] + 40, 520, 400)
  ck(f"chain{t}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def beast(b, kind, arr, calm):
  pg = await level(b, calm); t = f" {kind}{' (calm)' if calm else ''}"; tag = kind + ('_calm' if calm else '')
  await pg.evaluate(SPAWN, ['g', kind, .3, 1, 0, 1e5]); await pg.wait_for_timeout(700); r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"walk{t}: no flash", r['boxFlashesASecond'] == 0 and r['biggestChangePct'] < 5, r)
  if kind == 'nullswarm':
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kind, .3 + .01 * i, 1, 0, 1e5])
    await pg.wait_for_timeout(400); c = await pg.evaluate("() => [window.__c.j7.x, window.__c.j7.y]"); await crop(pg, tag + '_pack', c[0], c[1] + 60, 560, 420)
  else:
    if True: c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, tag + '_walk', c[0], c[1], 260, 210)
    m = asyncio.create_task(pg.evaluate(MEAS, [2500, 'g']))
    for _ in range(8): await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; e.damageCreature(c, 100, { damageType: 'physical', source: 'archer' }); }"); await pg.wait_for_timeout(260)
    r = await m; ck(f"shield hit about four times a second{t}: at most three flashes a second", r['boxFlashesASecond'] <= 3 and r['biggestChangePct'] < 5, r)
  for rnd in (0, 1):
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', kind, .5]); await pg.wait_for_timeout(500)
    if rnd == 0: m = asyncio.create_task(pg.evaluate(MEAS, [1800, 'g'])); await pg.wait_for_timeout(250)
    k = await pg.evaluate("(a) => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; e.damageCreature(c, 1e6, { damageType: 'true', source: 'photonspire' }); window.__t = e.clock; return [e[a].length, e.shakeTimer || 0, c.x, c.y]; }", arr)
    if rnd == 0:
      g = await pg.evaluate("(a) => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e[a].length && performance.now() - h < 3000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })", arr); r = await m
      ck(f"fall{t}: about 0.6 seconds, no shake, no flash", k[0] == 1 and not k[1] and .45 <= g <= .8 and r['boxFlashesASecond'] <= 1 and r['biggestChangePct'] < 5, [k, g, r]); await pg.wait_for_timeout(500)
      o = pg.get_by_role('button', name='OK', exact=True)
      if await o.count(): await o.first.click(); await pg.wait_for_timeout(300)
    else:
      for i in range(4): await crop(pg, f"{tag}_fall{i}", k[2], k[3], 260, 210); await pg.wait_for_timeout(60)
  ck(f"console clean{t}", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
NOBLINK = "() => { Object.defineProperty(window.__c.g, 'hitFlash', { get: () => 0, set: () => {} }); }"
async def control(b, kinds):
  # what is old and what is new: the same walk, the same spot standing still, and the same shield hits, for older creatures too, with and without the old white hit blink
  pg = await level(b)
  for k in kinds:
    out = {}
    for name, sp in (('walk', 1), ('still', 0)):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', k, .3, sp, 0, 1e5]); await pg.wait_for_timeout(700); r = await pg.evaluate(MEAS, [3500, 'g']); out[name] = [r['boxFlashesASecond'], r['box']]
    for name in ('hit', 'hit, no blink'):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', k, .5, 0, 0, 1e6]); await pg.wait_for_timeout(300)
      if 'no' in name: await pg.evaluate(NOBLINK)
      m = asyncio.create_task(pg.evaluate(MEAS, [2500, 'g']))
      for _ in range(8): await pg.evaluate("() => { window.__eng.damageCreature(window.__c.g, 100, { damageType: 'physical', source: 'archer' }); }"); await pg.wait_for_timeout(260)
      r = await m; out[name] = [r['boxFlashesASecond'], r['box']]
    print('CONTROL', k, out)
  await pg.context.close()
async def cost(b):
  pg = await level(b); sp = await pg.evaluate(SPOTS, 3); out = {}
  for name, kinds, tw in (('older', ['glyphwisp', 'obsidianknight'], 'tesla'), ('new', ['nullswarm', 'mirrorknight'], 'photonspire'), ('swarm', ['nullswarm', 'nullswarm'], 'photonspire')):
    await pg.evaluate(CLEAR)
    for i in range(16): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .013, 0, 0, 1e6])
    for q in sp: await pg.evaluate(AT, [tw, *q[:2], None])
    await pg.wait_for_timeout(1500)
    out[name] = await pg.evaluate("() => new Promise(r => { const e = window.__eng, o = []; const f = () => { const t = performance.now(); e.render(); o.push(performance.now() - t); if (o.length < 150) requestAnimationFrame(f); else { o.sort((a, b) => a - b); r([+o[75].toFixed(2), +o[142].toFixed(2)]); } }; f(); })")
  ck("drawing 16 new beasts, or 16 swarms, and three spires costs about what 16 older ones do (middle, slow; ms)", max(out['new'][0], out['swarm'][0]) < out['older'][0] * 1.6 + .3, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); jobs = []
    if 'p' in PARTS: jobs += [chain(b, False), chain(b, True)]
    if 'w' in PARTS: jobs += [beast(b, 'nullswarm', 'nullSwarmBreakups', c) for c in (False, True)]
    if 'k' in PARTS: jobs += [beast(b, 'mirrorknight', 'mirrorKnightBreakups', c) for c in (False, True)]
    if 'x' in PARTS: jobs += [control(b, ['nullswarm', 'tombswarm'])]
    if 'y' in PARTS: jobs += [control(b, ['mirrorknight', 'obsidianknight'])]
    if 'c' in PARTS: jobs += [cost(b)]
    for j in jobs: await j
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})")
asyncio.run(main())
