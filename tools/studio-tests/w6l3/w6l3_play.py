"""S-316 to S-318 (with S-312 and S-313) in headless Chrome: Cloud Deck (W6-L3) as built. Usage:
python3 -I w6l3_play.py WIDTH HEIGHT [PORT]. Checks the painting, two roads, waves, start crystals, health, open sky and
the beacon, the smart plan's spots, the Radar Tower (its ring lets towers see a hidden Cloud Ray, it shoots too), the
Cloud Ray (hidden on Normal, plain to see on Easy), the Storm Mech (a zap does nothing, the metal coat cuts a plain hit),
the scout report card (Hide, Look back, pay), the Battle Order, console and sideways scroll. Needs dist served on PORT
(default 8765) and w3l2_open.py one folder up."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l3_shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w6l3')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
MAP = json.load(open(os.path.join(PP, 'map_traced.json')))
def centroid(p): return [sum(x for x, _ in p['points']) / len(p['points']), sum(y for _, y in p['points']) / len(p['points'])]
HOLES = [centroid(p) for p in MAP['noBuildPolys'] if 'open sky' in p['label']]
BEACON = [centroid(p) for p in MAP['noBuildPolys'] if p['label'] == 'Beacon'][0]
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
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w6l3_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth, camp: [Math.round(e.campPos.x), Math.round(e.campPos.y)] }; }""")
    ck("W6-L3 opens as 'Cloud Deck' with 7 waves", info['id'] == 'w6-l3' and info['name'] == 'Cloud Deck' and info['waves'] == 7, info)
    ck("start crystals 700", info['crystals'] == 700, info['crystals'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /cloud_deck/.test(n))")
    ck("its own painting is wired and loaded", 'map_w6_l3_cloud_deck' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("two roads, locks cle and vcccv; the Radar Tower is offered", info['nPaths'] == 2 and info['locks'] == ['cle', 'vcccv'] and info['defs'][-1] == 'radar', info)
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows a Radar button", any('Radar' in x for x in bt), [x for x in bt if 'Radar' in x][:3])
    pl = await pg.evaluate("""(a) => { const [plan, holes, beacon] = a; const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.08);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), holes: holes.map(([u, v]) => f(u, v, 'radar')), beacon: f(beacon[0], beacon[1], 'rocket'),
        plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", [PLAN, HOLES, BEACON])
    ck("a tower is refused on the road", not pl['road']['valid'], pl['road'])
    # The low corner (bottom left) lies under the Rift Locks bar, so the game answers "Keep HUD clear" there first.
    ck("a tower is refused in all three sky holes ('No tower can stand in open sky' in the well and the top corner)", len(pl['holes']) == 3 and all(not x['valid'] for x in pl['holes']) and all('open sky' in x['reason'] for x in pl['holes'][:2]), pl['holes'])
    ck("a tower is refused on the beacon", not pl['beacon']['valid'], pl['beacon'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Cloud Ray on Normal: hidden until a Radar Tower's ring covers it; the Radar shoots too
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['r', 'cloudray', 0.45])
    await pg.evaluate(TOWER, ['archer', 'r', 0, -70])
    await pg.wait_for_timeout(1500)
    h0 = await pg.evaluate("() => { const e = window.__eng, c = window.__c.r; return { see: e.canTarget(c), dmg: Math.round(100000 - c.hp) }; }")
    ck("Normal: an Archer Tower beside a Cloud Ray cannot see it or hit it", not h0['see'] and h0['dmg'] == 0, h0)
    ty = await pg.evaluate(TOWER, ['radar', 'r', 0, 80])
    await pg.wait_for_timeout(1800)
    await pg.screenshot(path=f"{OUT}/w6l3_radar_{Wd}.png")
    h1 = await pg.evaluate("() => { const e = window.__eng, c = window.__c.r; const by = {}; for (const d of e.defenders) by[d.type] = d.kills || 0; return { see: e.canTarget(c), dmg: Math.round(100000 - c.hp), rings: e.lensRings.length }; }")
    ck("with a Radar Tower beside it, the ray is in a seeing ring and both towers hit it", ty == 'radar' and h1['see'] and h1['rings'] == 1 and h1['dmg'] > 0, h1)
    solo = await pg.evaluate("() => { const e = window.__eng; e.defenders = e.defenders.filter(d => d.type === 'radar'); const c = window.__c.r; c.hp = c.maxHp; return true; }")
    await pg.wait_for_timeout(1500)
    h2 = await pg.evaluate("() => Math.round(100000 - window.__c.r.hp)")
    ck("the Radar Tower hits the ray on its own", h2 > 0, h2)

    # Storm Mech: a zap does nothing; the metal coat cuts a plain hit by 35%
    await pg.evaluate(SPAWN, ['m', 'stormmech', 0.3])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.m; c.armorShredTimer = 0; const hit = (t, src) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: src }); return Math.round(h - c.hp); };
      return { zap: hit('electric', 'tesla'), plain: hit('physical', 'golem') }; }""")
    ck("Storm Mech: a zap does nothing and a plain hit of 100 does 65", r == {'zap': 0, 'plain': 65}, r)

    want = counts(WAVES['waves'])
    live = await pg.evaluate(LIVE, [0, 'cloudray'])
    ck("Wave 1 spawns what the Lab file says (Normal), one lone Cloud Ray", live['t'] == want[0] and live['lone'] == 1, [live, want[0]])
    live2 = await pg.evaluate(LIVE, [1, 'stormmech'])
    ck("Wave 2 spawns what the Lab file says, one lone Storm Mech", live2['t'] == want[1] and live2['lone'] == 1, [live2, want[1]])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()

    # Easy: the ray is plain to see
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Easy')
    await pg.wait_for_timeout(700)
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['r', 'cloudray', 0.45])
    await pg.evaluate(TOWER, ['archer', 'r', 0, -70])
    await pg.wait_for_timeout(1500)
    e0 = await pg.evaluate("() => { const e = window.__eng, c = window.__c.r; return { diff: e.difficulty, see: e.canTarget(c), dmg: Math.round(100000 - c.hp) }; }")
    ck("Easy: an Archer Tower sees and hits a Cloud Ray with no Radar", e0['diff'] == 'easy' and e0['see'] and e0['dmg'] > 0, e0)
    want_e = counts(WAVES['wavesEasy'])
    le = await pg.evaluate(LIVE, [0, 'cloudray'])
    ck("Easy Wave 1 spawns the Easy list, one lone Cloud Ray", le['t'] == want_e[0] and le['lone'] == 1, [le, want_e[0]])
    await pg.context.close()

    # The scout report card before Wave 2: Hide, a miss, Look back, right
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 2", await card.count() == 1)
    t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("it is the Wave 2 report", 'A new storm brute will march in at the end' in t, t[:200])
    c0 = await pg.evaluate("() => window.__eng.crystals")
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
    hide = await txt(pg.locator('[data-testid="scout-report-hide"]'))
    ck("the Hide button offers the bonus", hide.strip() in ('Hide the report: +18 bonus', 'Hide the report: +27 bonus'), hide)
    await pg.screenshot(path=f"{OUT}/w6l3_choose_{Wd}.png")
    await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(400)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]'))
    ck("it asks 'What will not come in this wave?'", qt.strip() == 'What will not come in this wave?', qt)
    ch = sorted([await x.get_attribute('data-testid') for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
    ck("the choices are bot, jet and wing", ch == ['scout-report-choice-bot', 'scout-report-choice-jet', 'scout-report-choice-wing'], ch)
    await pg.screenshot(path=f"{OUT}/w6l3_hidden_{Wd}.png")
    await pg.click('[data-testid="scout-report-choice-jet"]'); await pg.wait_for_timeout(500)
    lb = await txt(pg.locator('[data-testid="scout-report-look-back"]'))
    ck("a miss brings the report back as 'Look back'", lb.lower().startswith('look back') and await pg.locator('[data-testid="scout-report-text"]').count() == 1, lb)
    await pg.click('[data-testid="scout-report-choice-wing"]'); await pg.wait_for_timeout(600)
    pt = await txt(pg.locator('[data-testid="scout-report-pay"]')); c1 = await pg.evaluate("() => window.__eng.crystals")
    ck("right on the second chance pays 41 (Tap only) or 62 (mic)", ('+41 Scout report' in pt and c1 - c0 == 41) or ('+62 Scout report' in pt and c1 - c0 == 62), [pt, c1 - c0])
    await pg.screenshot(path=f"{OUT}/w6l3_scoutdone_{Wd}.png")
    await pg.wait_for_timeout(4200)
    gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(600)
    ck("the card closes", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 2; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    oc = pg.locator('[data-testid="battle-order-card"]')
    ck("a Battle Order opens before Wave 3", await oc.count() == 1)
    ot = await txt(oc)
    ck("the order is a Cloud Deck card and never says deck", not ('deck' in ot.lower().split()) , ot[:160])
    await pg.screenshot(path=f"{OUT}/w6l3_order_{Wd}.png")
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
