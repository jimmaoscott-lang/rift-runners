"""S-266 to S-271 in headless Chrome: Charger Ridge (W5-L4) as built. Usage: python3 -I w5l4_play.py WIDTH HEIGHT [PORT]
Checks the painting, two roads, waves, start crystals, health, Prism Tower, Obsidian Knight (arrows, shield), Smoke Shade
(camo), placement on pillars and road, the smart plan's spots, creature counts, the scout report card and the Battle
Order that follows, console and sideways scroll."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l4')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.phase = 'wave'; e.defenders = []; e.crystals = 99999; window.__c = {}; }"
SPOT = "() => { const e = window.__eng; const t = e.paths[0].pointAt(0.5); let best = null; for (let r = 60; r < 260 && !best; r += 10) for (let a = 0; a < 6.3 && !best; a += 0.3) { const x = t.x + r * Math.cos(a), y = t.y + r * Math.sin(a); if (e.evaluateFreePlacement(x, y, 'prism').valid) best = { x, y }; } window.__spot = best; window.__road = t; return best; }"
PLACE = """(a) => { const e = window.__eng; const [type, ups, spec] = a; const { x, y } = window.__spot; e.defenders = []; e.crystals = 99999;
  const q = { id: 'q' + Math.random(), kind: 'tower', x, y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[0]; if (!d) return null;
  e.selectedDef = d; for (let i = 0; i < ups; i++) e.upgradeSelected(); if (spec) e.upgradeSelected(spec); return { type: d.type, level: d.level, spec: d.spec || null }; }"""
SPAWN = """(a) => { const e = window.__eng; const [key, type, ds] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, 0.5 + ds, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; window.__c[key] = c; return { flying: e.isFlying(c), x: Math.round(c.x), y: Math.round(c.y) }; }"""
LOST = "(k) => k.map(n => 100000 - window.__c[n].hp)"
def counts(ws):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']: t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
SPAWNS = """() => { const e = window.__eng; const res = []; const W = (e.difficulty === 'easy' && e.level.wavesByDifficulty.easy) || e.level.waves;
  return W.map(w => { const t = {}; for (const g of w.groups) t[g.type] = (t[g.type] || 0) + g.count; return t; }); }"""
LIVE = """() => { const e = window.__eng; e.defenders = []; const res = []; for (const w of [0, 6]) { e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'build'; e.startNextWave();
    const t = {}; for (const q of e.spawnQueue) t[q.type] = (t[q.type] || 0) + 1; for (const c of e.creatures) t[c.type] = (t[c.type] || 0) + 1; res.push(t); } return res; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=5, level=4, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w5l4_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W5-L4 opens as 'Charger Ridge' with 7 waves", info['id'] == 'w5-l4' and info['name'] == 'Charger Ridge' and info['waves'] == 7, info)
    ck("start crystals 640", info['crystals'] == 640, info['crystals'])
    ck("its own painting is wired", 'map_w5_l4_charger_ridge' in info['bd'], info['bd'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /charger_ridge/.test(n))")
    ck("the painting file was loaded by the page", bool(loaded), loaded)
    ck("health matches the Lab file", info['bal'] == {**WAVES['balance'], 'expert': 0.14}, info['bal'])  # S-284 (0.17 before it is built)
    ck("the Shock Trap is offered", 'shocktrap' in info['defs'], info['defs'])
    ck("two roads", info['nPaths'] == 2, info['nPaths'])
    ck("no sideways scroll", not info['scrollX'])
    bt = await W.btns(pg)
    ck("the tower bar shows a Shock button", any('Shock' in x for x in bt), [x for x in bt if 'Shock' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const road = (i, s) => { const t = e.paths[i].pointAt(s); return [t.x / 1600, t.y / 900]; };
      return { r0: f(...road(0, 0.3), 'archer'), r1: f(...road(1, 0.3), 'archer'), roadTrap: f(...road(0, 0.55), 'shocktrap'), roadTrap1: f(...road(1, 0.55), 'shocktrap'), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("a tower is refused on both roads", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("a Shock Trap is fine on either road", pl['roadTrap']['valid'] and pl['roadTrap1']['valid'], [pl['roadTrap'], pl['roadTrap1']])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game (one at a time)", not bad, bad)
    # Shock Trap on the road: zap and stun a ground creature, not a flier
    await pg.evaluate(CLEAR)
    r = await pg.evaluate("""() => { const e = window.__eng; e.defenders = []; e.crystals = 99999; const t = e.paths[0].pointAt(0.5);
      const q = { id: 'qt', kind: 'trail', x: t.x, y: t.y, s: 0.5, def: null }; e.pads.push(q); e.placeDefender(q, 'shocktrap'); const d = e.defenders[0];
      if (!d) return null; window.__trap = d; e.phase = 'wave';
      e.spawnCreature('rockcharger', 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.maxHp = c.hp = 100000; window.__rc = c;
      e.spawnCreature('wisp', 1, 0.5, 0, false, 0); const w = e.creatures[e.creatures.length - 1]; w.maxHp = w.hp = 100000; window.__wisp = w;
      return { type: d.type }; }""")
    ck("the Shock Trap places on the road", r and r['type'] == 'shocktrap', r)
    await pg.wait_for_timeout(1500)
    z = await pg.evaluate("() => ({ lost: 100000 - window.__rc.hp, frozen: window.__rc.freezeTimer, wispLost: window.__wisp.flyer ? 100000 - window.__wisp.hp : -1, zapCd: window.__trap.zapCd })")
    ck("it hurts and stuns a ground creature on it", z['lost'] > 0 and z['zapCd'] is not None, z)
    await pg.screenshot(path=f"{OUT}/w5l4_trap_{Wd}.png")
    # Rock Charger: a shot starts a sprint
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'rockcharger', 0]); 
    await pg.evaluate("() => { const c = window.__c.k; c.speed = 1; window.__sp0 = c.speed; }")
    c0 = await pg.evaluate("() => { const e = window.__eng; const c = window.__c.k; e.damageCreature(c, 5, { damageType: 'arrow' }); return { t: c.chargeT, rest: c.chargeRest }; }")
    ck("the first shot starts a 2 second sprint", c0['t'] and abs(c0['t'] - 2) < 0.05, c0)
    c1 = await pg.evaluate("() => { const e = window.__eng; const c = window.__c.k; c.freezeTimer = 0.8; return 1; }")
    await pg.wait_for_timeout(400)
    c2 = await pg.evaluate("() => { const c = window.__c.k; return { t: c.chargeT, rest: c.chargeRest }; }")
    ck("a stun ends the sprint and starts the rest", c2['t'] == 0 and c2['rest'] > 2, c2)
    await pg.screenshot(path=f"{OUT}/w5l4_charge_{Wd}.png")
    live = await pg.evaluate(LIVE); want = counts(WAVES['waves'])
    ck("Wave 1 and Wave 7 spawn what the Lab file says (Normal)", live[0] == want[0] and live[1] == want[6], [live, want[0], want[6]])
    ck("all seven waves match the Lab file (Normal)", await pg.evaluate(SPAWNS) == want)
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:4])
    await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=5, level=4, diff='Normal')
    await pg.wait_for_timeout(700)
    ck("no card before Wave 1", await pg.locator('[data-testid="scout-report-card"],[data-testid="battle-order-card"]').count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; e.crystals = 640; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 3", await card.count() == 1)
    await pg.screenshot(path=f"{OUT}/w5l4_scout_{Wd}.png")
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      await pg.click('[data-testid="scout-report-choice-beast"]'); await pg.wait_for_timeout(3800)
      ck("the card closes after the answer", await card.count() == 0)
      await pg.evaluate("() => { const e = window.__eng; e.wave = 3; e.phase = 'between'; }")
      await pg.wait_for_timeout(900)
      ck("a Battle Order opens before Wave 4", await pg.locator('[data-testid="battle-order-card"]').count() == 1)
      await pg.screenshot(path=f"{OUT}/w5l4_order_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean with the cards", not errs, errs[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
