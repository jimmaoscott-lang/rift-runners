"""S-529 looks in headless Chrome (Heart of the Rift): flashing, calm motion, falls, contrast, drawing time. Usage: python3 s529_looks.py WIDTH HEIGHT PORT PARTS [calm]
n = the Photon Fortress loading, its ball and ring (plain, Dawn Fortress, Final Light); h = the Heart: climb, walk, crack, call; f = the Heart's fall and the pit; w = a win with the Heart last;
m = Rift Champion walk, shield and fall; r = the two rifts before and in a wave; g = how well the ring stands out; c = drawing cost (run it alone).
One part a process, side by side (looks_all.sh). 'calm' as the last word turns Reduced Motion on. Uses s440_looks.py's tools (w7l5).
PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS. Flash = the box round a thing brightens and darkens by 0.1."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'w7l5'); sys.path.insert(0, os.path.dirname(HERE))
s = open(os.path.join(D, 's440_looks.py')).read(); __file__ = os.path.join(D, 's440_looks.py')
exec(s[s.index('import asyncio'):s.index('async def sniper')].replace('world=7, level=5', 'world=8, level=5').replace('s440_', 's529_').replace("reduced=calm", "reduced=calm, init_script=TIP"))
src = open(os.path.join(D, 'w7l5_play.py')).read(); exec(src[src.index('LIVE = """'):src.index('HITS = ')].split('\ndef ')[0].split('\nasync def ')[0])
# the one-time crystal tip would cover the Heart's fall
TIP = f"(() => {{ const k = '{W.KEY}', p = JSON.parse(localStorage.getItem(k)); p.seenKillCapTip = true; localStorage.setItem(k, JSON.stringify(p)); }})()"
CALM = 'calm' in sys.argv[5:]; T = ' (calm)' if CALM else ''; G_ = '_calm' if CALM else ''
QUIET = lambda r, n=0: r['boxFlashesASecond'] <= n and r['biggestChangePct'] < 5
WAIT = "() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => ((COND) || performance.now() - t0 > 9500) ? r() : requestAnimationFrame(f); f(); })"
async def until(pg, cond): await pg.evaluate(WAIT.replace('COND', cond))
async def pause(pg, on): await pg.evaluate("(p) => { window.__eng.paused = p; }", on)
SP = (.38, .41)
CORE = """(ms) => new Promise(r => { const e = window.__eng, d = e.defenders[0], cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }), o = [], t0 = performance.now(); c.canvas.width = 9; c.canvas.height = 9;
  const f = () => { const p = e.worldToScreen(window.__ball[0], window.__ball[1]); c.drawImage(cv, p.x * k - 4, p.y * k - 4, 9, 9, 0, 0, 9, 9); const q = c.getImageData(0, 0, 9, 9).data; let s = 0; for (let i = 0; i < q.length; i += 4) s += .2126 * q[i] + .7152 * q[i + 1] + .0722 * q[i + 2]; o.push([+e.clock.toFixed(2), +Math.max(0, d.cd).toFixed(2), Math.round(s / 81)]); performance.now() - t0 < ms ? requestAnimationFrame(f) : r(o); }; f(); })"""
RINGS = """(ms) => new Promise(res => { const e = window.__eng, t0 = performance.now(); let shake = 0; const seen = new Set(), rings = []; const f = () => { shake = Math.max(shake, e.shakeTimer || 0); for (const g of e.rings) if (g.fortressStyle && !seen.has(g)) { seen.add(g); rings.push([Math.round(g.r1), g.life, !!g.still, Math.round(g.r0)]); } performance.now() - t0 < ms ? requestAnimationFrame(f) : res({ rings, shake }); }; f(); })"""
async def fort(b):
  pg = await level(b, CALM)
  for spec, n, r1 in ((None, 'plain', 156), ('a', 'Dawn Fortress', 208), ('b', 'Final Light', 130)):
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.rings = []; }"); await pg.evaluate(AT, ['fortress', *SP, spec]); await pg.evaluate(SPAWN, ['g', 'voidhulk', .47, 0, 0, 1e6])
    await pg.evaluate("() => { const e = window.__eng, d = e.defenders[0]; window.__c.t = { x: d.pad.x, y: d.pad.y }; }")
    h = await pg.evaluate("() => { const e = window.__eng, d = e.defenders[0], o = CanvasRenderingContext2D.prototype.drawImage, im = e.sprites.sprites.fortress.canvas; let r = 0; CanvasRenderingContext2D.prototype.drawImage = function (...a) { if (a[0] === im && a.length === 5 && !r) { const m = this.getTransform(); r = [m.f + (a[2] + a[4] * .9 - a[4] * .705) * m.d, m.e]; } return o.apply(this, a); }; e.render(); CanvasRenderingContext2D.prototype.drawImage = o; return r; }")
    # the middle of the lamp, in world points: found from the sprite as it was drawn
    if not h: await pg.evaluate("() => { const d = window.__eng.defenders[0]; window.__ball = [d.pad.x, d.pad.y - 78]; }")
    else: await pg.evaluate("(h) => { const e = window.__eng, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, a = e.worldToScreen(0, 0), z = (e.worldToScreen(0, 100).y - a.y) / 100; window.__ball = [(h[1] / k - a.x) / z, (h[0] / k - a.y) / z]; }", h)
    m, core, r = await asyncio.gather(pg.evaluate(MEAS, [10500, 't']), pg.evaluate(CORE, 10500), pg.evaluate(RINGS, 10300))
    ck(f"{n}{T}: one ring a shot to the edge of the blast ({r1}), 0.8 seconds, no shake", r['rings'] and all(x[0] == r1 and x[1] == .8 and x[2] == CALM and (not CALM or x[3] == r1) for x in r['rings']) and len(r['rings']) <= 2 and not r['shake'], r)
    ck(f"{n}{T}: the tower does not flash and the screen does not light up", QUIET(m, 1), m)
    cut = [i for i in range(1, len(core)) if core[i][1] > core[i - 1][1] + 2]; a = cut[0] + 3 if cut else 0; e = cut[1] if len(cut) > 1 else len(core); seg = [x[2] for x in core[a:e]]; third = max(1, len(seg) // 3)
    mid = lambda v: sorted(v)[len(v) // 2]; q = [mid(seg[i * third:(i + 1) * third]) for i in range(3)] if len(seg) > 9 else []
    ck(f"{n}{T}: the lamp {'stays still' if CALM else 'grows brighter as it loads'}", q and (abs(q[2] - q[0]) <= 6 if CALM else q[0] <= q[1] <= q[2] and q[2] - q[0] >= 25), [q, core[a][:3] if core else 0, core[e - 1][:3]])
    if spec is None:
      for nm, cond in (('dim', 'd.cd > 6.4'), ('mid', 'd.cd < 4 && d.cd > 3'), ('full', 'd.cd < .5 && d.cd > .05')): await until(pg, "(d => " + cond + ")(e.defenders[0])"); await crop(pg, f"fort_{nm}{G_}", SP[0] * 1600, SP[1] * 900, 190, 210)
    g = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]")
    await until(pg, "e.projectiles.some(p => p.kind === 'nova' && p.progress > .5)"); await crop(pg, f"fort_{n[:5].strip()}_fly{G_}", g[0], g[1] + 40, 520, 420)
    await until(pg, "e.rings.some(p => p.fortressStyle && p.age > .3)"); await crop(pg, f"fort_{n[:5].strip()}_ring{G_}", g[0], g[1] + 80, 520, 420)
  ck(f"fortress{T}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
SEE = "() => { const h = window.__c.h; window.__c.g = h; window.__c.top = { get x() { return h.x; }, get y() { return h.y - 85; } }; }"
async def heart(b):
  pg = await level(b, CALM); await pg.evaluate("() => { window.__eng.spawnFloatingText = () => {}; }")
  m = asyncio.create_task(pg.evaluate(MEAS, [2600, 'h'])); await pg.wait_for_timeout(200); at = await pg.evaluate(SPAWN, ['h', 'heartrift', 0, 1, 2, 6000]); r = await m; ck(f"the Heart climbs out of the pit{T}: no flash", QUIET(r, 1), r)
  # the climb stopped at five moments
  await pg.evaluate(CLEAR); at = await pg.evaluate(SPAWN, ['h', 'heartrift', 0, 0, 2, 6000]); ck(f"the climb is about one second{T}", .9 <= (await pg.evaluate("() => window.__c.h.heartClimbT")) <= 1.06); await pause(pg, True)
  for i, t in enumerate((1.0, .8, .55, .3, .1)): await pg.evaluate("(t) => { window.__c.h.heartClimbT = t; }", t); await pg.wait_for_timeout(90); await crop(pg, f"heart_climb{G_}_{i}", at['x'], at['y'] + 40, 420, 330)
  await pause(pg, False); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'heartrift', .16, 1, 2, 6000]); await pg.wait_for_timeout(500); await pg.evaluate(SEE)
  r, q = await asyncio.gather(pg.evaluate(MEAS, [4500, 'g']), pg.evaluate("() => new Promise(r => { const h = window.__c.h, o = [], t0 = performance.now(); const f = () => { o.push([h.x, h.y, h.animPhase]); performance.now() - t0 < 4400 ? requestAnimationFrame(f) : r([o[0], o[o.length - 1]]); }; f(); })")); ck(f"the Heart walks{T}: no flash", QUIET(r, 1), r); print('   walk', q)
  for i in range(4): c = await pg.evaluate("() => [window.__c.h.x, window.__c.h.y]"); await crop(pg, f"heart_walk{G_}_{i}", *c, 330, 270); await pg.wait_for_timeout(330)
  # both facings, three crack widths, stopped
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 2, 1e6]); await pg.wait_for_timeout(300)
  for i, f in enumerate((1, .6, .3)):
    v0 = await pg.evaluate("(f) => { const h = window.__c.h; h.hp = h.maxHp * f; return h.heartCrackVis; }", f)
    if i: m = asyncio.create_task(pg.evaluate(MEAS, [1900, 'h'])); o = await pg.evaluate("() => new Promise(r => { const e = window.__eng, h = window.__c.h, o = [], n = new Set(), t0 = e.clock; let lines = 0; const f = () => { lines = Math.max(lines, e.heartCallLines.length); for (const l of e.heartCallLines) n.add(l); o.push([e.clock - t0, h.heartCrackVis, e.heartCallLines.length]); e.clock - t0 < 1.7 ? requestAnimationFrame(f) : r({ v: o.map(x => x[1]), end: o.filter(x => x[2]).map(x => x[0]).pop(), n: n.size, to: [...n].map(l => [Math.round(l.tx), Math.round(l.ty), l.life]), shake: e.shakeTimer }); }; f(); })"); r = await m; rp = await pg.evaluate("() => window.__eng.riftsPos.slice(0, 2).map(p => [Math.round(p.x), Math.round(p.y)])")
    if i: ck(f"call {i}{T}: two lines, one to each side rift, gone in 0.5 seconds, no flash, no shake", o['n'] == 2 and [x[:2] for x in o['to']] == rp and all(x[2] == .5 for x in o['to']) and .3 < o['end'] < .75 and not o['shake'] and QUIET(r, 1), [o['n'], o['to'], rp, o['end'], r]); ck(f"crack {i}{T}: it widens slowly, once", STEADY(o['v']) and abs(o['v'][-1] - i) < .01, [o['v'][0], o['v'][-1]])
    c = await pg.evaluate("() => [window.__c.h.x, window.__c.h.y]"); await crop(pg, f"heart_crack{G_}_{i}", *c, 330, 270)
  await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.heartCallLines = []; }"); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 2, 1e6]); await pg.wait_for_timeout(200); await pg.evaluate("() => { const h = window.__c.h; h.hp = h.maxHp * .6; }"); await until(pg, "e.heartCallLines.length && e.heartCallLines[0].age > .2"); await pause(pg, True); await pg.wait_for_timeout(80); await pg.screenshot(path=f"{OUT}/s529_heart_call{G_}_{Wd}.png")
  ck(f"heart{T}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
PIT = "() => { const e = window.__eng, p = e.level.pitLight, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, s = e.worldToScreen(p.at[0] * 1600, p.at[1] * 900), c = document.createElement('canvas').getContext('2d'); c.canvas.width = c.canvas.height = 21; c.drawImage(cv, s.x * k - 10, s.y * k - 10, 21, 21, 0, 0, 21, 21); const d = c.getImageData(0, 0, 21, 21).data; let t = 0; for (let i = 0; i < d.length; i += 4) t += .2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2]; return Math.round(t / 441); }"
async def fall(b):
  pg = await level(b, CALM); await pg.evaluate("() => { window.__eng.spawnFloatingText = () => {}; }"); KILL = "() => { const e = window.__eng, c = window.__c.h; e.shakeTimer = 0; e.particles = []; e.sealDone = true; e.damageCreature(c, 1e9, { damageType: 'true', source: 'fortress' }); window.__t = e.clock; return [e.heartBreakups.length, e.shakeTimer || 0, c.x, c.y, e.particles.length, e.explosions.length, e.rings.length]; }"
  p0 = await pg.evaluate(PIT); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 2, 6000]); await pg.wait_for_timeout(600); await pg.evaluate(SEE); m = asyncio.create_task(pg.evaluate(MEAS, [3200, 'top'])); await pg.wait_for_timeout(200); k = await pg.evaluate(KILL)
  g = await pg.evaluate("() => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e.heartBreakups.length && performance.now() - h < 4000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })"); r = await m
  ck(f"the Heart falls{T}: about 1.8 seconds, no burst, no shake, no flash", k[0] == 1 and not any((k[1], k[4], k[5], k[6])) and 1.6 < g < 2.1 and QUIET(r, 1), [k, g, r]); await pg.wait_for_timeout(1500); p1 = await pg.evaluate(PIT); await pg.wait_for_timeout(1700); p2 = await pg.evaluate(PIT); ck(f"the light in the pit goes out and stays out{T}", await pg.evaluate("() => window.__eng.heartPitDim") == 1 and abs(p1 - p2) <= 2 and p1 < p0 - 5, [p0, p1, p2]); await pg.wait_for_timeout(200); await pg.screenshot(path=f"{OUT}/s529_pit_out{G_}_{Wd}.png")
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 2, 6000]); await pg.wait_for_timeout(300); k = await pg.evaluate(KILL); await pause(pg, True)
  for i, f in enumerate((.05, .22, .38, .5, .62, .74, .88)): await pg.evaluate("(f) => { const x = window.__eng.heartBreakups[0]; x.age = x.life * f; }", f); await pg.wait_for_timeout(90); await crop(pg, f"heart_fall{G_}_{i}", k[2], k[3], 330, 270)
  o = await pg.evaluate(HOLES, [.02, .12, .24, .34]); ck(f"the falling beast has no hole through it before it breaks{T}", o[0] > 5000 and max(o[1:]) <= 40, o)
  ck(f"fall{T}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
# Holes: the fall drawn on an empty sheet; see-through pixels deep inside the beast (8 or more from its edge in the whole picture). Dec 29: a square hole beside the head and one in the chest
HOLES = """(ages) => { const e = window.__eng, sp = e.sprites.sprites.heartrift, N = 460, R = 16, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }); c.canvas.width = c.canvas.height = N; const H = 184, W = H * sp.width / sp.height;
  const clear = () => { c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, N, N); c.setTransform(2, 0, 0, 2, 0, 0); }, open = () => { const d = c.getImageData(0, 0, N, N).data, o = new Uint8Array(N * N); for (let i = 0; i < N * N; i++) o[i] = d[i * 4 + 3] < 160 ? 1 : 0; return o; };
  clear(); c.drawImage(sp.canvas, 115 - W / 2, 195 - H * .9, W, H); const w = open(), M = N + 1, a = new Int32Array(M * M); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) a[(y + 1) * M + x + 1] = w[y * N + x] + a[y * M + x + 1] + a[(y + 1) * M + x] - a[y * M + x];
  const deep = []; for (let y = R; y < N - R; y++) for (let x = R; x < N - R; x++) if (a[(y + R + 1 - 1) * M + x + R] - a[(y - R) * M + x + R] - a[(y + R) * M + x - R] + a[(y - R) * M + x - R] === 0) deep.push(y * N + x);
  return [deep.length, ...ages.map(t => { clear(); e.drawHeartBreakup(c, { x: 115, y: 195, facingLeft: false, age: t * 1.85, life: 1.85 }); const o = open(); return deep.reduce((n, i) => n + o[i], 0); })]; }"""
async def win(b):
  # the Heart is the last to fall in the Final Wave: what is on the screen when the end card comes up?
  pg = await level(b, CALM); await pg.evaluate(LIVE, [6, True]); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 2, 6000]); await pg.wait_for_timeout(400); await pg.evaluate("() => { const e = window.__eng; e.finalWave = true; e.spawnQueue = []; e.damageCreature(window.__c.h, 1e9, { damageType: 'true', source: 'fortress' }); window.__t = e.clock; }")
  o = await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => { const x = e.heartBreakups[0]; if (e.phase === 'milestone' || performance.now() - t0 > 6000) r({ phase: e.phase, seconds: +((performance.now() - t0) / 1000).toFixed(2), fall: x ? +(x.age / x.life).toFixed(2) : 1, pit: +e.heartPitDim.toFixed(2) }); else requestAnimationFrame(f); }; f(); })")
  ck(f"a win with the Heart last{T}: its fall is over and the pit is dark before the end card", o['phase'] == 'milestone' and o['fall'] == 1 and o['pit'] == 1, o); await pg.wait_for_timeout(500); await pg.screenshot(path=f"{OUT}/s529_win{G_}_{Wd}.png"); await pg.context.close()
async def champ(b):
  pg = await level(b, CALM); await pg.evaluate("() => { window.__eng.spawnFloatingText = () => {}; }"); await pg.evaluate(SPAWN, ['g', 'riftchampion', .46, 1, 0, 1e6]); await pg.wait_for_timeout(700); r = await pg.evaluate(MEAS, [3500, 'g']); ck(f"the champion marches{T}: no flash", QUIET(r, 1), r)
  for i in range(4): c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, f"champ_walk{G_}_{i}", *c, 200, 170); await pg.wait_for_timeout(200)
  await pg.evaluate("() => { const c = window.__c.g; c.speed = 0; c.baseSpeed = 0; }"); m = asyncio.create_task(pg.evaluate(MEAS, [4000, 'g']))
  q = await pg.evaluate("() => new Promise(r => { const e = window.__eng, c = window.__c.g, t0 = e.clock; let n = 0, was = 0, i = 0; const f = () => { if (++i % 4 === 0) e.damageCreature(c, 40, { damageType: 'arrow', source: 'archer' }); const v = c.shieldShimmerTimer || 0; if (v > was + .05) n++; was = v; e.clock - t0 < 3.6 ? requestAnimationFrame(f) : r([n, e.clock - t0]); }; f(); })"); r = await m
  ck(f"its shield under steady shots{T}: {'no shine' if CALM else 'one soft shine at most every 0.75 seconds'}, at most three flashes a second", (q[0] == 0 if CALM else 3 <= q[0] <= 6) and r['boxFlashesASecond'] <= 3, [q, r]); 
  if not CALM: await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; c.shellRingAt = -9; e.damageCreature(c, 40, { damageType: 'arrow', source: 'archer' }); }"); await pg.wait_for_timeout(60); await pause(pg, True); c = await pg.evaluate("() => [window.__c.g.x, window.__c.g.y]"); await crop(pg, "champ_shield", *c, 200, 170); await pause(pg, False)
  for rnd in (0, 1):
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'riftchampion', .5]); await pg.wait_for_timeout(500)
    if rnd == 0: m = asyncio.create_task(pg.evaluate(MEAS, [1800, 'g'])); await pg.wait_for_timeout(250)
    k = await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; e.shakeTimer = 0; e.particles = []; e.damageCreature(c, 1e6, { damageType: 'true', source: 'starfall' }); window.__t = e.clock; return [e.mirrorKnightBreakups.length, e.shakeTimer || 0, c.x, c.y, e.particles.length]; }")
    if rnd == 0:
      g = await pg.evaluate("() => new Promise(r => { const e = window.__eng, h = performance.now(); const f = () => { if (e.mirrorKnightBreakups.length && performance.now() - h < 3000) requestAnimationFrame(f); else r(+(e.clock - window.__t).toFixed(2)); }; f(); })"); r = await m; ck(f"the champion falls{T}: about 0.7 seconds, no burst, no shake, no flash", k[0] == 1 and not k[1] and not k[4] and .55 < g < .85 and QUIET(r, 1), [k, g, r])
    else:
      await pause(pg, True)
      for i, f in enumerate((.1, .35, .55, .8)): await pg.evaluate("(f) => { const x = window.__eng.mirrorKnightBreakups[0]; if (x) x.age = x.life * f; }", f); await pg.wait_for_timeout(80); await crop(pg, f"champ_fall{G_}_{i}", k[2], k[3], 200, 170)
  ck(f"champion{T}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
# mean difference between the two rifts' own light: each rift drawn on a flat dark sheet, so the painting under it does not count
SAME = """() => { const e = window.__eng, g = (k) => { const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true }); c.canvas.width = c.canvas.height = 260; c.fillStyle = '#222'; c.fillRect(0, 0, 260, 260); const p = e.riftsPos[k]; c.translate(130 - p.x, 130 - p.y); const keep = [...e.riftsPos], gl = [...e.riftGlow], pit = e.level.pitLight; e.level.pitLight = undefined; e.riftGlowAt = e.clock; e.drawRiftTurns(c); e.riftGlow = gl; e.level.pitLight = pit; return c.getImageData(0, 0, 260, 260).data; };
  const L = d => { let t = 0; for (let i = 0; i < d.length; i += 4) t += .2126 * d[i] + .7152 * d[i + 1] + .0722 * d[i + 2]; return t / (d.length / 4); }; const a = g(0), b = g(1); let m = 0; for (let i = 0; i < a.length; i++) m = Math.max(m, Math.abs(a[i] - b[i])); return [m, +L(a).toFixed(1), +L(b).toFixed(1)]; }"""
async def rifts(b):
  pg = await level(b, CALM); await pg.evaluate("() => { const e = window.__eng; e.phase = 'between'; e.spawnQueue = []; }"); await pg.wait_for_timeout(900); a = await pg.evaluate(SAME); ck(f"before a wave the two rifts are the same{T}", a[0] <= 3, a); await pg.screenshot(path=f"{OUT}/s529_rifts_quiet{G_}_{Wd}.png")
  r = await pg.evaluate("""(ms) => new Promise(res => { const e = window.__eng, o = []; const t0 = performance.now(); const pit = PITF; const f = () => { o.push([e.clock, pit()]); performance.now() - t0 < ms ? requestAnimationFrame(f) : res(o); }; f(); })""".replace('PITF', PIT), 7000)
  v = [x[1] for x in r]; k = max(1, len(v) // 70); v = [sum(v[i:i + k]) / k for i in range(0, len(v) - k, k)]; mid = (max(v) + min(v)) / 2; ups = [i for i in range(1, len(v)) if v[i - 1] < mid <= v[i]]; gap = [(b_ - a_) * 7 / len(v) for a_, b_ in zip(ups, ups[1:])]
  ck(f"the pit {'light is steady' if CALM else 'light swells once in 2.6 seconds or slower'}", max(v) - min(v) < 3 if CALM else ups and all(g > 2.5 for g in gap), [round(min(v)), round(max(v)), gap])
  # opened with no creature: a crowd walking out past a fixed point reads as flicker on every level, also before S-529
  await pg.evaluate("() => { const e = window.__eng; e.phase = 'wave'; e.spawnQueue = [{ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }]; }"); q = await pg.evaluate(MEAS, [2500, 'x']); a = await pg.evaluate(SAME); ck(f"the open rift is clearly brighter, and it opens with no flash{T}", a[1] > a[2] * 1.3 and q['cellsOver3'] <= 3 and q['biggestChangePct'] < 5, [a, q]); await pg.screenshot(path=f"{OUT}/s529_rifts_west{G_}_{Wd}.png")
  ck(f"rifts{T}: console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
G = """([where, still, spec]) => { const e = window.__eng, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  e.creatures = []; e.particles = []; e.floatingTexts = []; e.ambientMotes = []; e.projectiles = []; e.rings = []; const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }, L = d => .2126 * lin(d[0]) + .7152 * lin(d[1]) + .0722 * lin(d[2]);
  const r1 = spec === 'b' ? 130 : spec === 'a' ? 208 : 156, q = where === 'road' ? e.paths[0].pointAt(.47) : where === 'road2' ? e.paths[0].pointAt(.8) : where === 'rock' ? { x: 160, y: 630 } : { x: 944, y: 639 }, a = { x: q.x, y: q.y - r1 }, y0 = q.y - 24, s = e.worldToScreen(a.x, y0), H = Math.round(48 * k * (e.worldToScreen(0, 100).y - e.worldToScreen(0, 0).y) / 100);
  const grab = () => { e.render(); c.canvas.width = 2; c.canvas.height = H; c.drawImage(cv, s.x * k, s.y * k, 2, H, 0, 0, 2, H); const d = c.getImageData(0, 0, 2, H).data, o = []; for (let i = 0; i < d.length; i += 4) o.push(L([d[i], d[i + 1], d[i + 2]])); return o; };
  const off = grab(), lw = still ? (spec === 'b' ? 2.8 : spec === 'a' ? 3.8 : 3.2) : spec === 'b' ? 3 : spec === 'a' ? 5 : 4;
  e.rings = [{ x: a.x, y: a.y, r0: still ? r1 : r1 - .01, r1, color: spec === 'b' ? '#fef08a' : '#fde68a', lineWidth: lw, age: .3, life: .8, fillAlpha: 0, still, photonStyle: true, fortressStyle: true, fortressSpec: spec === 'plain' ? 'base' : spec }];
  const on = grab(); e.rings = []; let m = 1; for (let i = 0; i < on.length; i++) m = Math.max(m, (Math.max(on[i], off[i]) + .05) / (Math.min(on[i], off[i]) + .05)); return +m.toFixed(2); }"""
async def contrast(b):
  pg = await level(b); await pause(pg, True); r = {f"{w} {n}{' calm' if st else ''}": await pg.evaluate(G, [w, st, n]) for w in ('road', 'road2', 'rock', 'rock2') for st in (False, True) for n in ('plain', 'a', 'b')}
  ck("the ring stands out by 2.4 or more on the road", min(v for k, v in r.items() if k.startswith('road')) >= 2.4, r); print('   contrast', r); await pg.context.close()
async def cost(b):
  pg = await level(b); sp = [(.38, .41), (.59, .71), (.1, .7)]; out = {}
  M = "() => new Promise(r => { const e = window.__eng, o = []; const f = () => { const t = performance.now(); e.render(); o.push(performance.now() - t); if (o.length < 150) requestAnimationFrame(f); else { o.sort((a, b) => a - b); r([+o[75].toFixed(2), +o[142].toFixed(2)]); } }; f(); })"
  for name, kinds, tw in (('older', ['mirrorknight', 'voidhulk'], 'nova'), ('new', ['riftchampion', 'heartrift'], 'fortress')):
    await pg.evaluate(CLEAR)
    for i in range(10): await pg.evaluate(SPAWN, [f'j{i}', kinds[0], .42 + i * .013, 0, 0, 1e6])
    await pg.evaluate(SPAWN, ['h', kinds[1], .3, 0, 2, 1e6])
    for q in sp: await pg.evaluate(AT, [tw, *q, None])
    await pg.wait_for_timeout(1500); out[name] = await pg.evaluate(M)
  ck("ten champions, the Heart and three Fortresses cost about what ten knights, a Hulk and three Nova Bombs do (middle, slow; ms)", out['new'][0] < out['older'][0] * 1.6 + .3, out)
  await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); out['wave 7'] = await pg.evaluate(M); ck("a full Wave 7 draws in under 8 ms a frame here", out['wave 7'][1] < 8, out); print('   cost', out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    if os.environ.get('DSF'):  # DSF=1.25: a Chromebook at 125% draws 1366 x 768 real pixels in a 1093 x 614 window
      nc = b.new_context; b.new_context = lambda **k: nc(**{**k, 'device_scale_factor': float(os.environ['DSF'])})
    for k, f in (('n', fort), ('h', heart), ('f', fall), ('w', win), ('m', champ), ('r', rifts), ('g', contrast), ('c', cost)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}{T}, {Wd}x{Ht})")
asyncio.run(main())
