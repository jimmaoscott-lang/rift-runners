"""S-376 looks in headless Chrome (Vault Gate). Usage: python3 -I s376_looks.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default shc): s = specks (how often each speck fades in and out a second: 1x, 2x, Decay Field, calm motion);
h = the clock hand (seconds per turn at 1x and 2x, rest during Time Lock, calm motion) and close-up pictures;
c = drawing cost of two rings and a swarm (ms per frame; run it with nothing else running). Pictures go to $SHOTS."""
import asyncio, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l1_play.py')).read()
exec(src[src.index('R = []'):src.index('def counts')]); exec(src[src.index('def errs_of'):src.index('async def shot')])
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'shc'
OUT = os.environ.get('SHOTS', '/tmp/s376'); os.makedirs(OUT, exist_ok=True)
async def level(b, calm=False):
  pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal', reduced=calm); await pg.wait_for_timeout(700); await pg.evaluate(CLEAR); return pg
# Records every speck drawn (its fill colour names it) and counts how often its height jumps back to the top.
REC = """(cols) => new Promise(res => { const P = CanvasRenderingContext2D.prototype, seen = [[], [], []], a0 = P.arc, f0 = P.fillRect;
  const note = (ctx, y) => { const i = cols.indexOf(ctx.fillStyle); if (i >= 0 && ctx.globalAlpha < .999) seen[i].push(y); };
  P.arc = function (x, y, r, ...z) { if (r < 3) note(this, y); return a0.call(this, x, y, r, ...z); };
  P.fillRect = function (x, y, w, h) { if (w < 6) note(this, this.getTransform().f); return f0.call(this, x, y, w, h); };
  const t0 = performance.now(); setTimeout(() => { P.arc = a0; P.fillRect = f0; const s = (performance.now() - t0) / 1000;
    res(seen.map(v => { let n = 0; const span = Math.max(...v) - Math.min(...v); for (let i = 1; i < v.length; i++) if (v[i] < v[i - 1] - span * .4) n++; return [v.length, +(n / s).toFixed(2)]; })); }, 5000); })"""
GOLD, RUST = ['#fef08a', '#fde68a', '#f5d06c'], ['#ea580c', '#c2410c', '#fb923c']
async def specks(b, name, spec, speed, calm):
  pg = await level(b, calm); await pg.evaluate(AT, ['chrono', .5, .62, spec]); await pg.evaluate(SPAWN, ['m', 'stormmech', .62])
  await pg.evaluate("s => { window.__eng.speed = s; window.__d.freezeCd = 1e9; }", speed); await pg.wait_for_timeout(500)
  slow = await pg.evaluate("() => window.__c.m.chronoTimer > 0"); r = await pg.evaluate(REC, RUST if spec == 'b' else GOLD)
  if calm: ck(f"specks, {name}: none", slow and all(x[0] == 0 for x in r), r)
  else: ck(f"specks, {name}: each falls at most once a second", slow and all(x[0] > 20 and x[1] <= 1 for x in r), f'[times drawn, falls a second] {r}')
  await pg.context.close()
async def hand(b, speed):
  pg = await level(b); await pg.evaluate(AT, ['chrono', .5, .62]); await pg.evaluate("s => { window.__eng.speed = s; }", speed); await pg.wait_for_timeout(300)
  v = await pg.evaluate("() => new Promise(r => { const e = window.__eng, d = window.__d, a = d.chronoHandAngle, t = e.clock; setTimeout(() => r((e.clock - t) * 2 * Math.PI / (d.chronoHandAngle - a)), 4000); })")
  ck(f"the hand takes 12 seconds a turn at {speed}x", abs(v - 12) < .7, round(v, 2)); await pg.context.close()
async def crops(b, calm):
  pg = await level(b, calm); t = 'calm_' if calm else ''
  for spec in ('', 'a', 'b'):
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', .4, .72, spec or None])
    for i, (c, s) in enumerate([('vaultguardian', .56), ('tombswarm', .6), ('tombswarm', .612), ('stormmech', .5)]): await pg.evaluate(SPAWN, [f'l{i}', c, s])
    if spec == 'a': await pg.evaluate("() => { window.__d.freezeCd = 0.05; }")
    await pg.wait_for_timeout(500)
    if spec == 'a' and not calm:
      h = await pg.evaluate("() => new Promise(r => { const d = window.__d, a = d.chronoHandAngle; setTimeout(() => r([d.chronoHandAngle - a, d.chronoHandHoldTimer]), 500); })"); ck("the hand rests while time is stopped", h[0] == 0 and h[1] > 0, h)
    bx = await pg.evaluate("() => { const c = document.querySelector('canvas').getBoundingClientRect(); return [c.left, c.top, c.width, c.height]; }")
    await pg.screenshot(path=f"{OUT}/s376_{t}{spec or 'plain'}_{Wd}.png", clip={'x': bx[0] + bx[2] * .16, 'y': bx[1] + bx[3] * .4, 'width': bx[2] * .5, 'height': bx[3] * .55})
  ck(f"{t}console clean", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def cost(b):
  pg = await level(b)
  M = """() => new Promise((res) => { const e = window.__eng, o = e.render.bind(e), t = []; e.render = (...a) => { const s = performance.now(); o(...a); t.push(performance.now() - s); }; setTimeout(() => { e.render = o; t.sort((a, b) => a - b); res([t.length, +t[t.length >> 1].toFixed(2), +t[Math.floor(t.length * .95)].toFixed(2)]); }, 5000); })"""
  for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', 'vaultguardian' if i < 4 else 'tombswarm', .42 + i * .025])
  await pg.wait_for_timeout(500); base = await pg.evaluate(M)
  for u, s in ((.4, 'a'), (.6, 'b')): await pg.evaluate(AT, ['chrono', u, .62, s])
  await pg.wait_for_timeout(1000); full = await pg.evaluate(M); print('INFO draw ms per frame [frames, middle, p95]: 14 creatures', base, '; plus two Chrono rings', full)
  ck("the rings, tints and specks add under 4 ms to a frame (p95)", full[2] - base[2] < 4); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1'])
    if 's' in PARTS: await asyncio.gather(specks(b, 'gold 1x', None, 1, False), specks(b, 'gold 2x', None, 2, False), specks(b, 'rust 1x', 'b', 1, False), specks(b, 'calm motion', None, 1, True))
    if 'h' in PARTS: await asyncio.gather(hand(b, 1), hand(b, 2), crops(b, False), crops(b, True))
    if 'c' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
