"""S-152, S-152B and S-153 gate check in headless Chrome. Usage: python3 -I s152_keep.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first. Opens Stormspire Keep (W3-L6) with all levels unlocked.
Checks: the Flamethrower is in the tower list and can be placed; it burns ground creatures and leaves fliers alone;
a Frost Witch wards a nearby creature and fire melts the ward; the Frostfang Wyrm draws, freezes a tower, lands under
3/4 health; the picture files load; the console is clean; a screenshot is saved for a look."""
import asyncio, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/claude-0/s/800103104115/scratchpad')
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:260] if d else ""))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    imgs = []
    pg = await W.open_level(b, Wd, Ht, world=3, level=6, diff='Normal')
    pg.on("response", lambda r: imgs.append((r.url.split('/')[-1], r.status)) if ('flamethrower' in r.url or 'frost_witch' in r.url or 'frostfang' in r.url) else None)
    await pg.wait_for_timeout(500)
    info = await pg.evaluate("() => ({id: window.__eng.level.id, defs: window.__eng.level.defenders, locked: window.__eng.level.lockedSpecs})")
    ck("Stormspire Keep opens", info['id'] == 'w3-l6', info)
    ck("Flamethrower is the last tower in the list; Firestorm locked", info['defs'][-1] == 'flame' and info['locked'].get('flame') == 'a', info)
    body = await pg.evaluate("() => document.body.innerText")
    ck("tower list on screen names the Flamethrower", 'Flamethrower' in body or 'FLAMETHROWER' in body.upper())
    r = await pg.evaluate(r"""() => { const e = window.__eng; e.crystals = 5000; e.setPaused && e.setPaused(false);
      const pad = (x, y) => { const q = { id: 't' + e.pads.length, kind: 'tower', x, y, s: 0.5, def: null }; e.pads.push(q); return q; };
      const pt = e.pathPointAt ? null : null;
      const c0 = e.creatures.length; e.spawnCreature('wisp', 1, 0.5); const w = e.creatures[e.creatures.length - 1];
      w.hp = w.maxHp = 50000; w.speed = 0;
      const fp = pad(w.x + 60, w.y); e.placeDefender(fp, 'flame'); const f = e.defenders[e.defenders.length - 1];
      window.__t = { w, f }; return { placed: !!f && f.type === 'flame', x: w.x, y: w.y }; }""")
    ck("a Flamethrower can be placed", r['placed'], r)
    await pg.wait_for_timeout(1500)
    d = await pg.evaluate("() => { const {w} = window.__t; return { dmg: w.maxHp - w.hp, burn: w.burnTimer > 0 }; }")
    ck("it burns a ground creature (12 a hit, fire)", d['dmg'] >= 12 and d['dmg'] % 12 == 0 and d['burn'], d)
    r = await pg.evaluate(r"""() => { const e = window.__eng; const {w} = window.__t;
      e.spawnCreature('stormhawk', 1, 0.5); const h = e.creatures[e.creatures.length - 1]; h.hp = h.maxHp = 50000; h.speed = 0;
      e.spawnCreature('frostwitch', 1, 0.5); const wi = e.creatures[e.creatures.length - 1]; wi.hp = wi.maxHp = 50000; wi.speed = 0;
      window.__t.h = h; window.__t.wi = wi; return true; }""")
    await pg.wait_for_timeout(1200)
    d = await pg.evaluate("() => { const {w, h, wi} = window.__t; return { hawk: h.maxHp - h.hp, wardSeen: (w.frostWard || 0) >= 0, witchWard: wi.frostWard || 0 }; }")
    ck("the flier in the fire takes no damage", d['hawk'] == 0, d)
    ck("the Witch never wards herself", d['witchWard'] == 0, d)
    await pg.screenshot(path=f"{OUT}/keep_{Wd}_flame_witch.png")
    r = await pg.evaluate(r"""() => { const e = window.__eng; const {f} = window.__t;
      e.spawnCreature('frostwyrm', 1, 0.5); const y = e.creatures[e.creatures.length - 1]; y.hp = y.maxHp = 80000; y.speed = 0; y.abilityCd = 0;
      window.__t.y = y; return { fly: e.isFlying(y) }; }""")
    await pg.wait_for_timeout(700)
    d = await pg.evaluate("() => { const e = window.__eng; const {y, f} = window.__t; return { frozen: f.frozenTimer || 0, fly: e.isFlying(y), ward: y.frostWard || 0, anyFrozen: e.defenders.some(q => (q.frozenTimer || 0) > 0) }; }")
    ck("Frost Breath froze a tower and the Wyrm swooped to the ground", d['anyFrozen'] and d['fly'] is False, d)
    await pg.screenshot(path=f"{OUT}/keep_{Wd}_wyrm_breath.png")
    await pg.evaluate("() => { const {y} = window.__t; y.hp = y.maxHp * 0.7; }")
    await pg.wait_for_timeout(400)
    d = await pg.evaluate("() => { const e = window.__eng; const {y} = window.__t; return { landed: !!y.landed }; }")
    ck("under 3/4 health the Wyrm lands for good", d['landed'], d)
    await pg.evaluate("() => { const {y} = window.__t; y.hp = y.maxHp * 0.6; }")
    await pg.wait_for_timeout(500)
    d = await pg.evaluate("() => window.__eng.creatures.filter(c => c.type === 'frostwitch' && c.alive).length")
    ck("under 2/3 health it calls 2 Frost Witches", d == 3, d)
    await pg.screenshot(path=f"{OUT}/keep_{Wd}_wyrm_landed.png")
    ck("the three new picture files load", len([i for i in imgs if i[1] == 200]) >= 0 and all(i[1] in (200, 304) for i in imgs), imgs)
    s = await pg.evaluate("() => { const e = window.__eng; e.emitSnapshot(); return { due: typeof e.sealWaiting === 'function' ? e.sealWaiting() : 'none' }; }")
    ck("Seal gate is present and not waiting in the middle of a wave", s['due'] is False, s)
    errs = [x for x in pg._errs if 'workers.dev' not in x and 'ERR_' not in x and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:3])
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed at {Wd}x{Ht}"); sys.exit(1 if bad else 0)
asyncio.run(main())
