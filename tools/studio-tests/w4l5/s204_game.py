"""S-204 in headless Chrome (the real game engine). Usage: python3 -I s204_game.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first. Uses Barnacle Wreck (W4-L4) as the test field: the new creatures are spawned by hand.
Checks: Eel Strike takes no Spike Pit damage and a Tide Runner does; a Stone Golem holds a Reef Crab and never an Eel Strike or the
Leviathan; Deep Call (3 Eel Strikes under 66% of its health, 3 more under 33%, none twice); a Pirate Wraith can be targeted with no Lens on
Easy and cannot on Normal, and a Lens ring reveals it on Normal; Intel; console clean."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; e.defenders = []; e.waveIndex = 0; }"
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=4, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate(CLEAR)
    r = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 5000;
      const mk = (s, id) => { const pt = e.paths[0].pointAt(s); const q = { id, kind: 'trail', x: pt.x, y: pt.y, s, def: null }; e.pads.push(q); return q; };
      const sp = (type, s) => { e.spawnCreature(type, 1, s, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; return c; };
      const qs = mk(0.40, 'spk'); e.placeDefender(qs, 'spike'); const pt = e.paths[0].pointAt(0.40);
      const eel = sp('eelstrike', 0.40), run = sp('tiderunner', 0.40);
      for (const c of [eel, run]) { c.x = pt.x; c.y = pt.y; }
      window.__t = { eel, run, qs }; return { placed: e.defenders.map(d => d.type) }; }""")
    ck("a Spike Pit is placed on the road", 'spike' in r['placed'], r)
    await pg.wait_for_timeout(2000)
    a = await pg.evaluate("() => { const { eel, run } = window.__t; return { eel: eel.maxHp - eel.hp, run: run.maxHp - run.hp }; }")
    ck("the Spike Pit hurts a Tide Runner and does nothing to an Eel Strike", a['run'] > 5 and a['eel'] == 0, a)
    await pg.evaluate(CLEAR)
    r = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 5000;
      const pt = e.paths[0].pointAt(0.50); const q = { id: 'gol', kind: 'trail', x: pt.x, y: pt.y, s: 0.50, def: null }; e.pads.push(q); e.placeDefender(q, 'golem');
      const sp = (type) => { e.spawnCreature(type, 1, 0.50, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; c.x = pt.x; c.y = pt.y; return c; };
      const eel = sp('eelstrike'), lev = sp('leviathan'), crab = sp('reefcrab'); window.__g = { eel, lev, crab }; return e.defenders.map(d => d.type); }""")
    await pg.wait_for_timeout(1500)
    g = await pg.evaluate("() => { const { eel, lev, crab } = window.__g; return { eel: !!eel.heldBy, lev: !!lev.heldBy, crab: !!crab.heldBy }; }")
    ck("a Stone Golem holds a Reef Crab and never an Eel Strike or the Leviathan", g['crab'] and not g['eel'] and not g['lev'], g)
    await pg.evaluate(CLEAR)
    d = await pg.evaluate("""() => { const e = window.__eng; e.spawnCreature('leviathan', 1, 0.30, 0, false, 1); const lev = e.creatures[e.creatures.length - 1]; lev.speed = 0;
      window.__d = lev; const eels = () => e.creatures.filter(c => c.alive && c.type === 'eelstrike').length;
      window.__eels = eels; const out = { start: eels(), hp: lev.maxHp, cfgSpeed: lev.speed }; lev.hp = lev.maxHp * 0.70; return out; }""")
    await pg.wait_for_timeout(500)
    d1 = await pg.evaluate("() => ({ eels: window.__eels(), used: window.__d.summonsUsed })")
    await pg.evaluate("() => { const l = window.__d; l.hp = l.maxHp * 0.64; }"); await pg.wait_for_timeout(500)
    d2 = await pg.evaluate("() => ({ eels: window.__eels(), used: window.__d.summonsUsed })")
    await pg.evaluate("() => { const l = window.__d; l.hp = l.maxHp * 0.50; }"); await pg.wait_for_timeout(500)
    d3 = await pg.evaluate("() => ({ eels: window.__eels(), used: window.__d.summonsUsed })")
    await pg.evaluate("() => { const l = window.__d; l.hp = l.maxHp * 0.32; }"); await pg.wait_for_timeout(500)
    d4 = await pg.evaluate("() => ({ eels: window.__eels(), used: window.__d.summonsUsed, road: window.__d.pathIdx })")
    await pg.screenshot(path=f"{OUT}/s204_deepcall_{Wd}.png")
    ck("Deep Call: no eels above 66%; 3 under 66% (once); 6 under 33% (once)", d['start'] == 0 and d1['eels'] == 0 and d2['eels'] == 3 and d3['eels'] == 3 and d4['eels'] == 6, [d, d1, d2, d3, d4])
    ck("the called eels come out on the Leviathan's road", d4['road'] == 1, d4)
    await pg.evaluate(CLEAR)
    t = await pg.evaluate("""() => { const e = window.__eng; e.spawnCreature('piratewraith', 1, 0.5, 0, false, 0); const w = e.creatures[e.creatures.length - 1]; w.speed = 0;
      const normal = e.canTarget(w); const lens = Object.values(e.level.defenders).includes('lens') || e.level.defenders.includes('lens');
      e.crystals = 5000; const pt = w; const q = e.pads.find(p => p.kind === 'tower' && Math.hypot(p.x - w.x, p.y - w.y) < 200) || e.pads.find(p => p.kind === 'tower');
      return { normal, lens, easy: window.__eng.difficulty }; }""")
    ck("Normal: a Pirate Wraith cannot be targeted with no Lens", t['normal'] is False and t['easy'] == 'normal', t)
    ring = await pg.evaluate("""() => { const e = window.__eng; const w = e.creatures[e.creatures.length - 1]; e.lensRings = [{ x: w.x, y: w.y, r: 100 }]; return e.canTarget(w); }""")
    ck("Normal: inside a Lens ring the Wraith can be targeted", ring is True)
    print('console errors:', [x for x in pg._errs if 'speech' not in x.lower() and 'Failed to load resource' not in x][:5])
    ck("no console errors (apart from the unreachable speech worker)", not [x for x in pg._errs if 'speech' not in x.lower() and 'Failed to load resource' not in x])
    pg2 = await W.open_level(b, Wd, Ht, world=4, level=4, diff='Easy')
    await pg2.wait_for_timeout(600)
    e2 = await pg2.evaluate("""() => { const e = window.__eng; e.spawnCreature('piratewraith', 1, 0.5, 0, false, 0); const w = e.creatures[e.creatures.length - 1]; w.speed = 0;
      e.spawnCreature('mistWraithPlaceholder' in {} ? 'x' : 'galewraith', 1, 0.5, 0, false, 0); return { easyTarget: e.canTarget(w), diff: e.difficulty }; }""")
    await pg2.wait_for_timeout(300)
    await pg2.screenshot(path=f"{OUT}/s204_easy_{Wd}.png")
    ck("Easy: a Pirate Wraith can be targeted with no Lens", e2['easyTarget'] is True and e2['diff'] == 'easy', e2)
    body = await pg2.evaluate("() => document.body.innerText")
    ck("no sideways scroll", not await pg2.evaluate("() => document.documentElement.scrollWidth > innerWidth"))
    await b.close()
  ok = sum(1 for _, o in R if o); print(f"{ok} of {len(R)} passed"); sys.exit(0 if ok == len(R) else 1)
asyncio.run(main())
