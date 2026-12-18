"""S-284 in headless Chrome: the trap retune in the real game. Ember Hounds leap every road trap; the Shock Trap's new
damage; road trap power 0.5 for Spike Pit and Poison Fog on Charger Ridge and Titan Forge, 1 everywhere else; the Eel
Strike on The Leviathan Deep is unchanged. Usage: python3 -I s284_traps.py WIDTH HEIGHT"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
OUT = '/home/claude/tests/shots'; R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d != "" else ""), flush=True)
# One trap at the middle of road 1 and two creatures standing on it (huge health, speed 0). Returns health lost per
# game second by each, measured on the engine's own clock.
MEASURE = """async ([trap, a, b]) => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999;
  const t = e.paths[0].pointAt(0.5); const q = { id: 'qt' + Math.random(), kind: 'trail', x: t.x, y: t.y, s: 0.5, def: null }; e.pads.push(q); e.placeDefender(q, trap);
  const add = (type) => { e.spawnCreature(type, 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.maxHp = c.hp = 100000; c.speed = 0; c.armor = 0; return c; };
  const ca = add(a), cb = add(b); await new Promise(r => setTimeout(r, 300));
  const h0 = [ca.hp, cb.hp], t0 = performance.now(); let frozen = 0;
  for (let i = 0; i < 20; i++) { await new Promise(r => setTimeout(r, 100)); if (ca.freezeTimer > 0) frozen++; }
  const dt = (performance.now() - t0) / 1000 * (e.speedMult || e.gameSpeed || 1);
  return { a: +((h0[0] - ca.hp) / dt).toFixed(2), b: +((h0[1] - cb.hp) / dt).toFixed(2), aFrozen: frozen, placed: e.defenders.length }; }"""
async def level(b, world, lvl):
    pg = await W.open_level(b, Wd, Ht, world=world, level=lvl, diff='Normal'); await pg.wait_for_timeout(6000); return pg
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await level(b, 5, 4)
    lv = await pg.evaluate("() => ({ bal: window.__eng.level.balance, tp: window.__eng.level.trapPower })")
    ck("Charger Ridge health 0.06, 0.09, 0.12, 0.14", lv['bal'] == {'easy': 0.06, 'normal': 0.09, 'hard': 0.12, 'expert': 0.14}, lv['bal'])
    ck("Charger Ridge trap power: Spike Pit 0.5, Poison Fog 0.5", lv['tp'] == {'spike': 0.5, 'fog': 0.5}, lv['tp'])
    s = await pg.evaluate(MEASURE, ['shocktrap', 'emberhound', 'cinderswarm'])
    ck("Shock Trap: the hound leaps it (no damage, no stun)", s['a'] == 0 and s['aFrozen'] == 0, s)
    ck("Shock Trap level 1 hurts a plain creature about 8 a second", 5 < s['b'] < 11, s)
    f4 = await pg.evaluate(MEASURE, ['fog', 'emberhound', 'cinderswarm'])
    ck("Poison Fog: the hound leaps it", f4['a'] == 0, f4)
    ck("Poison Fog level 1 at half power, about 12 a second", 8 < f4['b'] < 16, f4)
    k4 = await pg.evaluate(MEASURE, ['spike', 'emberhound', 'cinderswarm'])
    ck("Spike Pit: the hound leaps it", k4['a'] == 0, k4)
    ck("Spike Pit level 1 at half power, about 4 a second", 2.5 < k4['b'] < 5.5, k4)
    await pg.screenshot(path=f"{OUT}/s284_w5l4_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean on Charger Ridge", not errs, errs[:4]); await pg.close()
    pg = await level(b, 5, 5)
    lv = await pg.evaluate("() => ({ bal: window.__eng.level.balance, tp: window.__eng.level.trapPower })")
    ck("Titan Forge health 0.11, 0.23, 0.19, 0.2", lv['bal'] == {'easy': 0.11, 'normal': 0.23, 'hard': 0.19, 'expert': 0.2}, lv['bal'])
    ck("Titan Forge trap power 0.5 and 0.5", lv['tp'] == {'spike': 0.5, 'fog': 0.5}, lv['tp'])
    f5 = await pg.evaluate(MEASURE, ['fog', 'emberhound', 'cinderswarm'])
    ck("Titan Forge: fog leaped by the hound, half power on a plain creature", f5['a'] == 0 and 8 < f5['b'] < 16, f5); await pg.close()
    pg = await level(b, 5, 3)
    f3 = await pg.evaluate(MEASURE, ['fog', 'cinderswarm', 'cinderswarm'])
    k3 = await pg.evaluate(MEASURE, ['spike', 'cinderswarm', 'cinderswarm'])
    ck("Obsidian Hall (closed level): fog at full power, about 24 a second", 18 < f3['b'] < 30, f3)
    ck("Obsidian Hall: Spike Pit at full power, about 8 a second", 6 < k3['b'] < 10.5, k3); await pg.close()
    pg = await level(b, 4, 5)
    e1 = await pg.evaluate(MEASURE, ['fog', 'eelstrike', 'eelstrike'])
    e2 = await pg.evaluate(MEASURE, ['spike', 'eelstrike', 'eelstrike'])
    ck("The Leviathan Deep: the Eel Strike is still hurt by fog (unchanged)", 18 < e1['a'] < 30, e1)
    ck("The Leviathan Deep: the Eel Strike still leaps a Spike Pit", e2['a'] == 0, e2)
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:4])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
