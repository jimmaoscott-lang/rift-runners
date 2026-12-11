"""S-169 and S-170 in headless Chrome on The Mirror Shoals (W4-L2). Usage: python3 -I s169_mirror.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first (scratch: S-166 to S-170 with stand-in sprites and Saltglass Shore's
roads; after the real sync: AI Studio's map and banked art). Checks: level, towers, locks and start; Laser in the
tower bar; a Laser beside a Mirror Crab and a Reef Crab beams the Reef Crab only and heats up; the Mirror Crab takes
no laser damage; the Intel cards show both new creatures; console clean; screenshots saved."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
    pg = await W.open_level(b, Wd, Ht, world=4, level=2, diff='Normal')
    await pg.wait_for_timeout(600)
    info = await pg.evaluate("""() => { const e = window.__eng; return { id: e.level.id, defs: e.level.defenders, locked: e.level.lockedSpecs,
      start: e.crystals, waves: e.level.waves.length, rifts: e.riftsPos.length }; }""")
    ck("The Mirror Shoals: Laser is the last tower; Chain Harpoon and Twin Laser locked; start 580; 7 waves", info['id'] == 'w4-l2' and info['defs'][-1] == 'laser'
       and info['locked'] == {'harpoon': 'a', 'laser': 'a'} and info['start'] == 580 and info['waves'] == 7, info)
    body = await pg.evaluate("() => document.body.innerText")
    ck("the tower bar shows the Laser at 140", 'Laser' in body and '140' in body)
    await pg.evaluate("() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; }")
    r = await pg.evaluate("""() => { const e = window.__eng;
      e.spawnCreature('mirrorcrab', 0, 0.60, 0, false, 0); const m = e.creatures[e.creatures.length - 1]; m.hp = m.maxHp = 90000; m.speed = 0;
      e.spawnCreature('reefcrab', 0, 0.56, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.hp = c.maxHp = 90000; c.speed = 0;
      const pt = e.paths[0].pointAt(0.60); const q = { id: 'lz' + e.pads.length, kind: 'tower', x: pt.x + 90, y: pt.y - 30, s: 0, def: null }; e.pads.push(q);
      e.crystals = 700; e.placeDefender(q, 'laser'); const L = e.defenders[e.defenders.length - 1]; L.cd = 0; window.__h = { m, c, L };
      return { placed: L.type === 'laser' }; }""")
    ck("a Laser can be placed", r['placed'], r)
    await pg.wait_for_timeout(700)
    d1 = await pg.evaluate("() => { const { m, c, L } = window.__h; return { m: m.maxHp - m.hp, c: c.maxHp - c.hp, t: L.beamTargetId === c.id, s: L.beamStacks || 0 }; }")
    await pg.screenshot(path=f"{OUT}/mirror_{Wd}_laser.png")
    await pg.wait_for_timeout(2500)
    d2 = await pg.evaluate("() => { const { m, c, L } = window.__h; return { m: m.maxHp - m.hp, c: c.maxHp - c.hp, t: L.beamTargetId === c.id, s: L.beamStacks || 0 }; }")
    ck("the beam locks on the Reef Crab, never the Mirror Crab", d1['t'] and d2['t'] and d1['c'] > 0, [d1, d2])
    ck("the Mirror Crab takes no laser damage", d2['m'] == 0, d2)
    ck("the beam heats up (more stacks, more damage later)", d2['s'] > d1['s'] and d2['c'] > 3 * d1['c'], [d1, d2])
    await pg.screenshot(path=f"{OUT}/mirror_{Wd}_laser_hot.png")
    intel = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(x => /intel/i.test(x.innerText || x.getAttribute('aria-label') || ''));
      if (b) b.click(); return !!b; }""")
    await pg.wait_for_timeout(600)
    body = await pg.evaluate("() => document.body.innerText")
    ck("Intel shows the Mirror Crab and the Deep Lurker", intel and 'Mirror Crab' in body and 'Deep Lurker' in body, intel)
    await pg.evaluate("() => { const b = [...document.querySelectorAll('button')].find(x => (x.innerText || '').trim() === 'Mirror Crab'); if (b) b.click(); }")
    await pg.wait_for_timeout(500)
    body = await pg.evaluate("() => document.body.innerText")
    ck("the Mirror Crab card says a Laser will not aim at it", 'a Laser will not aim at it' in ' '.join(body.split()))
    await pg.screenshot(path=f"{OUT}/mirror_{Wd}_intel.png")
    errs = [e for e in pg._errs if 'speech' not in e.lower() and 'health' not in e.lower() and '404' not in e and 'Failed to load resource' not in e]
    ck("console: no errors beyond the known test-computer speech messages", not errs, errs[:3])
    await b.close()
  print(f"{sum(1 for _, ok in R if ok)} of {len(R)} passed")
asyncio.run(main())
