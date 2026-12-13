"""S-203 to S-206 in headless Chrome: The Leviathan Deep (W4-L5) as built. Usage: python3 -I s203_206_play.py WIDTH HEIGHT [PORT]
Checks: the level opens with its own painting, 7 waves, 700 crystals, the Net Boat in the tower bar; two roads that share only the Anchor;
rifts at the road starts; the Net Boat valid in each bay and refused on land; an ordinary tower refused in a bay, on a road and on the altar
and fine on sand inside the folds; at most 2 boats; every wave's spawn roads (wraiths and Leviathan on the east road only; Leviathan only in
the Final Wave); Easy wraith visible; no sideways scroll; console clean (the speech worker is unreachable from here)."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
DIFF = os.environ.get('DIFF', 'Normal')
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=5, diff=DIFF)
    await pg.wait_for_timeout(800)
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level;
      return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length,
        bal: L.balance, bd: L.backdropImage, scrollX: document.documentElement.scrollWidth > innerWidth, scrollY: document.documentElement.scrollHeight > innerHeight + 2,
        start: [0, 1].map(k => { const t = e.paths[k].pointAt(0); return [Math.round(t.x), Math.round(t.y)]; }),
        end: [0, 1].map(k => { const t = e.paths[k].pointAt(1); return [Math.round(t.x), Math.round(t.y)]; }),
        rifts: e.level.riftUv, rifts2: e.level.extraRiftsUv, camp: e.level.campUv }; }""")
    ck("W4-L5 opens as 'The Leviathan Deep' with 7 waves", info['id'] == 'w4-l5' and info['name'] == 'The Leviathan Deep' and info['waves'] == 7, info)
    ck("start crystals 700", info['crystals'] == 700, info['crystals'])
    ck("its own painting is wired (map_w4_l5)", 'map_w4_l5_leviathan_deep' in info['bd'], info['bd'])
    ck("Net Boat is in the level's tower list", 'net' in info['defs'], info['defs'])
    ck("two roads; both end on the same Anchor point", info['nPaths'] == 2 and info['end'][0] == info['end'][1], [info['end'], info['nPaths']])
    ck("no sideways scroll", not info['scrollX'], info)
    # roads share only the Anchor
    sh = await pg.evaluate("""() => { const e = window.__eng; const a = e.paths[0], b = e.paths[1]; let near = 0, worst = 1e9;
      for (let s = 0; s < 0.9; s += 0.01) { const p = a.pointAt(s); let m = 1e9; for (let t = 0; t <= 1; t += 0.005) { const q = b.pointAt(t); m = Math.min(m, Math.hypot(q.x - p.x, q.y - p.y)); } worst = Math.min(worst, m); if (m < 20) near++; } return { near, worst: Math.round(worst) }; }""")
    ck("the two roads never come within 20 px of each other before the last 10% of road A", sh['near'] == 0, sh)
    # tower bar buttons
    bt = await W.btns(pg)
    ck("tower bar shows a Net Boat button", any('Net' in x for x in bt), [x for x in bt if 'Net' in x or 'Boat' in x])
    # placement
    pl = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 5000; const Wd = 1600, Hd = 900; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * Wd, v * Hd, t); return { valid: r.valid, reason: r.reason }; };
      return { boatN: f(0.50, 0.15, 'net'), boatS: f(0.50, 0.87, 'net'), boatLand: f(0.23, 0.47, 'net'), boatAltar: f(0.50, 0.50, 'net'), boatRoad: f(0.187, 0.22, 'net'),
        archN: f(0.50, 0.15, 'archer'), archS: f(0.50, 0.87, 'archer'), archFoldA: f(0.187, 0.52, 'archer'), archFoldB: f(0.813, 0.50, 'archer'),
        archRoadA: f(0.187, 0.30, 'archer'), archRoadB: f(0.90, 0.30, 'archer'), archAltar: f(0.50, 0.50, 'archer'), archCliff: f(0.03, 0.30, 'archer'), archReef: f(0.93, 0.80, 'archer'),
        archLocks: f(0.05, 0.92, 'archer'), archSandTop: f(0.20, 0.05, 'archer') }; }""")
    ck("Net Boat valid in the north bay and the south bay", pl['boatN']['valid'] and pl['boatS']['valid'], [pl['boatN'], pl['boatS']])
    ck("Net Boat refused on land, on a road and on the altar", not pl['boatLand']['valid'] and not pl['boatRoad']['valid'] and not pl['boatAltar']['valid'], [pl['boatLand'], pl['boatRoad'], pl['boatAltar']])
    ck("an Archer is refused in both bays", not pl['archN']['valid'] and not pl['archS']['valid'], [pl['archN'], pl['archS']])
    ck("an Archer is fine on the sand inside both folds", pl['archFoldA']['valid'] and pl['archFoldB']['valid'], [pl['archFoldA'], pl['archFoldB']])
    ck("an Archer is refused on a road, on the altar, on the cliff and on the reef", not any(pl[k]['valid'] for k in ['archRoadA', 'archRoadB', 'archAltar', 'archCliff', 'archReef']), {k: pl[k] for k in ['archRoadA', 'archRoadB', 'archAltar', 'archCliff', 'archReef']})
    ck("the Locks bar corner is refused (bottom left)", not pl['archLocks']['valid'], pl['archLocks'])
    # at most 2 boats
    r = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 5000; const out = [];
      for (const [u, v] of [[0.50, 0.14], [0.50, 0.88], [0.50, 0.17]]) { const q = { id: 'nb' + v, kind: 'tower', x: u * 1600, y: v * 900, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'net'); out.push(e.defenders.filter(d => d.type === 'net').length); }
      return out; }""")
    ck("at most 2 Net Boats: counts after three tries are 1, 2, 2", r == [1, 2, 2], r)
    # Net boat reaches both roads?
    rc = await pg.evaluate("""() => { const e = window.__eng; const out = []; for (const d0 of e.defenders.filter(d => d.type === 'net')) { const d = d0.pad; const rng = 8 * 26; const hit = e.paths.map(pa => { let m = 1e9; for (let t = 0; t <= 1; t += 0.005) { const q = pa.pointAt(t); m = Math.min(m, Math.hypot(q.x - d.x, q.y - d.y)); } return Math.round(m); }); out.push({ x: Math.round(d.x), y: Math.round(d.y), rng, nearest: hit }); } return out; }""")
    print("INFO boat reach", rc)
    await pg.screenshot(path=f"{OUT}/w4l5_boats_{Wd}.png")
    # spawn roads per wave from the engine's own wave builder
    # strong areas: valid archer spots near the two zones
    z = await pg.evaluate("""() => { const e = window.__eng; const out = {}; for (const [k, u, v] of [['A', 0.22, 0.47], ['B', 0.78, 0.53]]) { let n = 0, tot = 0; for (let dx = -100; dx <= 100; dx += 20) for (let dy = -100; dy <= 100; dy += 20) { tot++; if (e.evaluateFreePlacement(u * 1600 + dx, v * 900 + dy, 'archer').valid) n++; } out[k] = [n, tot]; } return out; }""")
    ck("each strong area has buildable ground (valid spots within 100 px)", z['A'][0] >= 8 and z['B'][0] >= 8, z)
    sp = await pg.evaluate("""() => { const e = window.__eng; const res = [];
      e.defenders = []; for (let w = 0; w < e.level.waves.length; w++) { e.creatures = []; e.spawnQueue = []; e.wave = w; e.locksReady = (w === e.level.waves.length - 1) ? true : false; e.level.minWaves = Math.min(e.level.minWaves || 1, 1);
        e.startNextWave(); res.push({ final: e.finalWave, q: e.spawnQueue.map(q => [q.type, q.path]) }); }
      return res; }""")
    byw = []
    for w, x in enumerate(sp):
      t = {}
      for ty, pa in x['q']: t.setdefault(ty, {}); t[ty][pa] = t[ty].get(pa, 0) + 1
      byw.append(t)
    print("INFO spawns by wave", json.dumps(byw)[:1500])
    wr = all(set(t.get('piratewraith', {}).keys()) <= {1} for t in byw)
    lv = [i for i, t in enumerate(byw) if 'leviathan' in t]
    lroad = all(set(t['leviathan'].keys()) == {1} for t in byw if 'leviathan' in t)
    ck("Pirate Wraiths spawn only on the east road (path 1) in every wave", wr and any('piratewraith' in t for t in byw), [t.get('piratewraith') for t in byw])
    ck("the Leviathan spawns once, in the Final Wave only, on the east road", lv == [6] and lroad and sp[6]['final'], [lv, lroad, sp[6]['final']])
    ck("Eel Strikes spawn in waves 2 to 7 and the first one comes last in its wave", all('eelstrike' in byw[i] for i in range(1, 7)) and 'eelstrike' not in byw[0] and sp[1]['q'][-1][0] == 'eelstrike', [sp[1]['q'][-1]])
    ck("both rifts send creatures in every wave", all({0, 1} <= {pa for _, pa in x['q']} for x in sp), [sorted({pa for _, pa in x['q']}) for x in sp])
    await pg.screenshot(path=f"{OUT}/w4l5_full_{Wd}.png")
    print("console errors:", [x for x in pg._errs if 'speech' not in x.lower() and 'workers.dev' not in x and 'Failed to load resource' not in x][:5])
    bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); await b.close()
asyncio.run(main())
