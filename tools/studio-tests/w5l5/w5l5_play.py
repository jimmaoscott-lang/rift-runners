"""S-276 to S-280 in headless Chrome: Titan Forge (W5-L5) as built. Usage: python3 -I w5l5_play.py WIDTH HEIGHT [PORT]
Checks the painting, one road from the middle, waves, start crystals, health, the Plasma Cannon, the Fire Elemental,
the Titan and its Eruption, the Final Wave, placement, the smart plan's spots, the four Rift Locks, the scout report
cards, the Battle Order, the Rift Seal, console and sideways scroll."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l5')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CARDS = '[data-testid="scout-report-card"],[data-testid="battle-order-card"]'
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, hp] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = hp || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y) }; }"""
PLACE = """(a) => { const e = window.__eng; const [type, s] = a; const t = e.paths[0].pointAt(s); let best = null;
  for (let r = 50; r < 260 && !best; r += 8) for (let g = 0; g < 6.3 && !best; g += 0.25) { const x = t.x + r * Math.cos(g), y = t.y + r * Math.sin(g); if (e.evaluateFreePlacement(x, y, type).valid) best = { x, y }; }
  if (!best) return null; const q = { id: 'q' + Math.random(), kind: 'tower', x: best.x, y: best.y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; window.__d = d; return d ? { type: d.type, x: Math.round(best.x), y: Math.round(best.y), r: Math.round(Math.hypot(best.x - t.x, best.y - t.y)) } : null; }"""
def counts(ws, final):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']:
      if g.get('finalOnly') and not final: continue
      t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
LIVE = """(a) => { const e = window.__eng; const [wave, locks] = a; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = wave; e.phase = 'build'; e.locksReady = locks; e.sealDone = true; e.startNextWave();
  const t = {}; for (const q of e.spawnQueue) t[q.type] = (t[q.type] || 0) + 1; for (const c of e.creatures) t[c.type] = (t[c.type] || 0) + 1; return { t, final: e.finalWave }; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=5, level=5, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w5l5_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W5-L5 opens as 'Titan Forge' with 7 waves", info['id'] == 'w5-l5' and info['name'] == 'Titan Forge' and info['waves'] == 7, info)
    ck("start crystals 760", info['crystals'] == 760, info['crystals'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /titan_forge/.test(n))")
    ck("its own painting is wired and loaded", 'map_w5_l5_titan_forge' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == {**WAVES['balance'], 'expert': 0.2}, info['bal'])  # S-284 (0.19 before it is built)
    ck("one road, four locks ar or er air", info['nPaths'] == 1 and info['locks'] == ['ar', 'or', 'er', 'air'], info)
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows a Plasma button", any('Plasma' in x for x in bt), [x for x in bt if 'Plasma' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.3);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), forge: f(0.5, 0.45, 'archer'), trap: f(e.paths[0].pointAt(0.55).x / 1600, e.paths[0].pointAt(0.55).y / 900, 'shocktrap'), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("a tower is refused on the road and on the forge", not pl['road']['valid'] and not pl['forge']['valid'], [pl['road'], pl['forge']])
    ck("a Shock Trap is fine on the road", pl['trap']['valid'], pl['trap'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Plasma Cannon: a blast that hurts fireproof creatures and fliers
    await pg.evaluate(CLEAR)
    d = await pg.evaluate(PLACE, ['plasma', 0.5])
    ck("a Plasma Cannon places near the road", d and d['type'] == 'plasma', d)
    await pg.evaluate(SPAWN, ['f', 'fireelemental', 0.5]); await pg.evaluate(SPAWN, ['d', 'lavadrake', 0.5])
    await pg.wait_for_timeout(350)
    await pg.screenshot(path=f"{OUT}/w5l5_shot_{Wd}.png")
    await pg.wait_for_timeout(1200)
    z = await pg.evaluate("() => ({ f: 100000 - window.__c.f.hp, d: 100000 - window.__c.d.hp })")
    ck("its blast hurts a Fire Elemental and a flying Lava Drake", z['f'] > 40 and z['d'] > 20, z)
    await pg.screenshot(path=f"{OUT}/w5l5_blast_{Wd}.png")

    # Fire Elemental: fire does nothing, frost doubles
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['f', 'fireelemental', 0.3])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.f; const hit = (t) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t }); return Math.round(h - c.hp); };
      return { fire: hit('fire'), frost: hit('frost'), plain: hit('physical') }; }""")
    ck("a Fire Elemental takes no burn, double from frost", r == {'fire': 0, 'frost': 200, 'plain': 100}, r)

    # The Titan and its Eruption
    await pg.evaluate(CLEAR)
    near = await pg.evaluate(PLACE, ['prism', 0.5]); await pg.evaluate("() => { window.__near = window.__d; }")
    far = await pg.evaluate(PLACE, ['mortar', 0.95]); await pg.evaluate("() => { window.__far = window.__d; const e = window.__eng; e.defenders = [window.__near, window.__far]; }")
    await pg.evaluate("""() => { const e = window.__eng; const t = e.paths[0].pointAt(0.5); const q = { id: 'qt', kind: 'trail', x: t.x, y: t.y, s: 0.5, def: null }; e.pads.push(q); e.placeDefender(q, 'shocktrap'); window.__trap = e.defenders[e.defenders.length - 1]; }""")
    await pg.evaluate(SPAWN, ['t', 'ashtitan', 0.5, 4600])
    await pg.evaluate("() => { window.__c.t.hp = 4600 * 0.65; }")
    await pg.wait_for_function("() => window.__eng.creatures.some(c => c.type === 'fireelemental')", timeout=8000)
    r = await pg.evaluate("() => { const e = window.__eng; return { el: e.creatures.filter(c => c.type === 'fireelemental').length, near: window.__near.frozenTimer || 0, far: window.__far.frozenTimer || 0, trap: window.__trap.frozenTimer || 0 }; }")
    ck("under two thirds: 2 Fire Elementals, the close tower freezes 2 seconds", r['el'] == 2 and 0.8 < r['near'] <= 2, r)
    ck("the far tower and the trap keep working", r['far'] == 0 and r['trap'] == 0, r)
    await pg.screenshot(path=f"{OUT}/w5l5_eruption_{Wd}.png")
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; window.__c.t.hp = 4600 * 0.3; }")
    # A stunned Titan holds its slam until the stun ends (the Shock Trap under it), so wait for the slam, not a fixed time
    await pg.wait_for_function("() => window.__eng.creatures.filter(c => c.type === 'fireelemental').length >= 4", timeout=8000)
    n = await pg.evaluate("() => window.__eng.creatures.filter(c => c.type === 'fireelemental').length")
    await pg.wait_for_timeout(1200)
    n2 = await pg.evaluate("() => window.__eng.creatures.filter(c => c.type === 'fireelemental').length")
    ck("under one third: 2 more, then no more", n == 4 and n2 == 4, [n, n2])

    live = await pg.evaluate(LIVE, [0, False]); want = counts(WAVES['waves'], False)
    ck("Wave 1 spawns what the Lab file says", live['t'] == want[0], [live, want[0]])
    live = await pg.evaluate(LIVE, [6, False])
    ck("Wave 7 without full locks has no Titan", live['t'] == want[6] and not live['final'], live)
    live = await pg.evaluate(LIVE, [6, True])
    ck("Wave 7 with full locks is the Final Wave with the Titan", live['t'] == counts(WAVES['waves'], True)[6] and live['final'], live)
    await pg.wait_for_timeout(1500)
    await pg.screenshot(path=f"{OUT}/w5l5_final_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()

    # The cards
    pg = await W.open_level(b, Wd, Ht, world=5, level=5, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; e.crystals = 760; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 3", await card.count() == 1)
    await pg.screenshot(path=f"{OUT}/w5l5_scout_{Wd}.png")
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      await pg.click('[data-testid="scout-report-choice-beast"]'); await pg.wait_for_timeout(3800)
      ck("the card closes after the answer", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 3; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    ck("a Battle Order opens before Wave 4", await pg.locator('[data-testid="battle-order-card"]').count() == 1)
    await pg.screenshot(path=f"{OUT}/w5l5_order_{Wd}.png")
    await pg.context.close()

    pg = await W.open_level(b, Wd, Ht, world=5, level=5, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.locksReady = true; e.wave = 6; e.phase = 'between'; e.emitSnapshot(); }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    # orders owed from the earlier gaps come first in a battle that jumps to Wave 6: answer them
    for _ in range(3):
      order = pg.locator('[data-testid="battle-order-card"]')
      if not await order.count(): break
      await pg.click('[data-testid="battle-order-ready"]'); await pg.wait_for_timeout(300)
      for i in range(3):
        ch = pg.locator('[data-testid^="battle-order-choice-"]')
        if not await ch.count(): break
        try: await ch.nth(i).click(timeout=1000)
        except Exception: break
        await pg.wait_for_timeout(600)
        gi = pg.locator('[data-testid="battle-order-got-it"]')
        if await gi.count(): await gi.click(); break
      await pg.wait_for_timeout(3800)
    txt = await card.inner_text() if await card.count() else ''
    ck("with full locks the Wave 7 report names the forge lord", 'forge lord will rise first' in txt.replace('\n', ' '), txt[:300])
    await pg.screenshot(path=f"{OUT}/w5l5_scout7_{Wd}.png")
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      await pg.click('[data-testid="scout-report-choice-lord"]'); await pg.wait_for_timeout(3800)
    await pg.wait_for_timeout(1200)
    seal = pg.locator('[data-testid="rift-seal-open"]')
    for _ in range(20):
      if await seal.count(): break
      await pg.wait_for_timeout(400)
    ck("the Rift Seal is offered before the Final Wave", await seal.count() == 1)
    if await seal.count():
      await seal.click(); await pg.wait_for_timeout(1500)
      sc = pg.locator('[data-testid="rift-seal-screen"]')
      t = (await sc.inner_text()).replace('\n', ' ') if await sc.count() else ''
      ck("the Seal is 'The Forge Went Dark'", 'The Forge Went Dark' in t and 'forge went dark' in t.lower(), t[:300])
      await pg.screenshot(path=f"{OUT}/w5l5_story_{Wd}.png")
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
