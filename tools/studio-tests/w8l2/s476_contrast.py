"""Two looks measured for S-476 (Null Field). Usage: python3 s476_contrast.py PORT. PYTHONPATH=tools/studio-tests/pyshim; pictures go to $SHOTS.
1. How well the Photon Spire's chain stands out: one drawn hop on the pale road and one on the rock, contrast ratio of the line's strongest pixel against the ground without it (at age .05, normal and calm).
2. How much each creature's picture brightens on the white hit blink (mean brightness of the picture's own pixels), so a pale creature can be compared with the rest."""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
W.URL = f"http://localhost:{sys.argv[1]}/rift-runners-studio/"; OUT = os.environ.get('SHOTS', '/tmp/s476'); os.makedirs(OUT, exist_ok=True)
C = """([spec, where]) => { const e = window.__eng, cv = document.querySelector('canvas'), k = cv.width / cv.getBoundingClientRect().width, c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  e.creatures = []; e.defenders = []; e.particles = []; e.floatingTexts = []; e.ambientMotes = [];
  const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }, L = d => .2126 * lin(d[0]) + .7152 * lin(d[1]) + .0722 * lin(d[2]);
  const p = e.paths[0]; let a, b; if (where === 'road') { a = p.pointAt(.49); b = p.pointAt(.53); } else { a = { x: 700, y: 560 }; b = { x: 760, y: 560 }; }
  const w = { a: 1.85, b: 3.5, n: 2.4 }[spec], mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }, s = e.worldToScreen(mid.x, mid.y);
  const grab = () => { e.render(); c.canvas.width = 41; c.canvas.height = 41; c.drawImage(cv, s.x * k - 20, s.y * k - 20, 41, 41, 0, 0, 41, 41); const d = c.getImageData(0, 0, 41, 41).data, o = []; for (let i = 0; i < d.length; i += 4) o.push(L([d[i], d[i + 1], d[i + 2]])); return o; };
  e.lightningArcs = []; const off = grab(); e.lightningArcs = [{ points: [{ x: a.x, y: a.y }, { x: b.x, y: b.y }], color: '#fcd98a', coreColor: '#fffbeb', width: w, age: .05, life: .25, style: 'photonspire' }]; const on = grab();
  e.lightningArcs = []; let m = 1; for (let i = 0; i < on.length; i++) m = Math.max(m, (Math.max(on[i], off[i]) + .05) / (Math.min(on[i], off[i]) + .05)); return +m.toFixed(2); }"""
B = """() => { const e = window.__eng, out = {}; const lin = v => { v /= 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
  const mean = cv => { const c = document.createElement('canvas'); c.width = c.height = 48; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(cv, 0, 0, 48, 48); const d = g.getImageData(0, 0, 48, 48).data; let s = 0, n = 0; for (let i = 0; i < d.length; i += 4) { const a = d[i + 3] / 255; s += a * (.2126 * lin(d[i]) + .7152 * lin(d[i + 1]) + .0722 * lin(d[i + 2])); n += a; } return s / n; };
  for (const [k, v] of Object.entries(e.sprites.sprites)) { if (!v || !v.canvas) continue; const a = mean(v.canvas), b = mean(e.getTintedSprite(v.canvas, 'brightness(1.85) saturate(1.4)')), q = mean(e.getTintedSprite(v.canvas, 'brightness(1.25) saturate(1.2)')); out[k] = [+a.toFixed(3), +(b - a).toFixed(3), +(q - a).toFixed(3)]; } return out; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for calm in (False, True):
      pg = await W.open_level(b, 1366, 768, world=8, level=2, diff='Normal', reduced=calm); await pg.wait_for_timeout(1500); await pg.wait_for_function("() => window.__eng.sprites && Object.keys(window.__eng.sprites.sprites).length > 20", timeout=40000); await pg.wait_for_timeout(1500)
      print('calm' if calm else 'normal', {f'{n} {w}': await pg.evaluate(C, [n, w]) for n in 'nab' for w in ('road', 'rock')})
      if not calm:
        r = await pg.evaluate(B); print('hit blink, biggest first (picture, added by 1.85, added by 1.25):'); print(sorted(((k, *v) for k, v in r.items()), key=lambda x: -x[2])[:14]); print({k: r.get(k) for k in ('mirrorknight', 'obsidianknight', 'nullswarm', 'voidhulk')})
      await pg.context.close()
    await b.close()
asyncio.run(main())
