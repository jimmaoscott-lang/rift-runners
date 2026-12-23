"""How much of the battlefield flashes in Gilded Crypt's Wave 7 with smart plan A fully built? Usage: python3 wave7_flash.py WIDTH HEIGHT PORT MODE
MODE: ray | noray (plan A without its Gamma Ray) | calm. Counts, for every one-second window, the 64 x 36 screen cells that flash
more than three times (0.1 brightness, up and down), the largest joined patch of them in pixels (WCAG 2.3.1 limit: 21,824), the
glow's damage numbers, and saves the frame with the biggest change to $SHOTS. Moving creatures count too, so read it beside noray."""
import asyncio, base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, 'w7l3_play.py')).read(); exec(src[src.index('CLEAR = '):src.index('def counts')])
Wd, Ht, PORT, MODE = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s403'); PLAN = json.load(open(os.path.join(HERE, '../../power-plan/step9w7l3/smart/A_traced.json')))
GO = """() => { const e = window.__eng, cv = document.querySelector('canvas'), o = e.render.bind(e), n = window.__n = { glowNumbers: 0, numbers: 0, rays: 0, mostGlowing: 0, change: 0, g: [], t: [] }; let dot = false; const d = e.damageCreature, ft = e.spawnFloatingText;
  e.damageCreature = function (c, x, q) { dot = !!(q && q.isDot && q.source === 'gammaray'); if (q && q.source === 'gammaray' && !q.isDot) n.rays++; const r = d.call(this, c, x, q); dot = false; return r; };
  e.spawnFloatingText = function (x, y, t, ...z) { if (/^-\\d/.test(t)) { n.numbers++; if (dot) n.glowNumbers++; } return ft.call(this, x, y, t, ...z); };
  const f = document.createElement('canvas'); f.width = 64; f.height = 36; const c = f.getContext('2d', { willReadFrequently: true }), lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
  const keep = document.createElement('canvas'); keep.width = cv.width; keep.height = cv.height; const k = keep.getContext('2d');
  e.render = (...a) => { o(...a); if (e.paused) return; c.drawImage(cv, 0, 0, 64, 36); const p = c.getImageData(0, 0, 64, 36).data, l = new Float32Array(2304); for (let i = 0; i < 2304; i++) l[i] = .2126 * lin(p[4 * i]) + .7152 * lin(p[4 * i + 1]) + .0722 * lin(p[4 * i + 2]);
    const q = n.g[n.g.length - 1]; if (q) { let m = 0; for (let i = 0; i < 2304; i++) if (Math.abs(l[i] - q[i]) >= .1) m++; if (m > n.change) { n.change = m; k.drawImage(cv, 0, 0); n.fx = { explosions: (e.explosions || []).map(x => x.theme + ' ' + Math.round(x.radius || x.r || 0)) }; } }
    n.g.push(l); n.t.push(performance.now()); n.mostGlowing = Math.max(n.mostGlowing, e.creatures.filter(x => x.glowT > 0).length); }; window.__keep = keep;
  e.creatures = []; e.spawnQueue = []; e.wave = 6; e.phase = 'build'; e.locksReady = true; e.sealDone = true; e.startNextWave(); }"""
END = """() => { const n = window.__n, g = n.g, t = n.t, at = [], r = document.querySelector('canvas').getBoundingClientRect(), px = r.width * r.height / 2304;
  for (let j = 0; j < 2304; j++) { const a = []; let lo = g[0][j], hi = lo, dir = 0; for (let i = 1; i < g.length; i++) { const v = g[i][j]; lo = Math.min(lo, v); hi = Math.max(hi, v); if (dir <= 0 && v - lo >= .1) { a.push(t[i]); dir = 1; hi = v; } else if (dir >= 0 && hi - v >= .1) { a.push(t[i]); dir = -1; lo = v; } } at.push(a); }
  let cells = 0, patch = 0, secs = 0; for (let s = t[0]; s < t[t.length - 1] - 1000; s += 250) { const on = at.map(a => a.filter(x => x >= s && x < s + 1000).length >= 8), seen = new Uint8Array(2304); let c = 0, big = 0;
    for (let j = 0; j < 2304; j++) if (on[j] && !seen[j]) { const st = [j]; seen[j] = 1; let m = 0; while (st.length) { const q = st.pop(); m++; const x = q % 64; for (const u of [x > 0 ? q - 1 : -1, x < 63 ? q + 1 : -1, q - 64, q + 64]) if (u >= 0 && u < 2304 && on[u] && !seen[u]) { seen[u] = 1; st.push(u); } } c += m; big = Math.max(big, m); }
    cells = Math.max(cells, c); patch = Math.max(patch, big); if (big * px > 21824) secs++; }
  const { g: _g, t: _t, ...rest } = n; return { ...rest, changePct: +(n.change / 23.04).toFixed(1), seconds: Math.round((t[t.length - 1] - t[0]) / 1000), fps: Math.round(g.length / (t[t.length - 1] - t[0]) * 1000), flashingPxInOneSecond: Math.round(cells * px), largestPatchPx: Math.round(patch * px), windowsOverLimit: secs, pic: window.__keep.toDataURL('image/jpeg', .9) }; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--force-device-scale-factor=1']); pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal', reduced=MODE == 'calm'); await pg.wait_for_timeout(4500); await pg.evaluate(CLEAR)
    for t in PLAN:
      if MODE == 'noray' and t['type'] == 'gammaray': continue
      up = t.get('upgrades') or []; sp = next((u['spec'] for u in up if 'spec' in u), None); lv = max([u.get('level', 1) for u in up] + [1]); await pg.evaluate(AT, [t['type'], t['position']['u'], t['position']['v'], sp])
      if not sp: await pg.evaluate("(l) => { window.__d.level = l; }", lv)
    await pg.evaluate(GO)
    for _ in range(80):
      await pg.wait_for_timeout(500); k = pg.get_by_role('button', name='OK', exact=True)
      if await k.count(): await k.first.click()
      if await pg.evaluate("() => { const e = window.__eng; return !e.creatures.length && !e.spawnQueue.length; }"): break
    r = await pg.evaluate(END); open(f"{OUT}/wave7_{MODE}_{Wd}.jpg", 'wb').write(base64.b64decode(r.pop('pic').split(',')[1])); print(MODE, r); await b.close()
asyncio.run(main())
