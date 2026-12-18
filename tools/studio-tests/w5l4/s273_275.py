"""S-273 to S-275 in headless Chrome: Expert health, a charging Rock Charger zapped while the trap waits, and the stun
looks (sparks for the Shock Trap, ice for Time Freeze). Usage: python3 -I s273_275.py WIDTH HEIGHT"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
OUT = '/home/claude/tests/shots'; R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d != "" else ""), flush=True)
SETUP = """() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999;
  const t = e.paths[0].pointAt(0.5); const q = { id: 'qt' + Math.random(), kind: 'trail', x: t.x, y: t.y, s: 0.5, def: null }; e.pads.push(q); e.placeDefender(q, 'shocktrap'); window.__trap = e.defenders[0];
  window.__add = (type) => { e.spawnCreature(type, 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.maxHp = c.hp = 100000; c.speed = 0; return c; };
  window.__a = window.__add('cinderswarm'); return !!window.__trap; }"""
ST = "(k) => { const c = window[k]; return { f: +c.freezeTimer.toFixed(2), charge: c.chargeT || 0, shock: !!c.shockStunned, cd: +(window.__trap.zapCd || 0).toFixed(2) }; }"
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=5, level=4, diff='Normal')
    await pg.wait_for_timeout(6000)
    bal = await pg.evaluate("() => window.__eng.level.balance.expert"); ck("Expert health is 0.14 (S-284)", bal == 0.14, bal)
    ck("trap placed", await pg.evaluate(SETUP))
    await pg.wait_for_timeout(350)
    hound = await pg.evaluate(ST, '__a'); ck("the trap's zap goes to the first creature in (shock stun)", hound['f'] > 0 and hound['shock'] and hound['cd'] > 3, hound)
    await pg.evaluate("() => { const c = window.__add('rockcharger'); c.chargeT = 2; window.__r = c; }")
    await pg.wait_for_timeout(120)
    r = await pg.evaluate(ST, '__r'); ck("a charging Rock Charger is zapped while the trap waits", r['f'] > 0 and r['shock'] and r['charge'] == 0, r)
    ck("the trap's wait was not reset", 2.5 < r['cd'] < 3.95, r['cd'])
    await pg.screenshot(path=f"{OUT}/s275_sparks_{Wd}.png")
    await pg.evaluate("() => { const c = window.__add('rockcharger'); window.__w = c; }")
    await pg.wait_for_timeout(150)
    w = await pg.evaluate(ST, '__w'); ck("a walking charger still waits for the next zap", w['f'] == 0, w)
    await pg.wait_for_timeout(1500)
    r2 = await pg.evaluate(ST, '__r'); ck("the shock flag clears when the stun ends", r2['f'] == 0 and not r2['shock'], r2)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; for (const c of e.creatures) { c.freezeTimer = 3; c.shockStunned = false; } }")
    await pg.wait_for_timeout(200)
    await pg.screenshot(path=f"{OUT}/s275_ice_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:4])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
