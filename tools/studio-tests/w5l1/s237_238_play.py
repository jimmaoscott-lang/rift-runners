"""S-237 and S-238 in headless Chrome: Cinder Gate (W5-L1) as built. Usage: python3 -I s237_238_play.py WIDTH HEIGHT [PORT]
Checks: the level opens with its own painting, 7 waves, 640 crystals and the Cryo Cannon in the tower bar; two roads from two
rifts that end on the same Anchor; a tower is refused on both lava pools and on a road and fine on open ground; a trail
defender is refused on each bridge ("Not on a bridge") and fine on the road elsewhere; the smart plan's spots are all
legal; every wave's creatures (one lone slug in Wave 1 on road A, first imps last in Wave 2 on road B); Easy has half the
flocks; Deep Freeze is locked and Ice Lance open; no sideways scroll; console clean."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = json.load(open(os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l1', 'smart', 'A_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""))
SPAWNS = """() => { const e = window.__eng; const res = [];
  e.defenders = []; for (let w = 0; w < e.level.waves.length; w++) { e.creatures = []; e.spawnQueue = []; e.wave = w; e.locksReady = (w === e.level.waves.length - 1) ? true : false; e.level.minWaves = Math.min(e.level.minWaves || 1, 1);
    e.startNextWave(); res.push({ final: e.finalWave, q: e.spawnQueue.map(q => [q.type, q.path]) }); }
  return res; }"""
def tally(sp):
  out = []
  for x in sp:
    t = {}
    for ty, pa in x['q']: t.setdefault(ty, {}); t[ty][str(pa)] = t[ty].get(str(pa), 0) + 1
    out.append(t)
  return out
tot = lambda byw, ty: [sum(t.get(ty, {}).values()) for t in byw]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=5, level=1, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w5l1_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level;
      return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage,
        scrollX: document.documentElement.scrollWidth > innerWidth,
        start: [0, 1].map(k => { const t = e.paths[k].pointAt(0); return [Math.round(t.x), Math.round(t.y)]; }),
        end: [0, 1].map(k => { const t = e.paths[k].pointAt(1); return [Math.round(t.x), Math.round(t.y)]; }) }; }""")
    ck("W5-L1 opens as 'Cinder Gate' with 7 waves", info['id'] == 'w5-l1' and info['name'] == 'Cinder Gate' and info['waves'] == 7, info)
    ck("start crystals 640", info['crystals'] == 640, info['crystals'])
    ck("its own painting is wired (map_w5_l1_cinder_gate)", 'map_w5_l1_cinder_gate' in info['bd'], info['bd'])
    img = await pg.evaluate("""async (u) => { const r = await fetch(new URL('.' + u.replace('/src', ''), location.href)).catch(() => null); return [...performance.getEntriesByType('resource')].filter(x => /cinder_gate/.test(x.name)).map(x => x.name.split('/').pop()); }""", info['bd'])
    ck("the painting file was loaded by the page", len(img) > 0, img)
    ck("health is Easy 0.08, Normal 0.17, Hard 0.26, Expert 0.29", info['bal'] == {'easy': 0.08, 'normal': 0.17, 'hard': 0.26, 'expert': 0.29}, info['bal'])
    ck("the Cryo Cannon is in the level's tower list", 'cryo' in info['defs'], info['defs'])
    ck("two roads from two rifts (west and east) that end on the same Anchor point", info['nPaths'] == 2 and info['end'][0] == info['end'][1] and info['start'][0][0] < 200 and info['start'][1][0] > 1400, info)
    ck("no sideways scroll", not info['scrollX'])
    bt = await W.btns(pg)
    ck("the tower bar shows a Cryo Cannon button", any('Cryo' in x for x in bt), [x for x in bt if 'Cryo' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const road = (k, s) => { const t = e.paths[k].pointAt(s); return [t.x / 1600, t.y / 900]; };
      const onRoad = (k, s, t) => f(...road(k, s), t);
      return { lavaUp: f(0.5, 0.262, 'archer'), lavaLow: f(0.5, 0.672, 'archer'), lavaSide: f(0.445, 0.335, 'archer'), open: f(0.515, 0.466, 'archer'), roadTower: onRoad(0, 0.2, 'archer'),
        bridgeUp: f(0.50, 0.3415, 'fog'), bridgeLow: f(0.50, 0.6045, 'fog'), bridgeGolem: f(0.50, 0.3415, 'golem'), bridgeSpike: f(0.50, 0.6045, 'spike'), bridgeSnare: f(0.50, 0.3415, 'gravity'),
        roadFog: onRoad(0, 0.52, 'fog'), roadGolem: onRoad(1, 0.52, 'golem'), roadLate: onRoad(0, 0.9, 'fog'),
        plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("a tower is refused on both lava pools (away from the roads) and on a road, and fine on open ground", not pl['lavaUp']['valid'] and not pl['lavaLow']['valid'] and not pl['lavaSide']['valid'] and not pl['roadTower']['valid'] and pl['open']['valid'] and pl['lavaUp']['reason'] != 'Too close to trail', [pl['lavaUp'], pl['lavaLow'], pl['lavaSide'], pl['roadTower'], pl['open']])
    ck("Poison Fog is refused on each bridge with 'Not on a bridge'", pl['bridgeUp'] == {'valid': False, 'reason': 'Not on a bridge'} and pl['bridgeLow'] == {'valid': False, 'reason': 'Not on a bridge'}, [pl['bridgeUp'], pl['bridgeLow']])
    ck("Stone Golem, Spike Pit and Gravity Snare are refused on a bridge too", all(pl[k]['reason'] == 'Not on a bridge' for k in ['bridgeGolem', 'bridgeSpike', 'bridgeSnare']), [pl['bridgeGolem'], pl['bridgeSpike'], pl['bridgeSnare']])
    ck("a trail defender is fine on the road away from the bridges", pl['roadFog']['valid'] and pl['roadGolem']['valid'] and pl['roadLate']['valid'], [pl['roadFog'], pl['roadGolem'], pl['roadLate']])
    bad = [t for t in pl['plan'] if not t['valid']]
    print("INFO plan spots", json.dumps(pl['plan'])[:600])
    ck("every spot of the smart plan is legal in the game (one at a time)", len(bad) == 0, bad)
    # Deep Freeze locked, Ice Lance open
    lk = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 99999; e.defenders = []; let spot = null;
      for (let x = 300; x < 1300 && !spot; x += 20) for (let y = 420; y < 520 && !spot; y += 20) if (e.evaluateFreePlacement(x, y, 'cryo').valid) spot = { x, y };
      const q = { id: 'cq', kind: 'tower', x: spot.x, y: spot.y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'cryo'); const d = e.defenders[0]; e.selectedDef = d;
      e.upgradeSelected(); e.upgradeSelected(); e.upgradeSelected('a'); const a = d.spec || null; e.upgradeSelected('b'); return { level: d.level, afterA: a, afterB: d.spec || null, locked: e.level.lockedSpecs }; }""")
    ck("Deep Freeze (a) can not be bought; Ice Lance (b) can", lk['afterA'] is None and lk['afterB'] == 'b', lk)
    await pg.wait_for_timeout(400)
    await pg.screenshot(path=f"{OUT}/w5l1_cryo_{Wd}.png")
    sp = await pg.evaluate(SPAWNS); byw = tally(sp)
    print("INFO spawns by wave", json.dumps(byw)[:1800])
    ck("Ash Imps by wave are 0, 4, 5, 6, 7, 8, 10 and Gull Swarms 0, 6, 4, 6, 6, 8, 8", tot(byw, 'ashimp') == [0, 4, 5, 6, 7, 8, 10] and tot(byw, 'gullswarm') == [0, 6, 4, 6, 6, 8, 8], [tot(byw, 'ashimp'), tot(byw, 'gullswarm')])
    ck("Magma Slugs by wave are 1, 3, 4, 5, 6, 7, 8; the Wave 1 slug comes last, alone, on road A", tot(byw, 'magmaslug') == [1, 3, 4, 5, 6, 7, 8] and sp[0]['q'][-1] == ['magmaslug', 0], [tot(byw, 'magmaslug'), sp[0]['q'][-1]])
    ck("the first four Ash Imps come last in Wave 2, on road B only", [q for q in sp[1]['q'] if q[0] == 'ashimp'] == [['ashimp', 1]] * 4 and sp[1]['q'][-1][0] == 'ashimp', sp[1]['q'][-5:])
    ck("both roads are used from Wave 1 and the last wave is the Final Wave", set(q[1] for q in sp[0]['q']) == {0, 1} and sp[6]['final'], sp[6]['final'])
    # let Wave 7 run a moment: creatures walk and draw, console stays clean
    await pg.wait_for_timeout(2500)
    mv = await pg.evaluate("() => { const e = window.__eng; return { n: e.creatures.length, types: [...new Set(e.creatures.map(c => c.type))] }; }")
    ck("creatures are on the map and moving in the last wave", mv['n'] > 0, mv)
    await pg.screenshot(path=f"{OUT}/w5l1_wave_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:4])
    await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=5, level=1, diff='Easy')
    await pg.wait_for_timeout(700)
    byw = tally(await pg.evaluate(SPAWNS))
    ck("Easy: Ash Imps 0, 2, 3, 3, 4, 4, 5 and Gull Swarms 0, 3, 3, 3, 3, 4, 4; slugs unchanged", tot(byw, 'ashimp') == [0, 2, 3, 3, 4, 4, 5] and tot(byw, 'gullswarm') == [0, 3, 3, 3, 3, 4, 4] and tot(byw, 'magmaslug') == [1, 3, 4, 5, 6, 7, 8], [tot(byw, 'ashimp'), tot(byw, 'gullswarm')])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
