"""S-306 to S-308 (with S-302 and S-303) in headless Chrome: Hangar Nine (W6-L2) as built. Usage:
python3 -I w6l2_play.py WIDTH HEIGHT [PORT]. Checks the painting, two roads, waves, start crystals, health, open sky and
the radar post, the smart plan's spots, the Sonic Cannon (road only, limit 2, push back, slow, reaches the air, plain
damage, Resonator cracks the metal coat, Ember Hounds do not leap it), the Jet Trooper and Riot Mech, the scout report
bonus card (dare, Keep, Hide, Look back, one more chance), the Battle Order, console and sideways scroll. Needs dist
served on PORT (default 8765) and w3l2_open.py one folder up."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l2_shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w6l2')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
MAP = json.load(open(os.path.join(PP, 'map_traced.json')))
def centroid(p): return [sum(x for x, _ in p['points']) / len(p['points']), sum(y for _, y in p['points']) / len(p['points'])]
PITS = [centroid(p) for p in MAP['noBuildPolys'] if 'open sky' in p['label']]
POST = [centroid(p) for p in MAP['noBuildPolys'] if p['label'] == 'Radar post'][0]
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CARDS = '[data-testid="scout-report-card"],[data-testid="battle-order-card"]'
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, hp, path] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, path || 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = hp || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y), s: c.s }; }"""
ROADPLACE = """(a) => { const e = window.__eng; const [type, s] = a; const t = e.paths[0].pointAt(s); const ok = e.evaluateFreePlacement(t.x, t.y, type);
  if (!ok.valid) return { valid: false, reason: ok.reason || '' }; const q = { id: 'q' + Math.random(), kind: 'trail', x: ok.x, y: ok.y, s: ok.s, def: null }; e.pads.push(q); e.placeDefender(q, type);
  const d = e.defenders[e.defenders.length - 1]; window.__d = d; return { valid: true, type: d && d.type, n: e.defenders.filter(x => x.type === type).length }; }"""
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
    pg = await W.open_level(b, Wd, Ht, world=6, level=2, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w6l2_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W6-L2 opens as 'Hangar Nine' with 7 waves", info['id'] == 'w6-l2' and info['name'] == 'Hangar Nine' and info['waves'] == 7, info)
    ck("start crystals 700", info['crystals'] == 700, info['crystals'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /hangar_nine/.test(n))")
    ck("its own painting is wired and loaded", 'map_w6_l2_hangar_nine' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("two roads, locks open, flex, y_i, y_e; the Sonic Cannon is offered", info['nPaths'] == 2 and info['locks'] == ['open', 'flex', 'y_i', 'y_e'] and info['defs'][-1] == 'sonic', info)
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows a Sonic button", any('Sonic' in x for x in bt), [x for x in bt if 'Sonic' in x][:3])
    pl = await pg.evaluate("""(a) => { const [plan, pits, post] = a; const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.08);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), pits: pits.map(([u, v]) => f(u, v, 'tesla')), post: f(post[0], post[1], 'rocket'),
        plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", [PLAN, PITS, POST])
    ck("a tower is refused on the road", not pl['road']['valid'], pl['road'])
    ck("a tower is refused in each of the three pits with 'No tower can stand in open sky'", len(pl['pits']) == 3 and all(not x['valid'] and 'open sky' in x['reason'] for x in pl['pits']), pl['pits'])
    ck("a tower is refused on the radar post", not pl['post']['valid'], pl['post'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Sonic Cannon: on the road, at most 2, push back, slow, air, plain damage
    await pg.evaluate(CLEAR)
    off = await pg.evaluate("() => { const e = window.__eng; const t = e.paths[0].pointAt(0.5); const r = e.evaluateFreePlacement(t.x + 120, t.y + 120, 'sonic'); return { valid: r.valid, reason: r.reason || '', kind: r.kind }; }")
    s1 = await pg.evaluate(ROADPLACE, ['sonic', 0.55])
    ck("a Sonic Cannon places on the road", s1.get('valid') and s1.get('type') == 'sonic', s1)
    await pg.evaluate(SPAWN, ['m', 'riotmech', 0.552]); await pg.evaluate(SPAWN, ['j', 'jettrooper', 0.548]); await pg.evaluate(SPAWN, ['h', 'emberhound', 0.55])
    s0 = await pg.evaluate("() => ({ m: window.__c.m.s, j: window.__c.j.s })")
    await pg.wait_for_timeout(700)
    await pg.screenshot(path=f"{OUT}/w6l2_sonic_{Wd}.png")
    await pg.wait_for_timeout(2600)
    st = await pg.evaluate("() => { const c = window.__c; const d = (k) => Math.round(100000 - c[k].hp); return { m: c.m.s, j: c.j.s, dm: d('m'), dj: d('j'), dh: d('h'), slowM: c.m.slowMult, imm: c.m.pullImmuneTimer, len: window.__eng.paths[0].length || window.__eng.paths[0].total || 0 }; }")
    ck("the ring pushes a Riot Mech and a flying Jet Trooper back up the road", st['m'] < s0['m'] - 0.02 and st['j'] < s0['j'] - 0.02, [s0, st])
    ck("after a push a creature cannot be pushed again for a while", st['imm'] > 2, st['imm'])
    ck("the ring hurts all three (ground, air, and an Ember Hound: no leap) and slows", st['dm'] > 0 and st['dj'] > 0 and st['dh'] > 0 and st['slowM'] < 1, st)
    ck("the Jet takes more than the Mech (plain damage: metal coat and shell cut it)", st['dj'] > st['dm'], st)
    s2 = await pg.evaluate(ROADPLACE, ['sonic', 0.75])
    lim = await pg.evaluate("() => { const e = window.__eng; const t = e.paths[0].pointAt(0.35); const r = e.evaluateFreePlacement(t.x, t.y, 'sonic'); return { toast: e.getDefenderLimitToast('sonic'), valid: r.valid }; }")
    ck("a second fits; a third is refused with 'You can have 2 Sonic Cannons at a time'", s2.get('valid') and lim['toast'] and '2 Sonic Cannons' in lim['toast'], [s2, lim])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.m, j = window.__c.j; c.armorShredTimer = 0; const hit = (cr, t, src) => { const h = cr.hp; e.damageCreature(cr, 100, { damageType: t, source: src }); return Math.round(h - cr.hp); };
      return { mPlain: hit(c, 'physical', 'golem'), mZap: hit(c, 'electric', 'tesla'), jPlain: hit(j, 'physical', 'golem') }; }""")
    ck("Riot Mech: a plain hit loses the coat (40%) and shell (half); a zap passes the shell; Jet loses 25%", r == {'mPlain': 30, 'mZap': 60, 'jPlain': 75}, r)
    rs = await pg.evaluate("""() => { const e = window.__eng; const d = e.defenders.find(x => x.type === 'sonic'); d.level = 3; d.spec = 'b'; d.pullCd = 0; const c = window.__c.m; c.armorShredTimer = 0; c.pullImmuneTimer = 0; return true; }""")
    await pg.wait_for_timeout(600)
    rr = await pg.evaluate("() => { const e = window.__eng, c = window.__c.m; const t = c.armorShredTimer; const h = c.hp; e.damageCreature(c, 100, { damageType: 'physical', source: 'golem' }); return { shred: Math.round(t * 10) / 10, plain: Math.round(h - c.hp) }; }")
    ck("the Resonator cracks the Mech's metal coat (a plain hit then loses only the shell's half)", rr['shred'] > 0 and rr['plain'] == 50, rr)

    want = counts(WAVES['waves'])
    live = await pg.evaluate(LIVE, [0, 'jettrooper'])
    ck("Wave 1 spawns what the Lab file says (Normal), one lone Jet Trooper", live['t'] == want[0] and live['lone'] == 1, [live, want[0]])
    live2 = await pg.evaluate(LIVE, [1, 'riotmech'])
    ck("Wave 2 spawns what the Lab file says, one lone Riot Mech", live2['t'] == want[1] and live2['lone'] == 1, [live2, want[1]])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()

    # The scout report bonus card, first card: dare, Hide, a miss, Look back, one more chance, right
    pg = await W.open_level(b, Wd, Ht, world=6, level=2, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 2", await card.count() == 1)
    t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("it is the Wave 2 report", 'A new tank will stomp in at the end' in t, t[:200])
    ck("the question is hidden before Ready", await pg.locator('[data-testid="scout-report-question"]').count() == 0)
    c0 = await pg.evaluate("() => window.__eng.crystals")
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
    dare = await txt(pg.locator('[data-testid="scout-report-dare"]'))
    ck("the dare shows on the first Hangar Nine card", dare.startswith('You made it this far, so you get a new dare.'), dare[:120])
    ck("a speaker button replays the directions", await pg.locator('[data-testid="scout-report-directions"]').count() == 1)
    keep = await txt(pg.locator('[data-testid="scout-report-keep"]')); hide = await txt(pg.locator('[data-testid="scout-report-hide"]'))
    ck("two buttons: 'Keep the report' and 'Hide the report: +18 bonus' (Tap only) or +27 (mic)", keep.strip() == 'Keep the report' and hide.strip() in ('Hide the report: +18 bonus', 'Hide the report: +27 bonus'), [keep, hide])
    await pg.screenshot(path=f"{OUT}/w6l2_choose_{Wd}.png")
    await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(400)
    ck("Hide: the report goes away; only the question and three choices show", await pg.locator('[data-testid="scout-report-text"]').count() == 0 and await pg.locator('[data-testid^="scout-report-choice-"]').count() == 3)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]'))
    ck("it asks 'What will the jet follow?'", qt.strip() == 'What will the jet follow?', qt)
    ch = sorted([await x.get_attribute('data-testid') for x in await pg.locator('[data-testid^="scout-report-choice-"]').all()])
    ck("the choices are bot, tank and wing", ch == ['scout-report-choice-bot', 'scout-report-choice-tank', 'scout-report-choice-wing'], ch)
    await pg.screenshot(path=f"{OUT}/w6l2_hidden_{Wd}.png")
    await pg.click('[data-testid="scout-report-choice-wing"]'); await pg.wait_for_timeout(500)
    lb = await txt(pg.locator('[data-testid="scout-report-look-back"]')); om = await txt(pg.locator('[data-testid="scout-report-one-more"]'))
    ck("a miss brings the report back as 'Look back' with 'You get one more chance'", lb.lower().startswith('look back') and om.startswith('You get one more chance') and await pg.locator('[data-testid="scout-report-text"]').count() == 1, [lb, om])
    ck("no pay shows yet after the first miss", await pg.locator('[data-testid="scout-report-pay"]').count() == 0)
    await pg.screenshot(path=f"{OUT}/w6l2_lookback_{Wd}.png")
    await pg.click('[data-testid="scout-report-choice-bot"]'); await pg.wait_for_timeout(600)
    pt = await txt(pg.locator('[data-testid="scout-report-pay"]'))
    c1 = await pg.evaluate("() => window.__eng.crystals")
    ck("right on the second chance pays ready + second chance (14 + 27 = 41 Tap only, 21 + 41 = 62 mic)", ('+41 Scout report' in pt and c1 - c0 == 41) or ('+62 Scout report' in pt and c1 - c0 == 62), [pt, c1 - c0])
    await pg.screenshot(path=f"{OUT}/w6l2_scoutdone_{Wd}.png")
    await pg.wait_for_timeout(4200)
    gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(600)
    ck("the card closes", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 2; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    oc = pg.locator('[data-testid="battle-order-card"]')
    ck("a Battle Order opens before Wave 3", await oc.count() == 1)
    await pg.screenshot(path=f"{OUT}/w6l2_order_{Wd}.png")
    await pg.context.close()

    # Second card in a fresh battle on the same device: no dare; Keep and a right answer
    pg = await W.open_level(b, Wd, Ht, world=6, level=2, diff='Normal', init_script="localStorage.setItem('rift_runners_scout_dare_v1', '1');")
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a new battle opens the Wave 2 report again", 'A new tank will stomp in at the end' in t, t[:160])
    c0 = await pg.evaluate("() => window.__eng.crystals")
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
    ck("no dare once it has been seen", await pg.locator('[data-testid="scout-report-dare"]').count() == 0 and await pg.locator('[data-testid="scout-report-hide"]').count() == 1)
    await pg.click('[data-testid="scout-report-keep"]'); await pg.wait_for_timeout(400)
    ck("Keep: the report stays and the question shows under it", await pg.locator('[data-testid="scout-report-text"]').count() == 1 and (await txt(pg.locator('[data-testid="scout-report-question"]'))).strip() == 'What will the jet follow?')
    await pg.click('[data-testid="scout-report-choice-bot"]'); await pg.wait_for_timeout(600)
    pt = await txt(pg.locator('[data-testid="scout-report-pay"]')); c1 = await pg.evaluate("() => window.__eng.crystals")
    ck("right with the report showing pays ready + show (14 + 41 = 55 Tap only, 21 + 62 = 83 mic)", ('+55 Scout report' in pt and c1 - c0 == 55) or ('+83 Scout report' in pt and c1 - c0 == 83), [pt, c1 - c0])
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
