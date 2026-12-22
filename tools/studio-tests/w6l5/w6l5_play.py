"""S-359 to S-364 in headless Chrome: Overlord Spire (W6-L5). Usage: python3 -I w6l5_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, Orbital Laser, waves; b = the Overlord, Escort Call, Gunship; c = cards and the
Rift Seal. The parts are independent, so run them at the same time. Needs dist served on PORT (default 8765)."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w6l5_shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w6l5')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CARDS = '[data-testid="scout-report-card"],[data-testid="battle-order-card"]'
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, hp] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = hp || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y), s: c.s }; }"""
AT = """(a) => { const e = window.__eng; const [type, u, v] = a; const q = { id: 't' + Math.random(), kind: 'tower', x: u * 1600, y: v * 900, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = 0; window.__d = d; return { type: d.type, aim: d.targetMode }; }"""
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
async def shot(pg, n):
    ok = pg.get_by_role("button", name="OK", exact=True)  # the kill crystals tip covers the board once per student
    if await ok.count(): await ok.first.click(); await pg.wait_for_timeout(500)
    await pg.screenshot(path=f"{OUT}/w6l5_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage, locks: L.vowels, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W6-L5 opens as 'Overlord Spire' with 7 waves", info['id'] == 'w6-l5' and info['name'] == 'Overlord Spire' and info['waves'] == 7, info)
    ck("start crystals 820", info['crystals'] == 820)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /overlord_spire/.test(n))")
    ck("its own painting is wired and loaded", 'overlord_spire' in info['bd'] and loaded, loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("one road, four locks, the Orbital Laser is offered", info['nPaths'] == 1 and info['locks'] == ['vccv', 'open', 'cle', 'multi3'] and info['last'] == 'orbital')
    ck("no sideways scroll", not info['scrollX'])
    ck("no card before Wave 1", await pg.locator(CARDS).count() == 0)
    bt = await W.btns(pg)
    ck("the tower bar shows an Orbital button", any('Orbital' in x for x in bt), [x for x in bt if 'Orbital' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const t = e.paths[0].pointAt(0.3);
      return { road: f(t.x / 1600, t.y / 900, 'archer'), sky: [f(0.1, 0.45, 'missile'), f(0.9, 0.5, 'orbital')], gate: f(0.5, 0.06, 'archer'), trap: f(t.x / 1600, t.y / 900, 'shocktrap'), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on the road or the gate", not pl['road']['valid'] and not pl['gate']['valid'], [pl['road'], pl['gate']])
    ck("no tower in open sky on either side", all(not x['valid'] and 'open sky' in x['reason'] for x in pl['sky']), pl['sky'])
    ck("a Shock Trap is fine on the road", pl['trap']['valid'], pl['trap'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)

    # Orbital Laser: aims at the strong one across the map, burns more and more, passes a shell
    await pg.evaluate(CLEAR)
    d = await pg.evaluate(AT, ['orbital', PLAN[3]['position']['u'], PLAN[3]['position']['v']])
    ck("an Orbital Laser starts on 'strong'", d == {'type': 'orbital', 'aim': 'strong'}, d)
    await pg.evaluate(SPAWN, ['g', 'skyglider', 0.75, 500]); await pg.evaluate(SPAWN, ['m', 'riotmech', 0.12])
    await pg.evaluate("() => { window.__log = []; const e = window.__eng, o = e.damageCreature.bind(e); e.damageCreature = (c, d, p) => { const h = c.hp; o(c, d, p); if (p && p.source === 'orbital') window.__log.push([c.type, d, Math.round((h - c.hp) * 10) / 10, p.damageType]); }; window.__d.cd = 0; window.__d.beamTargetId = null; window.__d.beamStacks = 0; }")
    await pg.wait_for_timeout(3800); await shot(pg, 'beam')
    log = await pg.evaluate("() => window.__log")
    ck("it hits the Riot Mech far away, not the close weak Glider, and each hit is harder", len(log) >= 3 and all(x[0] == 'riotmech' and x[3] == 'laser' for x in log) and [x[1] for x in log][:3] == [12, 18, 24], log[:5])
    ck("the shell does not halve it; the 40% coat does", all(abs(x[2] - x[1] * .6) <= 1 for x in log), log[:4])
    # Sweeping Orbit
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['orbital', PLAN[3]['position']['u'], PLAN[3]['position']['v']])
    for i, s in enumerate([0.3, 0.32, 0.34, 0.36, 0.9]): await pg.evaluate(SPAWN, [f'j{i}', 'jettrooper', s])
    await pg.evaluate("() => { window.__log = []; const d = window.__d; d.level = 3; d.spec = 'a'; d.targetMode = 'last'; d.beamTargetId = window.__c.j0.id; d.cd = 0; }")
    await pg.wait_for_timeout(700); await shot(pg, 'sweep')
    log = await pg.evaluate("() => [window.__log.map(x => x[1]), window.__d.skyBeamIds.length]")
    ck("Sweeping Orbit hits three in a row, each a step less", log[1] == 3 and log[0][1] == round(log[0][0] * .86) and log[0][2] == round(log[0][0] * .86 ** 2), log)
    await pg.evaluate(CLEAR); await pg.wait_for_timeout(200)

    for w, locks, name in [(0, False, "Wave 1 spawns what the Lab file says"), (6, False, "Wave 7 without full locks has no Overlord"), (6, True, "Wave 7 with full locks is the Final Wave with the Overlord")]:
      live = await pg.evaluate(LIVE, [w, locks])
      ck(name, live['t'] == counts(WAVES['waves'], locks)[w] and bool(live['final']) == locks, live)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Easy')
    live = await pg.evaluate(LIVE, [6, True])
    ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'], True)[6], live); await pg.context.close()

async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal')
    await pg.wait_for_timeout(500); await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['o', 'overlord', 0.05, 3600]); await pg.wait_for_timeout(500); await shot(pg, 'gate')
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.o; const hit = (t) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: 'golem' }); return Math.round(h - c.hp); }; const o = { plain: hit('physical'), laser: hit('laser'), zap: hit('electric') }; c.hp = 3600; return o; }""")
    ck("the Overlord: 40% metal coat, the shell halves a plain hit, a beam and a zap pass the shell", r == {'plain': 30, 'laser': 60, 'zap': 60}, r)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['o', 'overlord', 0.45, 3600]); await pg.wait_for_timeout(400)
    n0 = await pg.evaluate("() => window.__eng.creatures.length")
    await pg.evaluate("() => { window.__c.o.hp = 3600 * 0.65; }"); await pg.wait_for_timeout(350); await shot(pg, 'escort')
    G = "() => window.__eng.creatures.filter(c => c.type === 'gunship').map(c => ({ hp: c.maxHp, fly: window.__eng.isFlying(c) }))"
    g = await pg.evaluate(G)
    ck("under two thirds it sends out 2 Escort Gunships that fly", n0 == 1 and len(g) == 2 and all(x['fly'] for x in g), g)
    await pg.wait_for_timeout(700); ck("no more until one third", len(await pg.evaluate(G)) == 2)
    await pg.evaluate("() => { window.__c.o.hp = 3600 * 0.32; }"); await pg.wait_for_timeout(1200)
    ck("under one third 2 more, then no more", len(await pg.evaluate(G)) == 4)
    await pg.evaluate("() => { const e = window.__eng, c = window.__c.o; c.hp = 1; e.damageCreature(c, 9999, { damageType: 'laser', source: 'orbital' }); }"); await pg.wait_for_timeout(350); await shot(pg, 'falls')
    ck("it can be beaten", await pg.evaluate("() => !window.__c.o.alive"))
    # Every World 6 Level 5 creature and the tower side by side, for a person to look at
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['o', 'overlord', 0.36]); await pg.evaluate(SPAWN, ['g', 'gunship', 0.3]); await pg.evaluate(SPAWN, ['a', 'airship', 0.42]); await pg.evaluate(SPAWN, ['m', 'riotmech', 0.25])
    await pg.evaluate(AT, ['orbital', 0.42, 0.45]); await pg.evaluate(AT, ['missile', 0.56, 0.45]); await pg.wait_for_timeout(4000); await shot(pg, 'lineup')
    ck("console clean with the boss", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['o', 'overlord', 0.36]); await pg.evaluate(AT, ['orbital', 0.42, 0.45]); await pg.wait_for_timeout(5000); await shot(pg, 'calm')
    ck("Reduced Motion draws the beam with no error", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a scout report opens before Wave 2", await card.count() == 1 and 'then the escort will fly in' in t, t[:200])
    await shot(pg, 'scout')
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
      q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks 'What will the escort follow?'", q.strip() == 'What will the escort follow?', q)
      await pg.click('[data-testid="scout-report-choice-tank"]'); await pg.wait_for_timeout(4800)
      gi = pg.locator('[data-testid="scout-report-got-it"]')
      if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
      ck("the card closes after the right answer", await card.count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(900)
    oc = pg.locator('[data-testid="battle-order-card"]'); ot = await txt(oc)
    ck("a Battle Order opens before Wave 3", await oc.count() == 1 and len(ot) > 10, ot[:160]); await shot(pg, 'order')
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.locksReady = true; e.wave = 6; e.phase = 'between'; e.emitSnapshot(); }")
    await pg.wait_for_timeout(900)
    seal = pg.locator('[data-testid="rift-seal-open"]')
    # Cards owed from the earlier gaps come first in a battle that jumps to Wave 6: answer them.
    for _ in range(60):
      if await seal.count(): break
      for name in ('battle-order', 'scout-report'):
        for sel in (f'[data-testid="{name}-ready"]', f'[data-testid="{name}-keep"]', f'[data-testid="{name}-hide"]', f'[data-testid="{name}-got-it"]'):
          l = pg.locator(sel)
          if await l.count():
            try: await l.first.click(timeout=500)
            except Exception: pass
        ch = pg.locator(f'[data-testid^="{name}-choice-"]')
        for i in range(await ch.count()):
          try: await ch.nth(i).click(timeout=400)
          except Exception: pass
      await pg.wait_for_timeout(400)
    ck("the Rift Seal is offered before the Final Wave", await seal.count() == 1)
    if await seal.count():
      await seal.click(); await pg.wait_for_timeout(1300)
      t = await txt(pg.locator('[data-testid="rift-seal-screen"]'))
      ck("the Seal is 'The Fortress Went Dark'", 'the fortress went dark' in t.lower() and 'overlord' in t, t[:300]); await shot(pg, 'seal')
    ck("console clean with the Seal", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
