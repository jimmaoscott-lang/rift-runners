"""S-330 to S-332 (with S-326 and S-327) in headless Chrome: Storm Gantry (W6-L4) as built. Usage:
python3 -I w6l4_play.py WIDTH HEIGHT [PORT]. Checks the painting, two roads, waves, start crystals, health, open sky and
the storm rod, the smart plan's spots, the Missile Silo (whole-map reach, a blast, it hits fliers), the Airship (metal
coat, 3 Jet Troopers drop out when it falls), the Hornet Drone (jams the closest tower beside the road for 2 seconds,
never a road trap; the tower shows the word Jam), the scout report card (Hide, Look back, pay), the Battle Order, console
and sideways scroll. Needs dist served on PORT (default 8765) and w3l2_open.py one folder up."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l4_shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w6l4')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
MAP = json.load(open(os.path.join(PP, 'map_traced.json')))
def centroid(p): return [sum(x for x, _ in p['points']) / len(p['points']), sum(y for _, y in p['points']) / len(p['points'])]
HOLES = [centroid(p) for p in MAP['noBuildPolys'] if 'open sky' in p['label']]
BEACON = [centroid(p) for p in MAP['noBuildPolys'] if p['label'] == 'Storm rod'][0]
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CARDS = '[data-testid="scout-report-card"],[data-testid="battle-order-card"]'
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, hp, path] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, path || 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = hp || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y), s: c.s }; }"""
TOWER = """(a) => { const e = window.__eng; const [type, key, dx, dy] = a; const c = window.__c[key]; const q = { id: 't' + Math.random(), kind: 'tower', x: c.x + dx, y: c.y + dy, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = 0; return d.type; }"""
def counts(ws):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']: t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
LIVE = """(a) => { const e = window.__eng; const [wave, lone] = a; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = wave; e.phase = 'build'; e.startNextWave();
  const t = {}; for (const q of e.spawnQueue) t[q.type] = (t[q.type] || 0) + 1; for (const c of e.creatures) t[c.type] = (t[c.type] || 0) + 1;
  return { t, lone: e.spawnQueue.filter(q => q.type === lone).length + e.creatures.filter(c => c.type === lone).length }; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w6l4_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth, camp: [Math.round(e.campPos.x), Math.round(e.campPos.y)] }; }""")
    ck("W6-L4 opens as 'Storm Gantry' with 7 waves", info['id'] == 'w6-l4' and info['name'] == 'Storm Gantry' and info['waves'] == 7, info)
    ck("start crystals 700", info['crystals'] == 700, info['crystals'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /storm_gantry/.test(n))")
    ck("its own painting is wired and loaded", 'map_w6_l4_storm_gantry' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("two roads, locks multi3 and v_v; the Missile Silo is offered", info['nPaths'] == 2 and info['locks'] == ['multi3', 'v_v'] and info['defs'][-1] == 'missile', info)
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows a Missile button", any('Missile' in x for x in bt), [x for x in bt if 'Missile' in x][:3])
    pl = await pg.evaluate("""(a) => { const [plan, holes, beacon] = a; const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.08);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), holes: holes.map(([u, v]) => f(u, v, 'radar')), beacon: f(beacon[0], beacon[1], 'rocket'),
        plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", [PLAN, HOLES, BEACON])
    ck("a tower is refused on the road", not pl['road']['valid'], pl['road'])
    # The low corner (bottom left) may lie under the Rift Locks bar, so the game can answer "Keep HUD clear" there first.
    ck("a tower is refused in all three open sky corners ('No tower can stand in open sky' in the two top corners)", len(pl['holes']) == 3 and all(not x['valid'] for x in pl['holes']) and all('open sky' in x['reason'] for x in pl['holes'][:2]), pl['holes'])
    ck("a tower is refused on the storm rod", not pl['beacon']['valid'], pl['beacon'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Missile Silo: whole-map reach (30), a blast that hits a flier too
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['j', 'jettrooper', 0.5])
    await pg.evaluate(SPAWN, ['j2', 'jettrooper', 0.5])
    await pg.evaluate("() => { const a = window.__c.j, b = window.__c.j2; b.x = a.x + 20; b.y = a.y; return true; }")
    far = await pg.evaluate("() => { const e = window.__eng, c = window.__c.j; let best = null, bd = 0; for (let u = 0.05; u < 0.96; u += 0.03) for (let v = 0.06; v < 0.95; v += 0.03) { const x = u * 1600, y = v * 900, d = Math.hypot(x - c.x, y - c.y); if (d > bd && d < 30 * 26 * 0.97 && e.evaluateFreePlacement(x, y, 'missile').valid) { bd = d; best = [x, y]; } } return { best, d: Math.round(bd) }; }")
    ty = await pg.evaluate("""(a) => { const e = window.__eng; const q = { id: 'm1', kind: 'tower', x: a[0], y: a[1], s: 0, def: null }; e.pads.push(q); e.placeDefender(q, 'missile'); const d = e.defenders[e.defenders.length - 1]; d.cd = 0; return d.type; }""", far['best'])
    await pg.wait_for_timeout(1400)
    await pg.screenshot(path=f"{OUT}/w6l4_silo_{Wd}.png")
    m = await pg.evaluate("() => ({ a: Math.round(100000 - window.__c.j.hp), b: Math.round(100000 - window.__c.j2.hp) })")
    ck("a Missile Silo far across the map (more than 500 px) hits two flying jets with one blast", ty == 'missile' and far['d'] > 500 and m['a'] > 0 and m['b'] > 0, [far, m])

    # Airship: the metal coat cuts a plain hit by 30%; when it falls, 3 Jet Troopers drop out
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['s', 'airship', 0.4])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.s; c.armorShredTimer = 0; const h = c.hp; e.damageCreature(c, 100, { damageType: 'physical', source: 'golem' }); const plain = Math.round(h - c.hp);
      const before = e.creatures.filter(x => x.type === 'jettrooper').length; c.hp = 10; e.damageCreature(c, 100000, { damageType: 'physical', source: 'golem' });
      return { plain, dead: !c.alive, jets: e.creatures.filter(x => x.type === 'jettrooper' && x.alive).length - before, flying: e.isFlying(c) }; }""")
    ck("Airship: flies, a plain hit of 100 does 70, and 3 Jet Troopers drop out when it falls", r == {'plain': 70, 'dead': True, 'jets': 3, 'flying': True}, r)

    # Hornet Drone: jams the closest tower beside the road for 2 seconds, never a road trap
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['h', 'gundrone', 0.45])
    await pg.evaluate("() => { const e = window.__eng, c = window.__c.h; const q = { id: 'sp', kind: 'trap', x: c.x, y: c.y, s: c.s, def: null }; e.pads.push(q); e.placeDefender(q, 'spike'); return true; }")
    await pg.evaluate(TOWER, ['archer', 'h', 0, -60])
    await pg.evaluate(TOWER, ['rocket', 'h', 0, 200])
    await pg.wait_for_timeout(500)
    await pg.screenshot(path=f"{OUT}/w6l4_jam_{Wd}.png")
    j = await pg.evaluate("() => window.__eng.defenders.map(d => ({ t: d.type, jam: +(d.jamTimer || 0).toFixed(1) }))")
    by = {x['t']: x['jam'] for x in j}
    ck("Hornet Drone: the Archer Tower beside it is jammed, the far Rocket Launcher and the Spike Pit are not", by.get('archer', 0) > 1.0 and by.get('rocket', 1) == 0 and by.get('spike', 1) == 0, j)
    k0 = await pg.evaluate("() => { const e = window.__eng; const d = e.defenders.find(x => x.type === 'archer'); d.kills = 0; return Math.round(100000 - window.__c.h.hp); }")
    await pg.wait_for_timeout(2600)
    j2 = await pg.evaluate("() => { const d = window.__eng.defenders.find(x => x.type === 'archer'); return { jam: +(d.jamTimer || 0).toFixed(2), dmg: Math.round(100000 - window.__c.h.hp) }; }")
    ck("the jam ends after about 2 seconds and the tower fires again", j2['jam'] == 0 and j2['dmg'] > k0, [k0, j2])

    want = counts(WAVES['waves'])
    live = await pg.evaluate(LIVE, [0, 'gundrone'])
    ck("Wave 1 spawns what the Lab file says (Normal), one lone Hornet Drone", live['t'] == want[0] and live['lone'] == 1, [live, want[0]])
    live2 = await pg.evaluate(LIVE, [1, 'airship'])
    ck("Wave 2 spawns what the Lab file says, one lone Airship", live2['t'] == want[1] and live2['lone'] == 1, [live2, want[1]])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()

    # Easy: its own list
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Easy')
    await pg.wait_for_timeout(700)
    want_e = counts(WAVES['wavesEasy'])
    le = await pg.evaluate(LIVE, [0, 'gundrone'])
    ck("Easy Wave 1 spawns the Easy list, one lone Hornet Drone", le['t'] == want_e[0] and le['lone'] == 1, [le, want_e[0]])
    await pg.context.close()

    # The scout report card before Wave 2: Hide, a miss, Look back, right
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 2", await card.count() == 1)
    t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("it is the Wave 2 report", 'A new airship will float in at the end' in t, t[:200])
    c0 = await pg.evaluate("() => window.__eng.crystals")
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
    hide = await txt(pg.locator('[data-testid="scout-report-hide"]'))
    ck("the Hide button offers the bonus", hide.strip() in ('Hide the report: +18 bonus', 'Hide the report: +27 bonus'), hide)
    await pg.screenshot(path=f"{OUT}/w6l4_choose_{Wd}.png")
    await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(400)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]'))
    ck("it asks 'What will the storm brute follow?'", qt.strip() == 'What will the storm brute follow?', qt)
    ch = sorted([await x.get_attribute('data-testid') for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
    ck("the choices are airship, hornet and jet", ch == ['scout-report-choice-airship', 'scout-report-choice-hornet', 'scout-report-choice-jet'], ch)
    await pg.screenshot(path=f"{OUT}/w6l4_hidden_{Wd}.png")
    await pg.click('[data-testid="scout-report-choice-jet"]'); await pg.wait_for_timeout(500)
    lb = await txt(pg.locator('[data-testid="scout-report-look-back"]'))
    ck("a miss brings the report back as 'Look back'", lb.lower().startswith('look back') and await pg.locator('[data-testid="scout-report-text"]').count() == 1, lb)
    await pg.click('[data-testid="scout-report-choice-hornet"]'); await pg.wait_for_timeout(600)
    pt = await txt(pg.locator('[data-testid="scout-report-pay"]')); c1 = await pg.evaluate("() => window.__eng.crystals")
    ck("right on the second chance pays 41 (Tap only) or 62 (mic)", ('+41 Scout report' in pt and c1 - c0 == 41) or ('+62 Scout report' in pt and c1 - c0 == 62), [pt, c1 - c0])
    await pg.screenshot(path=f"{OUT}/w6l4_scoutdone_{Wd}.png")
    await pg.wait_for_timeout(4200)
    gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(600)
    ck("the card closes", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 2; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    oc = pg.locator('[data-testid="battle-order-card"]')
    ck("a Battle Order opens before Wave 3", await oc.count() == 1)
    ot = await txt(oc)
    ck("the order is a Storm Gantry card and never says gun, tower, mech or missile", not ({'gun', 'tower', 'mech', 'missile'} & set(ot.lower().replace('.', ' ').split())) and len(ot) > 10, ot[:160])
    await pg.screenshot(path=f"{OUT}/w6l4_order_{Wd}.png")
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
