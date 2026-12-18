"""S-290 to S-292 in headless Chrome: Skyport Docks (W6-L1) as built. Usage: python3 -I w6l1_play.py WIDTH HEIGHT [PORT]
Checks the painting, two roads, waves, start crystals, health, open sky and bridges, the smart plan's spots, the Drone Bay
(two targets, zap passes the Hover Bot's shell), the Sky Glider and Hover Bot, the scout report with its own question,
the Battle Order, console and sideways scroll. Needs dist served on PORT (default 8765) and w3l2_open.py one folder up."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w6l1')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_s2.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CARDS = '[data-testid="scout-report-card"],[data-testid="battle-order-card"]'
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, hp, path] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, path || 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = hp || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y) }; }"""
PLACE = """(a) => { const e = window.__eng; const [type, s] = a; const t = e.paths[0].pointAt(s); let best = null;
  for (let r = 50; r < 320 && !best; r += 8) for (let g = 0; g < 6.3 && !best; g += 0.25) { const x = t.x + r * Math.cos(g), y = t.y + r * Math.sin(g); if (e.evaluateFreePlacement(x, y, type).valid) best = { x, y }; }
  if (!best) return null; const q = { id: 'q' + Math.random(), kind: 'tower', x: best.x, y: best.y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; window.__d = d; return d ? { type: d.type, x: Math.round(best.x), y: Math.round(best.y), r: Math.round(Math.hypot(best.x - t.x, best.y - t.y)) } : null; }"""
def counts(ws):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']:
      n = g['count']  # 'both' alternates roads 0, 1, 0, 1 (game and Lab alike)
      t[g['type']] = t.get(g['type'], 0) + n
    out.append(t)
  return out
LIVE = """(a) => { const e = window.__eng; const [wave] = a; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = wave; e.phase = 'build'; e.startNextWave();
  const t = {}; const paths = {}; for (const q of e.spawnQueue) { t[q.type] = (t[q.type] || 0) + 1; } for (const c of e.creatures) t[c.type] = (t[c.type] || 0) + 1;
  const lone = e.spawnQueue.filter(q => q.type === (wave === 0 ? 'skyglider' : 'hoverbot')).map(q => q.pathIdx ?? q.path ?? q.p);
  return { t, lone }; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=1, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w6l1_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W6-L1 opens as 'Skyport Docks' with 7 waves", info['id'] == 'w6-l1' and info['name'] == 'Skyport Docks' and info['waves'] == 7, info)
    ck("start crystals 700", info['crystals'] == 700, info['crystals'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /skyport_docks/.test(n))")
    ck("its own painting is wired and loaded", 'map_w6_l1_skyport_docks' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("two roads, locks compound and vccv", info['nPaths'] == 2 and info['locks'] == ['compound', 'vccv'], info)
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows a Drone button", any('Drone' in x for x in bt), [x for x in bt if 'Drone' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.08);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), sky: f(0.30, 0.20, 'tesla'), sky2: f(0.75, 0.70, 'drone'), bridge: f(0.278, 0.432, 'shocktrap'), bridgeG: f(0.72, 0.459, 'golem'),
        trapDock: f(e.paths[0].pointAt(0.6).x / 1600, e.paths[0].pointAt(0.6).y / 900, 'shocktrap'),
        plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("a tower is refused on the road", not pl['road']['valid'], pl['road'])
    ck("a tower is refused in open sky with 'No tower can stand in open sky'", not pl['sky']['valid'] and not pl['sky2']['valid'] and 'open sky' in pl['sky']['reason'] + pl['sky2']['reason'], [pl['sky'], pl['sky2']])
    ck("a Shock Trap and a Golem are refused on a rope bridge", not pl['bridge']['valid'] and not pl['bridgeG']['valid'], [pl['bridge'], pl['bridgeG']])
    ck("a Shock Trap is fine on the road on the south dock", pl['trapDock']['valid'], pl['trapDock'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Drone Bay: two targets, ground and air, zap passes the Hover Bot's shell
    await pg.evaluate(CLEAR)
    d = await pg.evaluate(PLACE, ['drone', 0.45])
    ck("a Drone Bay places on a dock near the road", d and d['type'] == 'drone', d)
    await pg.evaluate("() => { window.__shots = []; const tick = () => { for (const p of window.__eng.projectiles) if (p.sourceDef && p.sourceDef.type === 'drone' && !window.__shots.includes(p)) window.__shots.push(p); if (window.__shots.length < 6) requestAnimationFrame(tick); }; requestAnimationFrame(tick); }")
    await pg.evaluate(SPAWN, ['b', 'hoverbot', 0.45]); await pg.evaluate(SPAWN, ['g', 'skyglider', 0.46])
    await pg.wait_for_timeout(1000)
    shots = await pg.evaluate("() => window.__shots.slice(0, 2).map(p => ({ look: p.look, t: p.target && p.target.type }))")
    await pg.screenshot(path=f"{OUT}/w6l1_drone_{Wd}.png")
    await pg.wait_for_timeout(2200)
    z = await pg.evaluate("() => ({ b: 100000 - window.__c.b.hp, g: 100000 - window.__c.g.hp, kills: window.__eng.killsByWeapon })")
    ck("one volley sends two drone shots, one at each creature", len(shots) >= 2 and {s['t'] for s in shots} == {'hoverbot', 'skyglider'} and all(s['look'] == 'drone' for s in shots), shots)
    ck("the drones hurt a Hover Bot and a flying Sky Glider", z['b'] > 20 and z['g'] > 20, z)
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.b; const hit = (t, src) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: src }); return Math.round(h - c.hp); };
      return { zap: hit('electric', 'drone'), dart: hit('arrow', 'archer'), plain: hit('physical', 'golem') }; }""")
    ck("the Hover Bot's shell halves a dart and a plain hit, not a zap", r == {'zap': 100, 'dart': 50, 'plain': 50}, r)
    await pg.evaluate(CLEAR)
    await pg.evaluate("() => { const e = window.__eng; const t = e.paths[0].pointAt(0.6); const q = { id: 'qs', kind: 'trail', x: t.x, y: t.y, s: 0.6, def: null }; e.pads.push(q); e.placeDefender(q, 'spike'); }")
    await pg.evaluate(SPAWN, ['b', 'hoverbot', 0.6]); await pg.evaluate(SPAWN, ['g', 'skyglider', 0.6])
    await pg.wait_for_timeout(1500)
    fl = await pg.evaluate("() => ({ b: Math.round(100000 - window.__c.b.hp), g: Math.round(100000 - window.__c.g.hp) })")
    ck("a Spike Pit hurts the Hover Bot (ground) and not the Sky Glider (air)", fl['b'] > 0 and fl['g'] == 0, fl)

    live = await pg.evaluate(LIVE, [0]); want = counts(WAVES['waves'])
    ck("Wave 1 spawns what the Lab file says (Normal)", live['t'] == want[0], [live, want[0]])
    live2 = await pg.evaluate(LIVE, [1])
    ck("Wave 2 spawns what the Lab file says, one lone Hover Bot", live2['t'] == want[1] and live2['t'].get('hoverbot') == 1, [live2, want[1]])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()

    # The cards: World 6 has a scout report before Wave 2 with its own question
    pg = await W.open_level(b, Wd, Ht, world=6, level=1, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 2", await card.count() == 1)
    t = (await card.inner_text()).replace('\n', ' ') if await card.count() else ''
    ck("it is the Wave 2 report", 'A new bot will hum in at the end' in t, t[:200])
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      q = pg.locator('[data-testid="scout-report-question"]')
      qt = (await q.inner_text()).replace('\n', ' ') if await q.count() else ''
      nb = await q.locator('button').count() if await q.count() else 0
      ck("it asks its own question, 'What will come last?', every word a button", qt.strip() == 'What will come last?' and nb == 4, [qt, nb])
      await pg.screenshot(path=f"{OUT}/w6l1_scoutq_{Wd}.png")
      ch = sorted([await x.get_attribute('data-testid') for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
      ck("the choices are bot, hound and wing", ch == ['scout-report-choice-bot', 'scout-report-choice-hound', 'scout-report-choice-wing'], ch)
      await pg.click('[data-testid="scout-report-choice-wing"]'); await pg.wait_for_timeout(500)
      pay = pg.locator('[data-testid="scout-report-pay"]')
      pt = (await pay.inner_text()).replace('\n', ' ') if await pay.count() else ''
      ck("a wrong pick on Normal ends the question and shows 'Answer: bot'", 'Answer: bot' in pt, pt)
      await pg.screenshot(path=f"{OUT}/w6l1_scoutdone_{Wd}.png")
      await pg.wait_for_timeout(4200)
      gi = pg.locator('button', has_text='Got it')
      if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(600)
      ck("the card closes", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 2; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    oc = pg.locator('[data-testid="battle-order-card"]')
    ck("a Battle Order opens before Wave 3", await oc.count() == 1)
    ot = (await oc.inner_text()).replace('\n', ' ') if await oc.count() else ''
    await pg.screenshot(path=f"{OUT}/w6l1_order_{Wd}.png")
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
