"""S-205 in headless Chrome (the real game engine). Usage: python3 -I s205_game.py WIDTH HEIGHT [PORT]
Uses Barnacle Wreck (W4-L4) as the test field: a test pond (a box of deep water) is added to the level and the Net Boat is offered.
Checks: a boat is valid inside the pond and refused on land ("Boats go on deep water"); an ordinary tower is refused in the pond ("Deep water")
and still fine on land; at most 2 boats; the boat slows ground creatures and fliers; Grounding Nets pull a flier down for 2.5 s, again
only after 5 s; Barbed Nets hurt at about 10 a second; the plain boat does no damage; console clean."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; e.defenders = []; e.waveIndex = 0; e.crystals = 5000; }"
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=4, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate(CLEAR)
    s = await pg.evaluate("""() => { const e = window.__eng; const W = 1600, H = 900;
      // a pond in open water-free ground: find a legal archer spot first, then flood a box round it
      let spot = null;
      for (let x = 300; x < 1300 && !spot; x += 20) for (let y = 200; y < 700 && !spot; y += 20) { const r = e.evaluateFreePlacement(x, y, 'archer'); if (r.valid && e.evaluateFreePlacement(x + 120, y, 'archer').valid) spot = { x, y }; }
      const px = spot.x + 150, py = spot.y;
      e.level.waterPolys = [{ points: [[(px - 70) / W, (py - 50) / H], [(px + 70) / W, (py - 50) / H], [(px + 70) / W, (py + 50) / H], [(px - 70) / W, (py + 50) / H]], label: 'test pond' }];
      if (!e.level.defenders.includes('net')) e.level.defenders.push('net');
      window.__pond = { px, py, land: spot };
      return { px, py, land: spot,
        boatIn: e.evaluateFreePlacement(px, py, 'net'), boatLand: e.evaluateFreePlacement(spot.x, spot.y, 'net'),
        archerIn: e.evaluateFreePlacement(px, py, 'archer'), archerLand: e.evaluateFreePlacement(spot.x, spot.y, 'archer'),
        boatEdge: e.evaluateFreePlacement(px + 62, py, 'net'), archerShore: e.evaluateFreePlacement(px + 80, py, 'archer') }; }""")
    ck("a Net Boat is valid in the pond", s['boatIn']['valid'] is True, s['boatIn'])
    ck("a Net Boat on land is refused: Boats go on deep water", s['boatLand']['valid'] is False and s['boatLand']['reason'] == 'Boats go on deep water', s['boatLand'])
    ck("a Net Boat with its base over the shore edge is refused", s['boatEdge']['valid'] is False, s['boatEdge'])
    ck("an Archer in the pond is refused: Deep water; on land it is fine", s['archerIn']['valid'] is False and s['archerIn']['reason'] == 'Deep water' and s['archerLand']['valid'] is True, [s['archerIn'], s['archerLand']])
    ck("an Archer on the pond's shore is refused (12 px margin)", s['archerShore']['valid'] is False, s['archerShore'])
    # place boats: 2 allowed, third refused
    r = await pg.evaluate("""() => { const e = window.__eng; const { px, py } = window.__pond; const out = [];
      for (const dx of [0, -48, 48]) { const q = { id: 'nb' + dx, kind: 'tower', x: px + dx, y: py, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'net'); out.push(e.defenders.filter(d => d.type === 'net').length); }
      return out; }""")
    ck("at most 2 Net Boats: counts after three tries are 1, 2, 2", r == [1, 2, 2], r)
    await pg.screenshot(path=f"{OUT}/s205_boats_{Wd}.png")
    # slow and ground: use the first boat
    await pg.evaluate("""() => { const e = window.__eng; e.defenders.slice(1).forEach(d => d.hp = 0); e.defenders = [e.defenders[0]]; const d = e.defenders[0]; e.crystals = 5000;
      e.selectedDef = d; e.upgradeSelected(); e.upgradeSelected(); e.upgradeSelected('a'); window.__boat = d; }""")
    st = await pg.evaluate("() => ({ spec: window.__boat.spec, level: window.__boat.level })")
    ck("the boat takes Grounding Nets (specialty a)", st['spec'] == 'a', st)
    t = await pg.evaluate("""() => { const e = window.__eng; const { px, py } = window.__pond;
      e.phase = 'wave'; const sp = (type) => { e.spawnCreature(type, 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; c.x = px; c.y = py; return c; };
      const crab = sp('reefcrab'), wraith = sp('piratewraith'); window.__t = { crab, wraith, t0: performance.now() };
      return { flyingAtStart: e.isFlying(wraith) }; }""")
    await pg.wait_for_timeout(150)
    await pg.evaluate("() => { const { crab, wraith } = window.__t; const d = window.__boat; wraith.x = crab.x; wraith.y = crab.y; d.pad.x = crab.x; d.pad.y = crab.y; window.__t.t0 = performance.now(); }")
    await pg.wait_for_timeout(300)
    a = await pg.evaluate("() => { const { crab, wraith } = window.__t; const e = window.__eng; return { crabSlow: crab.slowMult, wraithSlow: wraith.slowMult, flying: e.isFlying(wraith), netCool: wraith.netCool }; }")
    ck("the boat slows a ground creature and a flier by about 55%", abs(a['crabSlow'] - 0.45) < 0.06 and abs(a['wraithSlow'] - 0.45) < 0.06, a)
    ck("Grounding Nets pull the Pirate Wraith to the ground", t['flyingAtStart'] is True and a['flying'] is False, [t, a])
    await pg.wait_for_timeout(2600)
    a2 = await pg.evaluate("() => ({ flying: window.__eng.isFlying(window.__t.wraith), cool: window.__t.wraith.netCool })")
    ck("after 2.5 s it flies again and the nets are cooling down (5 s)", a2['flying'] is True and a2['cool'] > 1, a2)
    await pg.wait_for_timeout(2400)
    a3 = await pg.evaluate("() => ({ flying: window.__eng.isFlying(window.__t.wraith) })")
    ck("after 5 s the nets pull it down again", a3['flying'] is False, a3)
    # Barbed nets vs plain
    await pg.evaluate(CLEAR)
    z = await pg.evaluate("""() => { const e = window.__eng; const { px, py } = window.__pond; const out = {};
      for (const spec of ['b', null]) { e.defenders = []; for (const c of e.creatures) c.alive = false; e.creatures = [];
        const q = { id: 'bb' + spec, kind: 'tower', x: px, y: py, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'net'); const d = e.defenders[0]; e.selectedDef = d;
        if (spec) { e.upgradeSelected(); e.upgradeSelected(); e.upgradeSelected(spec); }
        e.phase = 'wave'; e.spawnCreature('wisp', 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; c.x = px; c.y = py;
        window['__' + (spec || 'plain')] = { c, d }; }
      { const { c, d } = window.__plain; d.pad.x = c.x; d.pad.y = c.y; }
      return true; }""")
    await pg.wait_for_timeout(100)
    # the last set up is the plain boat; measure it, then switch to barbed
    pl = await pg.evaluate("() => { const { c } = window.__plain; window.__plain.hp0 = c.hp; return c.hp; }")
    await pg.wait_for_timeout(2000)
    pd = await pg.evaluate("() => { const { c, hp0 } = window.__plain; return hp0 - c.hp; }")
    ck("the plain boat does no damage", pd == 0, pd)
    await pg.evaluate("""() => { const e = window.__eng; const { px, py } = window.__pond; e.defenders = []; for (const c of e.creatures) c.alive = false; e.creatures = [];
      const q = { id: 'bb2', kind: 'tower', x: px, y: py, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'net'); const d = e.defenders[0]; e.selectedDef = d; e.upgradeSelected(); e.upgradeSelected(); e.upgradeSelected('b');
      e.phase = 'wave'; e.spawnCreature('wisp', 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; c.x = px; c.y = py; window.__barb = { c, d, hp0: c.hp, t0: performance.now() }; }""")
    await pg.wait_for_timeout(150)
    await pg.evaluate("() => { const { c, d } = window.__barb; d.pad.x = c.x; d.pad.y = c.y; window.__barb.hp0 = c.hp; window.__barb.t0 = performance.now(); }")
    await pg.wait_for_timeout(2000)
    bd = await pg.evaluate("() => { const { c, hp0, t0 } = window.__barb; const sec = (performance.now() - t0) / 1000; return { perSec: (hp0 - c.hp) / sec }; }")
    ck("Barbed Nets hurt an unarmored Rift Wisp at about 10 a second", 7 <= bd['perSec'] <= 12, bd)
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'Failed to load resource' not in x]
    ck("no console errors (apart from the unreachable speech worker)", not errs, errs[:3])
    ck("no sideways scroll", not await pg.evaluate("() => document.documentElement.scrollWidth > innerWidth"))
    await b.close()
  ok = sum(1 for _, o in R if o); print(f"{ok} of {len(R)} passed"); sys.exit(0 if ok == len(R) else 1)
asyncio.run(main())
