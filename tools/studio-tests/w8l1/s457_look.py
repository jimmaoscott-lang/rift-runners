"""S-457: does the first rift's label cover a creature, and are the map's top and bottom strips dark? Usage: s457_look.py PORT [SHOTS_DIR]
Counts road positions where a creature's body or health bar (145 up for the tall hulk, 46 to each side) is under the "wave incoming" label, on both Rift Edge roads,
at four window sizes. Strips: a pixel at the very bottom of the canvas on one level of Worlds 1, 6, 7 and 8."""
import asyncio, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from playwright.async_api import async_playwright
import w3l2_open as W
W.URL = f"http://localhost:{sys.argv[1]}/rift-runners-studio/"; OUT = sys.argv[2] if len(sys.argv) > 2 else '/tmp'
src = open(os.path.join(H, '..', 'w7l5', 'w7l5_play.py')).read(); exec(src[src.index('R = []'):src.index('async def part_a')])
COVER = """() => { const e = window.__eng; e.phase = 'wave'; let box = null; const o = e.roundRect.bind(e); const p0 = e.drawWorldPill.bind(e);
  e.drawWorldPill = (c, x, y, t, a, b) => { if (!t.startsWith('The Rift')) return p0(c, x, y, t, a, b); e.roundRect = (cc, X, Y, w, h, r) => { box = [X, Y, X + w, Y + h]; return o(cc, X, Y, w, h, r); }; p0(c, x, y, t, a, b); e.roundRect = o; };
  e.render(); e.drawWorldPill = p0; const out = e.paths.map(p => { let n = 0; for (let s = 0; s < 1; s += .005) { const q = p.pointAt(s); if (q.x + 46 > box[0] && q.x - 46 < box[2] && q.y > box[1] && q.y - 145 < box[3]) n++; } return n / 2; });
  const tl = e.worldToScreen(box[0], box[1]), br = e.worldToScreen(box[2], box[3]); return { percentOfRoadUnderLabel: out, screen: [tl.x, tl.y, br.x, br.y].map(Math.round) }; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    async def one(wd, ht):
      pg = await W.open_level(b, wd, ht, world=8, level=1, diff='Normal'); await pg.wait_for_timeout(4500)
      await pg.evaluate(CLEAR); print(wd, ht, await pg.evaluate(COVER))
      for i, (t, s, r) in enumerate((('voidhulk', .06, 0), ('riftwraith', .12, 0), ('vaultguardian', .2, 0), ('voidhulk', .06, 1), ('riftwraith', .12, 1), ('jettrooper', .17, 1))): await pg.evaluate(SPAWN, ['c%d' % i, t, s, 0, r])
      await pg.wait_for_timeout(600); await pg.screenshot(path=f'{OUT}/s457_{wd}x{ht}.png'); await pg.context.close()
    async def strip(w):
      pg = await W.open_level(b, 1366, 768, world=w, level=1, diff='Normal'); await pg.wait_for_timeout(800)
      print('World', w, 'strip', await pg.evaluate("() => { const e = window.__eng; e.render(); const d = e.ctx.getImageData(Math.round(e.canvas.width * .6), e.canvas.height - 4, 1, 1).data; return '#' + [d[0], d[1], d[2]].map(v => v.toString(16).padStart(2, '0')).join(''); }")); await pg.context.close()
    await asyncio.gather(*[one(*s) for s in ((1366, 768), (1093, 614))]); await asyncio.gather(*[one(*s) for s in ((1366, 650), (1093, 500))])
    if len(sys.argv) < 4: await asyncio.gather(strip(1), strip(6)); await asyncio.gather(strip(7), strip(8))
    await b.close()
asyncio.run(main())
