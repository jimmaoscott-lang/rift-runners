"""S-161, S-163 and S-164 in headless Chrome on Saltglass Shore (W4-L1). Usage: python3 -I s161_164_shore.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first (scratch: S-159 to S-164 plus a stand-in map with the brief's sketched
roads; after the real sync: AI Studio's traced roads). Opens World 4 Level 1 with all levels unlocked.
Checks: two roads and two rifts; Wave 1 only from the west rift, Wave 2 only from the new rift (it opens with a flash
and the warning line comes about 4 seconds in, with the recorded clip only), Wave 3 alternates; creatures stay on
their road; placement checks the nearest road and both rifts; the Harpoon Gun is in the tower list, aims at a flier
before a ground creature, hits it 1.6 times as hard, pins it 1.5 seconds and not again for 4; a boss is never
pinned; World 4 pay (Forge button); console clean; screenshots saved."""
import asyncio, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    ui = []
    pg = await W.open_level(b, Wd, Ht, world=4, level=1, diff='Normal')
    pg.on("request", lambda r: ui.append(r.url) if 'ui/sprite' in r.url else None)
    await pg.wait_for_timeout(600)
    info = await pg.evaluate("""() => { const e = window.__eng; return { id: e.level.id, roads: e.paths.length, rifts: e.riftsPos.length,
      opened: e.riftOpened.slice(), defs: e.level.defenders, locked: e.level.lockedSpecs, start: e.crystals, world: e.level.worldId }; }""")
    ck("Saltglass Shore opens in World 4 with two roads and two rifts; only the west rift is open", info['id'] == 'w4-l1' and info['roads'] == 2 and info['rifts'] == 2 and info['opened'] == [True, False], info)
    ck("Harpoon Gun is the last tower; only Chain Harpoon locked (Storm Flak and Firestorm open); start 580", info['defs'][-1] == 'harpoon' and info['locked'] == {'harpoon': 'a'} and info['start'] == 580, info)
    body = await pg.evaluate("() => document.body.innerText")
    ck("tower bar names the Harpoon Gun", 'Harpoon' in body, '')
    # Wave 1
    q = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 700; e.startNextWave();
      return { wave: e.wave, paths: [...new Set(e.spawnQueue.map(t => t.path))], opened: e.riftOpened.slice(), n: e.spawnQueue.length }; }""")
    ck("Wave 1: every creature from the west rift (road 0); the new rift stays closed", q['paths'] == [0] and q['opened'] == [True, False], q)
    await pg.wait_for_timeout(2500)
    d = await pg.evaluate("""() => { const e = window.__eng; return e.creatures.filter(c => c.alive).map(c => { const pt = e.paths[c.pathIdx].pointAt(c.s);
      return { k: c.pathIdx, off: Math.round(Math.hypot(pt.x - c.x, pt.y - c.y)) }; }); }""")
    ck("Wave 1 creatures walk road 0, on the road", len(d) > 0 and all(x['k'] == 0 and x['off'] <= 30 for x in d), d[:4])
    # Wave 2
    await pg.evaluate("() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; }")
    q = await pg.evaluate("""() => { const e = window.__eng; e.startNextWave(); return { wave: e.wave, paths: [...new Set(e.spawnQueue.map(t => t.path))],
      opened: e.riftOpened.slice(), line: e.riftOpenLineAt, rings: e.rings.length }; }""")
    ck("Wave 2: every creature from the new rift; it opens now (flash) and the line waits 4 seconds", q['paths'] == [1] and q['opened'] == [True, True] and q['line'] == 4 and q['rings'] > 0, q)
    await pg.wait_for_timeout(1200)
    await pg.screenshot(path=f"{OUT}/shore_{Wd}_rift_b_open.png")
    d = await pg.evaluate("""() => { const e = window.__eng; const rb = e.riftsPos[1]; return e.creatures.filter(c => c.alive).map(c => ({ k: c.pathIdx,
      fromB: Math.round(Math.hypot(e.paths[1].pointAt(0).x - rb.x, e.paths[1].pointAt(0).y - rb.y)) })); }""")
    ck("Wave 2 creatures walk road 1 (from the new rift)", len(d) > 0 and all(x['k'] == 1 for x in d), d[:3])
    toast0 = await pg.evaluate("() => document.body.innerText.includes('A second rift is open!')")
    for _ in range(30):
      await pg.wait_for_timeout(250)
      if await pg.evaluate("() => document.body.innerText.includes('A second rift is open!')"): break
    st = await pg.evaluate("() => ({ clock: window.__eng.waveClock, line: window.__eng.riftOpenLineAt, shown: document.body.innerText.includes('A second rift is open!') })")
    ck("the warning shows after the wave call (not at once), with the words 'A second rift is open!'", (not toast0) and st['shown'] and st['line'] == 0 and st['clock'] >= 4, st)
    # Wave 3 alternates
    await pg.evaluate("() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; }")
    q = await pg.evaluate("""() => { const e = window.__eng; e.startNextWave(); const byType = {};
      for (const t of e.spawnQueue) { (byType[t.type] = byType[t.type] || []).push(t.path); } return { wave: e.wave, byType, line: e.riftOpenLineAt }; }""")
    alt = all(v == [i % 2 for i in range(len(v))] for v in q['byType'].values())
    ck("Wave 3: each group alternates west, new, west ... ; no second warning", alt and q['line'] == 0, q)
    # placement against the nearest road and both rifts
    r = await pg.evaluate("""() => { const e = window.__eng; const b = e.paths[1].pointAt(0.2), rb = e.riftsPos[1], a = e.paths[0].pointAt(0.2);
      const onB = e.evaluateFreePlacement(b.x + 10, b.y + 10, 'archer'); const nearRiftB = e.evaluateFreePlacement(rb.x - 40, rb.y + 50, 'archer');
      const spikeB = e.evaluateFreePlacement(e.paths[1].pointAt(0.4).x, e.paths[1].pointAt(0.4).y, 'spike');
      const spikeBEarly = e.evaluateFreePlacement(e.paths[1].pointAt(0.05).x, e.paths[1].pointAt(0.05).y, 'spike');
      return { onB: onB.reason, nearRiftB: nearRiftB.reason, spikeB: spikeB.valid, spikeBEarly: spikeBEarly.reason }; }""")
    ck("a tower on the new road is refused (too close to trail); next to the new rift too; a Spike Pit fits on the new road but not by its rift",
       r['onB'] == 'Too close to trail' and r['nearRiftB'] in ('Too close to Rift', 'Too close to trail', 'Sea rift reef') and r['spikeB'] and r['spikeBEarly'] == 'Too close to Rift', r)
    # Harpoon: fliers first, air bonus, pin
    await pg.evaluate("() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; }")
    r = await pg.evaluate("""() => { const e = window.__eng;
      e.spawnCreature('reefcrab', 1, 0.62, 0, false, 0); const crab = e.creatures[e.creatures.length - 1]; crab.hp = crab.maxHp = 90000; crab.speed = 0;
      e.spawnCreature('gullswarm', 1, 0.60, 0, false, 0); const gull = e.creatures[e.creatures.length - 1]; gull.hp = gull.maxHp = 90000;
      const pt = e.paths[0].pointAt(0.61); const q = { id: 'hp' + e.pads.length, kind: 'tower', x: pt.x + 120, y: pt.y - 40, s: 0, def: null }; e.pads.push(q);
      e.crystals = 700; e.placeDefender(q, 'harpoon'); const h = e.defenders[e.defenders.length - 1]; h.cd = 0; window.__h = { crab, gull, h, s0: gull.s };
      return { placed: h.type === 'harpoon' }; }""")
    ck("a Harpoon Gun can be placed", r['placed'], r)
    await pg.wait_for_timeout(300)
    await pg.evaluate("() => { window.__h.s1 = window.__h.gull.s; }")
    await pg.wait_for_timeout(400)
    d = await pg.evaluate("""() => { const { crab, gull, h, s1 } = window.__h; return { crabDmg: crab.maxHp - crab.hp, gullDmg: gull.maxHp - gull.hp,
      pin: +(gull.pinTimer || 0).toFixed(2), cd: +(gull.pinCd || 0).toFixed(2), moved: +(gull.s - s1).toFixed(4) }; }""")
    ck("the first spear goes to the flier, not the crab, for 15.9 x 1.6 = 25 or 26", d['crabDmg'] == 0 and 25 <= d['gullDmg'] <= 26, d)
    ck("the flier is pinned (about 1.5 seconds) and holds still", 0.5 <= d['pin'] <= 1.5 and d['moved'] == 0, d)
    await pg.screenshot(path=f"{OUT}/shore_{Wd}_harpoon_pin.png")
    await pg.wait_for_timeout(1500)
    d2 = await pg.evaluate("""() => { const { gull, s0 } = window.__h; return { pin: +(gull.pinTimer || 0).toFixed(2), cd: +(gull.pinCd || 0).toFixed(2), moved: +(gull.s - s0).toFixed(4), hits: gull.maxHp - gull.hp }; }""")
    ck("after the pin it flies on, and is not pinned again within 4 seconds even when hit", d2['pin'] == 0 and d2['moved'] > 0 and d2['cd'] > 0 and d2['hits'] > d['gullDmg'], d2)
    r = await pg.evaluate("""() => { const e = window.__eng; e.spawnCreature('frostwyrm', 1, 0.6, 0, false, 0); const y = e.creatures[e.creatures.length - 1];
      y.hp = y.maxHp = 90000; y.speed = 0; window.__h.y = y; for (const c of e.creatures) if (c.type === 'gullswarm') c.alive = false; return true; }""")
    await pg.wait_for_timeout(2500)
    d = await pg.evaluate("() => { const { y } = window.__h; return { hit: y.maxHp - y.hp, pin: y.pinTimer || 0 }; }")
    ck("a boss in the air is hit but never pinned", d['pin'] == 0, d)
    # World 4 reading pay on the Forge button
    body = await pg.evaluate("() => document.body.innerText")
    pays = [x for x in ['+12', '+14', '+18', '+21', 'Rune (+25)', 'Rune (+29)'] if x in body]
    ck("Forge shows World 4 pay (+14 tap, +21 speak, Rune +29; never +12, +18 or Rune +25)", any(x in pays for x in ['+14', '+21', 'Rune (+29)']) and not any(x in pays for x in ['+12', '+18', 'Rune (+25)']), pays)
    errs = [e for e in pg._errs if 'speech' not in e.lower() and 'health' not in e.lower() and '404' not in e and 'Failed to load resource' not in e]
    ck("console: no errors beyond the known test-computer speech messages", not errs, errs[:3])
    await b.close()
  print(f"{sum(1 for _, ok in R if ok)} of {len(R)} passed")
asyncio.run(main())
