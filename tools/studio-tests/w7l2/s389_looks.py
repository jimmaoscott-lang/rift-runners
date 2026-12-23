"""S-389 looks and the Rift Anchor badge in headless Chrome (Rune Hall). Usage: python3 s389_looks.py WIDTH HEIGHT PORT PARTS
f = shell glint starts a second under heavy fire (1x, 2x, calm motion) and the shell break (no pop back); a = the Anchor badge
against the Rift Locks bar, student and Teacher Mode, pictures; with DY / DX env it moves the badge first (a trial, no code change);
c = drawing cost (run it alone). PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS."""
import asyncio, sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l2_play.py')).read()
exec(src[src.index('R = []'):src.index('def counts')])
Wd, Ht, PORT, PARTS = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s389'); os.makedirs(OUT, exist_ok=True); DY, DX = os.environ.get('DY'), os.environ.get('DX', '0')
async def level(b, calm=False, lv=2, wd=7):
  pg = await W.open_level(b, Wd, Ht, world=wd, level=lv, diff='Normal', reduced=calm); await pg.wait_for_timeout(600); return pg
GL = """(ms) => new Promise(res => { const c = window.__c.g, e = window.__eng; let n = 0, up = false, last = 0, big = 0; const t0 = performance.now();
  const hit = setInterval(() => e.damageCreature(c, 5, { damageType: 'physical', source: 'rocket' }), 60);
  const f = () => { const g = c.runeGlint || 0; if (g > last + .1) n++; last = g; if (performance.now() - t0 < ms) requestAnimationFrame(f); else { clearInterval(hit); res(+(n / ms * 1000).toFixed(2)); } }; f(); })"""
BR = """() => new Promise(res => { const c = window.__c.g, e = window.__eng, v = []; e.damageCreature(c, 5, { damageType: 'electric', source: 'tesla' }); const t0 = performance.now();
  const z = setInterval(() => e.damageCreature(c, 5, { damageType: 'electric', source: 'tesla' }), 150);
  const f = () => { v.push([Math.round(performance.now() - t0), +(c.runeBreakT || 0).toFixed(2), +(c.runeVis ?? 1).toFixed(2)]); if (performance.now() - t0 < 2500) requestAnimationFrame(f); else { clearInterval(z); res(v); } }; f(); })"""
async def flick(b, speed, calm):
  pg = await level(b, calm); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'runegolem', .62]); await pg.evaluate("s => { window.__eng.speed = s; }", speed); await pg.wait_for_timeout(400)
  r = await pg.evaluate(GL, 8000); n = f"{speed}x{' calm' if calm else ''}"; ck(f"shell glint, {n}: at most about once a second", r <= 1.15, r)
  v = await pg.evaluate(BR); after = [x for x in v if x[1] == 0 and x[0] > 60]; starts = sum(1 for i in range(1, len(v)) if v[i][1] > v[i - 1][1] + .1)
  ck(f"shell break, {n}: once, and the ring does not pop back", starts == 0 and (calm or not after or max(x[2] for x in after) < .1), [starts, after[:1]]); await pg.context.close()
MOVE = """(d) => { const e = window.__eng, o = e.drawWorldPill; e.drawWorldPill = function (c, x, y, t, ...z) { return o.call(this, c, t.includes('Rift Anchor') ? x + d[0] : x, t.includes('Rift Anchor') ? y + d[1] : y, t, ...z); }; }"""
BOX = """(d) => { const e = window.__eng, bar = document.querySelector('[data-tut=locks]').getBoundingClientRect(), cv = document.querySelector('canvas').getBoundingClientRect(); return new Promise(r => { const o = e.drawWorldPill;
  e.drawWorldPill = function (c, x, y, t, ...z) { if (t.includes('Rift Anchor')) { e.drawWorldPill = o; const a = e.worldToScreen(x, y + 17 + d[1]), l = e.worldToScreen(x - 120 + d[0], y); r({ badgeBottom: Math.round(cv.top + a.y), badgeLeft: Math.round(cv.left + l.x), barTop: Math.round(bar.top), barRight: Math.round(bar.right) }); } return o.call(this, c, x, y, t, ...z); }; }); }"""
async def badge(b):
  pg = await level(b)
  if DY is not None: await pg.evaluate(MOVE, [float(DX), float(DY)])
  await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['v', 'vaultguardian', .955]); await pg.evaluate(SPAWN, ['g', 'runegolem', .9]); await pg.wait_for_timeout(3500)
  for who in ('student', 'teacher'):
    if who == 'teacher':
      await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(500)
      await pg.get_by_role('button', name=re.compile('Teacher Tools')).first.click(); await pg.wait_for_timeout(300)
      i = pg.locator('input#teacher-code-input'); await i.fill('rift2026'); await i.press('Enter'); await pg.wait_for_timeout(500)
      await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
      if await pg.locator('input#teacher-code-input').count() or await pg.get_by_text('Teacher Progress').count():
        for n in ('Close settings', 'Close', 'Done'):
          q = pg.get_by_role('button', name=n)
          if await q.count(): await q.first.click(); break
        await pg.wait_for_timeout(600)
    r = await pg.evaluate(BOX, [float(DX), float(DY or 0)]); ck(f"Anchor badge clear of the locks bar, {who}", r['badgeBottom'] <= r['barTop'] - 2 or r['badgeLeft'] >= r['barRight'], r)
    await pg.screenshot(path=f"{OUT}/badge_{DY or 'now'}_{who}_{Wd}.png")
  await pg.context.close()
M = """() => new Promise((res) => { const e = window.__eng, o = e.render.bind(e), t = []; e.render = (...a) => { const s = performance.now(); o(...a); t.push(performance.now() - s); }; setTimeout(() => { e.render = o; t.sort((a, b) => a - b); res([t.length, +t[t.length >> 1].toFixed(2), +t[Math.floor(t.length * .95)].toFixed(2)]); }, 5000); })"""
async def cost(b):
  pg = await level(b); out = {}
  for name, kinds in (('older creatures', ['vaultguardian', 'tombswarm']), ('golems and wisps', ['runegolem', 'glyphwisp'])):
    await pg.evaluate(CLEAR)
    for i in range(14): await pg.evaluate(SPAWN, [f'j{i}', kinds[i % 2], .42 + i * .025])
    for x, y in ((.3, .34), (.5, .5), (.68, .3), (.5, .34)): await pg.evaluate(AT, ['radar' if y == .5 else ('arclance' if kinds[0] == 'runegolem' else 'tesla'), x, y])
    await pg.wait_for_timeout(700); out[name] = await pg.evaluate(M)
  ck("golems, wisps and lances add under 4 ms a frame (p95)", out['golems and wisps'][2] - out['older creatures'][2] < 4, out); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1'])
    if 'f' in PARTS: await asyncio.gather(flick(b, 1, False), flick(b, 2, False), flick(b, 1, True))
    if 'a' in PARTS: await badge(b)
    if 'c' in PARTS: await cost(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
