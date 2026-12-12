"""S-189 game check: asks the running game where an Archer Tower may stand on a 20 px grid and compares it with the
Python copy of the rule (geom.mask_rule). Usage:
python3 -I engine_grid.py PORT LEVELS.json MASKDIR world:level [world:level ...]
MASKDIR holds mask_<id>.npy from compile.py."""
import asyncio, sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'studio-tests'))
import geom as G
import w3l2_open as W
from playwright.async_api import async_playwright
W.URL = f"http://localhost:{sys.argv[1]}/rift-runners-studio/"
L = G.load_levels(sys.argv[2]); MD = sys.argv[3]
A = json.load(open(os.path.join(HERE, 'areas.json')))
xs = np.arange(20, 1600, 20); ys = np.arange(20, 900, 20)
GRID = "(pts) => { const e = window.__eng; e.defenders = []; return pts.map(([x, y]) => e.evaluateFreePlacement(x, y, 'archer')); }"
async def main():
  fails = 0
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for arg in sys.argv[4:]:
      w, l = map(int, arg.split(':'))
      pg = await W.open_level(b, 1366, 768, world=w, level=l, diff='Normal')
      lid = await pg.evaluate("() => window.__eng.level.id")
      X, Y = np.meshgrid(xs, ys); pts = np.stack([X.ravel(), Y.ravel()], 1)
      res = await pg.evaluate(GRID, pts.tolist())
      eng = np.array([r['valid'] for r in res])
      g = np.load(os.path.join(MD, f"mask_{'w4-l3' if lid == 'w4-l4' else lid}.npy")).astype(bool)
      pads = G.painted_pads(A.get(lid))
      py = G.mask_rule(L[lid], pts[:, 0].astype(float), pts[:, 1].astype(float), g, pads) == 0
      d = (eng != py).sum(); fails += d > 0
      reasons = {}
      for r in res:
        if not r['valid']: reasons[r.get('reason')] = reasons.get(r.get('reason'), 0) + 1
      print(lid, 'game allows', int(eng.sum()), 'python allows', int(py.sum()), 'differ', int(d), reasons)
      if d: print('  first differences', pts[eng != py][:8].tolist(), 'game', eng[eng != py][:8].tolist())
      await pg.close()
    await b.close()
  print('PASS' if not fails else 'FAIL')
asyncio.run(main())
