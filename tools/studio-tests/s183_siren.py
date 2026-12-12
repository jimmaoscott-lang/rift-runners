"""S-183 and S-184 in headless Chrome on Siren Reef (W4-L3). Usage: python3 -I s183_siren.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first (scratch: S-183 and S-184 with stand-in sprites and The Mirror Shoals'
roads; after the real sync: AI Studio's map and banked art). Checks: level, towers, locks and start; Tide Mortar in
the tower bar; a Mortar lobs a shell that hurts a Reef Crab and not a Gull Swarm over it; a Siren heals a hurt
creature next to it by 14% with a teal ring and shields it; a Tide Runner is slowed half as much as a Reef Crab by
the same Frost Tower; the Intel cards show both new creatures; console clean; screenshots saved."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; e.defenders = []; }"
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=3, diff='Normal')
    await pg.wait_for_timeout(600)
    info = await pg.evaluate("""() => { const e = window.__eng; return { id: e.level.id, defs: e.level.defenders, locked: e.level.lockedSpecs,
      start: e.crystals, waves: e.level.waves.length, rifts: e.riftsPos.length }; }""")
    ck("Siren Reef: Tide Mortar is the last tower; Chain Harpoon, Twin Laser and Cluster Mortar locked; start 580; 7 waves; 2 rifts",
       info['id'] == 'w4-l3' and info['defs'][-1] == 'mortar' and info['locked'] == {'harpoon': 'a', 'laser': 'a', 'mortar': 'a'}
       and info['start'] == 580 and info['waves'] == 7 and info['rifts'] == 2, info)
    body = await pg.evaluate("() => document.body.innerText")
    ck("the tower bar shows the Mortar at 135", 'Mortar' in body and '135' in body)
    await pg.evaluate(CLEAR)
    r = await pg.evaluate("""() => { const e = window.__eng;
      e.spawnCreature('reefcrab', 0, 0.60, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.hp = c.maxHp = 90000; c.speed = 0;
      e.spawnCreature('gullswarm', 0, 0.60, 0, false, 0); const g = e.creatures[e.creatures.length - 1]; g.hp = g.maxHp = 90000; g.speed = 0; g.x = c.x; g.y = c.y;
      const pt = e.paths[0].pointAt(0.60); const q = { id: 'mz' + e.pads.length, kind: 'tower', x: pt.x + 160, y: pt.y - 40, s: 0, def: null }; e.pads.push(q);
      e.crystals = 700; e.placeDefender(q, 'mortar'); const M = e.defenders[e.defenders.length - 1]; M.cd = 0; window.__h = { c, g, M };
      return { placed: M.type === 'mortar' }; }""")
    ck("a Tide Mortar can be placed", r['placed'], r)
    await pg.wait_for_timeout(250)
    shell = await pg.evaluate("() => window.__eng.projectiles.some(p => p.kind === 'mortar')")
    await pg.screenshot(path=f"{OUT}/siren_{Wd}_mortar_shell.png")
    await pg.wait_for_timeout(3000)
    d = await pg.evaluate("() => { const { c, g } = window.__h; return { c: c.maxHp - c.hp, g: g.maxHp - g.hp }; }")
    ck("the Mortar lobs a shell; it hurts the Reef Crab and never the Gull Swarm above it", shell and d['c'] > 0 and d['g'] == 0, [shell, d])
    await pg.screenshot(path=f"{OUT}/siren_{Wd}_mortar.png")
    await pg.evaluate(CLEAR)
    h = await pg.evaluate("""() => { const e = window.__eng; e.rings = []; window.__rc = []; const push0 = e.rings.push.bind(e.rings);
      e.rings.push = (...x) => { for (const r of x) window.__rc.push(r.color); return push0(...x); };
      e.spawnCreature('siren', 0, 0.50, 0, false, 0); const s = e.creatures[e.creatures.length - 1]; s.speed = 0;
      e.spawnCreature('reefcrab', 0, 0.50, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.x = s.x + 20; c.y = s.y;
      s.hp = s.maxHp = 90000; c.maxHp = 1000; c.hp = 500; window.__s = { s, c, hp0: c.hp }; return { cd: s.abilityCd, max: c.maxHp }; }""")
    await pg.wait_for_timeout(1500)
    early = await pg.evaluate("() => window.__s.c.hp - window.__s.hp0")
    await pg.wait_for_timeout(1700)
    a = await pg.evaluate("""() => { const { s, c, hp0 } = window.__s; return { healed: c.hp - hp0, shield: c.shieldTimer,
      teal: window.__rc.includes('#2dd4bf') }; }""")
    want = max(8, round(h['max'] * 0.14))
    ck("the Siren's first pulse comes about 2.4 s after it appears", abs(h['cd'] - 2.4) < 1e-6 and early == 0, [h, early])
    ck("the Siren heals the hurt creature next to it by 14% and shields it, with a teal ring", a['healed'] == want and a['shield'] > 0 and a['teal'], [a, want])
    await pg.screenshot(path=f"{OUT}/siren_{Wd}_heal.png")
    await pg.evaluate(CLEAR)
    slows = {}
    for kind in ('reefcrab', 'tiderunner'):
      await pg.evaluate(CLEAR)
      slows[kind] = await pg.evaluate("""async (kind) => { const e = window.__eng;
        e.spawnCreature(kind, 0, 0.40, 0, false, 0); const t = e.creatures[e.creatures.length - 1]; t.hp = t.maxHp = 90000; const sp = t.speed; t.speed = 0;
        const pt = e.paths[0].pointAt(0.40); const q = { id: 'fz' + e.pads.length, kind: 'tower', x: pt.x + 60, y: pt.y - 20, s: 0, def: null }; e.pads.push(q);
        e.crystals = 700; e.placeDefender(q, 'frost'); let m = 1;
        for (let i = 0; i < 30; i++) { await new Promise(r => setTimeout(r, 100)); m = Math.min(m, t.slowMult); }
        return { speed: sp, slow: 1 - m }; }""", kind)
    t, c = slows['tiderunner'], slows['reefcrab']
    ck("the Tide Runner is the faster creature, and the Frost Tower slows it half as much", t['speed'] > 2 * c['speed'] and c['slow'] > 0 and abs(t['slow'] - 0.5 * c['slow']) < 0.03, slows)
    await pg.evaluate(CLEAR)
    intel = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(x => /intel/i.test(x.innerText || x.getAttribute('aria-label') || ''));
      if (b) b.click(); return !!b; }""")
    await pg.wait_for_timeout(600)
    body = await pg.evaluate("() => document.body.innerText")
    ck("Intel shows the Siren and the Tide Runner", intel and 'Siren' in body and 'Tide Runner' in body, intel)
    await pg.evaluate("() => { const b = [...document.querySelectorAll('button')].find(x => (x.innerText || '').trim() === 'Siren'); if (b) b.click(); }")
    await pg.wait_for_timeout(500)
    body = ' '.join((await pg.evaluate("() => document.body.innerText")).split())
    ck("the Siren card says its song heals and names the Tide Mortar", 'Its song heals the creatures near it' in body and 'Tide Mortar' in body)
    await pg.screenshot(path=f"{OUT}/siren_{Wd}_intel.png")
    errs = [e for e in pg._errs if 'speech' not in e.lower() and 'health' not in e.lower() and '404' not in e and 'Failed to load resource' not in e]
    ck("console: no errors beyond the known test-computer speech messages", not errs, errs[:3])
    await b.close()
  print(f"{sum(1 for _, ok in R if ok)} of {len(R)} passed")
asyncio.run(main())
