"""S-198 and S-199 in headless Chrome on Barnacle Wreck (W4-L4). Usage: python3 -I s198_barnacle.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first (scratch: S-198 with stand-in sprites, a mock of S-197 on the brief's
sketched roads, then S-199; after the real sync: AI Studio's map and banked art). Checks: level, towers, start, waves;
the Poison Fog in the tower bar; a Fog on the road hurts a Barnacle Brute through its shell at the Fog's damage, stops
its regrowth and takes its armor off for 3 s after it leaves; a Jelly Drifter over the Fog takes nothing; a Brute
outside the Fog regrows 5% a second; a third Fog is refused; a Tesla zaps a Reef Crab and never a Jelly Drifter, and
holds fire with only a Jelly in range; Intel shows both new creatures; console clean; screenshots saved."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; e.defenders = []; e.waveIndex = 0; }"
SPAWN = """(e, type, s) => { e.spawnCreature(type, 0, s, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; return c; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=4, diff='Normal')
    await pg.wait_for_timeout(600)
    info = await pg.evaluate("""() => { const e = window.__eng; return { id: e.level.id, defs: e.level.defenders, locked: e.level.lockedSpecs,
      start: e.crystals, waves: e.level.waves.length, rifts: e.riftsPos.length, bal: e.level.balance }; }""")
    ck("Barnacle Wreck: Poison Fog is the last tower; Chain Harpoon, Twin Laser and Cluster Mortar locked, both Fog specialties open; start 580; 7 waves; 2 rifts",
       info['id'] == 'w4-l4' and info['defs'][-1] == 'fog' and info['locked'] == {'harpoon': 'a', 'laser': 'a', 'mortar': 'a'}
       and info['start'] == 580 and info['waves'] == 7 and info['rifts'] == 2, info)
    body = await pg.evaluate("() => document.body.innerText")
    ck("the tower bar shows the Fog at 110", 'Fog' in body and '110' in body)
    await pg.evaluate(CLEAR)
    r = await pg.evaluate("""() => { const e = window.__eng; const sp = """ + SPAWN + """;
      const pt = e.paths[0].pointAt(0.55); const q = { id: 'fg' + e.pads.length, kind: 'trail', x: pt.x, y: pt.y, s: 0.55, def: null }; e.pads.push(q);
      e.crystals = 2000; e.placeDefender(q, 'fog'); const F = e.defenders[e.defenders.length - 1];
      const c = sp(e, 'barnaclebrute', 0.55); c.x = pt.x; c.y = pt.y; c.maxHp = 100000; c.hp = 50000;
      const j = sp(e, 'jellydrifter', 0.55); j.x = pt.x; j.y = pt.y; j.maxHp = j.hp = 100000;
      window.__h = { c, j, F, pt }; return { placed: F.type === 'fog', kind: F.pad.kind }; }""")
    ck("a Poison Fog can be placed on the road", r['placed'] and r['kind'] == 'trail', r)
    await pg.wait_for_timeout(300)
    await pg.evaluate("() => { const h = window.__h; h.hp0 = h.c.hp; h.t0 = performance.now(); }")
    await pg.wait_for_timeout(2000)
    a = await pg.evaluate("""() => { const { c, j, hp0, t0 } = window.__h; const sec = (performance.now() - t0) / 1000;
      return { lost: hp0 - c.hp, sec, perSec: (hp0 - c.hp) / sec, shred: c.armorShredTimer, corrode: c.corrodeTimer, jelly: j.maxHp - j.hp }; }""")
    await pg.screenshot(path=f"{OUT}/barnacle_{Wd}_fog.png")
    ck("the Fog hurts the Brute through its shell at about 23.9 a second (no armor cut, no regrowth)", 21 <= a['perSec'] <= 25, a)
    ck("in the Fog the Brute's armor is off and it cannot regrow", a['shred'] > 2.5 and a['corrode'] > 0.5, a)
    ck("a Jelly Drifter over the Fog takes nothing", a['jelly'] == 0, a)
    b2 = await pg.evaluate("""() => { const e = window.__eng; const e0 = (c) => e.paths[0].pointAt(0.25).x; const { c } = window.__h; c.s = 0.25; c.x = e0(c); window.__h.hp1 = c.hp; return c.hp; }""")
    await pg.wait_for_timeout(2000)
    m = await pg.evaluate("() => { const { c } = window.__h; return { shred: c.armorShredTimer, regrew: c.hp - window.__h.hp1 }; }")
    ck("2 s after leaving the Fog its armor is still off (3 s rule) and regrowth is back", 0 < m['shred'] < 1.2 and m['regrew'] > 0, m)
    await pg.wait_for_timeout(1400)
    m2 = await pg.evaluate("() => { const { c } = window.__h; window.__h.hp2 = c.hp; window.__h.t2 = performance.now(); return { shred: c.armorShredTimer }; }")
    await pg.wait_for_timeout(1000)
    g = await pg.evaluate("""() => { const { c, hp2, t2 } = window.__h; const sec = (performance.now() - t2) / 1000; return { shred: c.armorShredTimer, perSec: (c.hp - hp2) / sec, want: 0.05 * c.maxHp }; }""")
    ck("after 3 s the armor is back, and outside the Fog the Brute regrows 5% of its health a second", m2['shred'] == 0 and abs(g['perSec'] - g['want']) / g['want'] < 0.12, [m2, g])
    lim = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 2000; const n0 = e.defenders.filter(d => d.type === 'fog').length;
      for (const s of [0.70, 0.85]) { const pt = e.paths[0].pointAt(s); const q = { id: 'fl' + s, kind: 'trail', x: pt.x, y: pt.y, s, def: null }; e.pads.push(q); e.placeDefender(q, 'fog'); }
      return { before: n0, after: e.defenders.filter(d => d.type === 'fog').length }; }""")
    ck("at most 2 Fogs: the third is refused", lim['before'] == 1 and lim['after'] == 2, lim)
    await pg.evaluate(CLEAR)
    z = await pg.evaluate("""async () => { const e = window.__eng; const sp = """ + SPAWN + """;
      const pt = e.paths[0].pointAt(0.40);
      const j = sp(e, 'jellydrifter', 0.40); j.maxHp = j.hp = 100000;
      const q = { id: 'tz' + e.pads.length, kind: 'tower', x: pt.x + 90, y: pt.y - 30, s: 0, def: null }; e.pads.push(q);
      e.crystals = 2000; e.placeDefender(q, 'tesla'); const T = e.defenders[e.defenders.length - 1]; T.cd = 0;
      e.lightningArcs = []; await new Promise(r => setTimeout(r, 1500));
      const alone = { arcs: e.lightningArcs.length, jelly: j.maxHp - j.hp };
      const c = sp(e, 'reefcrab', 0.40); c.maxHp = c.hp = 100000; c.x = j.x + 10; c.y = j.y;
      const c2 = sp(e, 'reefcrab', 0.40); c2.maxHp = c2.hp = 100000; c2.x = j.x - 30; c2.y = j.y + 10;
      await new Promise(r => setTimeout(r, 2500));
      return { alone, jelly: j.maxHp - j.hp, crab: c.maxHp - c.hp, crab2: c2.maxHp - c2.hp }; }""")
    ck("a Tesla holds fire when only a Jelly Drifter is in range", z['alone']['arcs'] == 0 and z['alone']['jelly'] == 0, z)
    ck("a Tesla zaps the Reef Crabs next to a Jelly Drifter and never the Jelly", z['crab'] > 0 and z['crab2'] > 0 and z['jelly'] == 0, z)
    await pg.screenshot(path=f"{OUT}/barnacle_{Wd}_tesla.png")
    await pg.evaluate(CLEAR)
    intel = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(x => /intel/i.test(x.innerText || x.getAttribute('aria-label') || ''));
      if (b) b.click(); return !!b; }""")
    await pg.wait_for_timeout(600)
    body = await pg.evaluate("() => document.body.innerText")
    ck("Intel shows the Barnacle Brute and the Jelly Drifter", intel and 'Barnacle Brute' in body and 'Jelly Drifter' in body, intel)
    await pg.evaluate("() => { const b = [...document.querySelectorAll('button')].find(x => (x.innerText || '').trim() === 'Jelly Drifter'); if (b) b.click(); }")
    await pg.wait_for_timeout(500)
    body = ' '.join((await pg.evaluate("() => document.body.innerText")).split())
    ck("the Jelly Drifter card says zap does nothing to it", 'Zap does nothing to it' in body)
    await pg.screenshot(path=f"{OUT}/barnacle_{Wd}_intel.png")
    errs = [e for e in pg._errs if 'speech' not in e.lower() and 'health' not in e.lower() and '404' not in e and 'Failed to load resource' not in e]
    ck("console: no errors beyond the known test-computer speech messages", not errs, errs[:3])
    await b.close()
  print(f"{sum(1 for _, ok in R if ok)} of {len(R)} passed")
asyncio.run(main())
