"""S-505 to S-507 in headless Chrome: Blackout Hollow (W8-L4), World batch. Usage: python3 w8l4_world_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default aemnrc): a = map, placement, waves; e = Easy's and Expert's waves; m = Gloom Moth and Prism Drake; n = Nova Bomb; r = Reduced Motion; c = scout report and Intel cards;
v = looks only (badges at camp and rift). The parts are independent, so run them at the same time. SHOTS env: where pictures go."""
import asyncio, sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, '..', 'w7l5', 'w7l5_play.py')).read()
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'aemnrc'
OUT = os.environ.get('SHOTS', '/tmp/w8l4_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w8l4')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json'))); WAVES = json.loads(open(os.path.join(PP, 'waves_traced.json')).read().replace('riftleech', 'gloommoth'))
exec(src[src.index('R = []'):src.index('async def part_a')].replace('w7l5_', 'w8l4_')); exec(src[src.index('FIND = '):src.index('K = "')].replace("'ion'", "'nova'"))
async def open_(b, diff='Normal', **k): return await W.open_level(b, Wd, Ht, world=8, level=4, diff=diff, **k)
async def part_a(b):
    pg = await open_(b); await pg.wait_for_timeout(900); await shot(pg, 'open')
    i = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, rifts: e.riftsPos.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Blackout Hollow: 7 waves, 820 crystals, one road, one rift, the Nova Bomb offered, no locked specialty", i['id'] == 'w8-l4' and i['waves'] == 7 and i['crystals'] == 820 and i['n'] == 1 and i['rifts'] == 1 and i['last'] == 'nova' and i['locked'] == {}, i)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /blackout_hollow/.test(n))")
    ck("its own painting is wired and loaded", 'blackout_hollow' in i['bd'] and loaded); ck("health, Chrono harm and Gamma glow match the Lab file", i['bal'] == WAVES['balance'] and i['tp'] == WAVES['trapPower'], [i['bal'], i['tp']])
    ck("no sideways scroll", not i['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Nova Bomb", any('Nova' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Nova' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { r0: at(0, .1, 'archer'), r1: at(0, .5, 'archer'), rift: [.07, .08, .09, .1].map(v => f(.45, v, 'archer')).find(r => r.reason !== 'Outside map') || {}, slope: [f(.35, .33, 'archer'), f(.70, .55, 'nova'), f(.32, .33, 'mortar')], floor: [f(.70, .356, 'nova'), f(.31, .53, 'nova')], rim: [f(.2, .2, 'nova'), f(.3, .2, 'starfall'), f(.74, .75, 'nova')], trap: [at(0, .5, 'spike'), at(0, .5, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on the road", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("no tower over the rift or on the slope, each with its message; the floor and the rim take a Nova Bomb", 'over the rift' in pl['rift'].get('reason', '') and all('on the slope' in x['reason'] for x in pl['slope']) and all(x['valid'] for x in pl['floor'] + pl['rim']), [pl['rift'], pl['slope'], pl['floor'], pl['rim']])
    ck("road traps are fine on the road", all(t['valid'] for t in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]; ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w in range(7):
      live = await pg.evaluate(LIVE, [w, True]); ck(f"Wave {w + 1} on Normal is the Lab's list, on the one road", live['t'] == counts(WAVES['waves'])[w] and len(live['p']) == 1, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_e(b):
    pg = await open_(b, 'Easy'); live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()
    # Expert is locked until Hard is won, so the Hard battle is told it is Expert
    pg = await open_(b, 'Hard'); await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }"); live = await pg.evaluate(LIVE, [6, True]); ck("Expert has more creatures than the main list", sum(live['t'].values()) > sum(counts(WAVES['waves'])[6].values()), live); await pg.context.close()
async def part_v(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    for s, n in ((.03, 'rift'), (.45, 'floor'), (.97, 'camp')):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'gloommoth', s]); await pg.evaluate(SPAWN, ['w', 'prismdrake', min(.99, s + .03)]); await pg.wait_for_timeout(500); await shot(pg, 'badge_' + n)
    await pg.context.close()
FLY = """(ms) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let n = 0, shake = 0, rings = [], hi = 0; const seen = new Set(); const f = () => { const a = e.projectiles.filter(x => x.kind === 'nova'); n = Math.max(n, a.length); for (const p of a) hi = Math.max(hi, Math.min(p.sy, p.ty) - p.y); shake = Math.max(shake, e.shakeTimer || 0); for (const g of e.rings) if (g.novaStyle && !seen.has(g)) { seen.add(g); rings.push([Math.round(g.r1), g.life, !!g.still]); } if (performance.now() - t0 > ms) r({ n, shake, rings, hi: Math.round(hi), blasts: e.explosions.length }); else requestAnimationFrame(f); }; f(); })"""
JAMS = """(ms) => new Promise(r => { const e = window.__eng, t0 = e.clock, o = []; let was = e.defenders.map(() => false), h = performance.now(); const f = () => { e.defenders.forEach((d, i) => { const j = (d.jamTimer || 0) > 0; if (j && !was[i]) o.push([i, d.type, +(e.clock - t0).toFixed(2), +d.jamTimer.toFixed(2)]); was[i] = j; }); if (performance.now() - h > ms) r(o); else requestAnimationFrame(f); }; f(); })"""
async def part_m(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'gloommoth', .5]); r = await pg.evaluate(HIT); ck("Gloom Moth: every kind of hit does full harm", all(r[k] == 100 for k in r), r)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'prismdrake', .5]); r = await pg.evaluate(HIT); ck("Prism Drake: a laser does nothing, plates take 30% off, true damage is whole", r['laser'] == 0 and r['true'] == 100 and r['arrow'] == 70, r)
    await pg.evaluate(AT, ['laser', *sp[0]]); log = await pg.evaluate(HITS, 1800); ck("a Laser Turret never fires at a Prism Drake", not log, log[:3])
    # one moth beside the road that stands still: it jams the tower near it, every 4 seconds for 2, never a trap, a Golem or a rim tower
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['archer', *sp[0]]); rim = [.3, .2]
    await pg.evaluate(AT, ['mortar', rim[0], rim[1]]); await pg.evaluate(AT, ['spike', *near])
    await pg.evaluate(SPAWN, ['g', 'gloommoth', .5, 0, 0, 1e6]); await pg.evaluate("() => { window.__c.g.speed = 0; window.__c.g.baseSpeed = 0; }")
    task = asyncio.create_task(pg.evaluate(JAMS, 9500)); await pg.wait_for_timeout(700); await shot(pg, 'jam'); log = await task; ts = [x[2] for x in log]
    ck("a moth jams the tower on the floor for 2 seconds, again 4 seconds later; never the trap", len(log) >= 2 and all(x[1] == 'archer' and 1.9 <= x[3] <= 2 for x in log) and all(abs(q - p - 4) < .3 for p, q in zip(ts, ts[1:])), log)
    await pg.evaluate(CLEAR)
    for i in range(5): await pg.evaluate(SPAWN, [f'm{i}', 'gloommoth', .44 + i * .012])
    for k, t, s in (('d', 'prismdrake', .54), ('h', 'rifthydra', .58), ('s', 'mirrorknight', .62)): await pg.evaluate(SPAWN, [k, t, s])
    await pg.wait_for_timeout(500); await shot(pg, 'lineup'); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_n(b):
    pg = await open_(b); await pg.wait_for_timeout(500); near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    for spec, d, gap, splash in ((None, 193.6, 1 / .16, 130), ('a', 424.1, 1 / .17, 156), ('b', 645.4, 1 / .15, 91)):
      await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.rings = []; }"); await pg.evaluate(AT, ['nova', *sp[0], spec])
      for i, ty in enumerate(('voidhulk', 'mirrorknight', 'prismdrake', 'riftwraith')): await pg.evaluate(SPAWN, ['abcd'[i], ty, .5 + .006 * i, 0, 0, 1e6])
      t1 = asyncio.create_task(pg.evaluate(FLY, 8200)); log = await pg.evaluate(HITS, 8200); a = await t1; ts = sorted({x[4] for x in log}); g = [round(y - x, 2) for x, y in zip(ts, ts[1:]) if y - x > .3]
      ck(f"Nova Bomb{' ' + spec if spec else ''}: {d} to each creature in the blast, plates, shield, air and wraith alike, about every {gap:.1f} seconds", log and all(abs(x[3] - d) < .6 and x[0] == 'nova' for x in log) and len({x[1] for x in log}) == 4 and g and all(abs(x - gap) < .35 for x in g), [log[:4], g])
      ck(f"{spec or 'plain'}: one shell in a high arc, one soft ring to the edge of the blast, no shake, no flash", a['n'] == 1 and a['hi'] > 60 and a['rings'] and a['rings'][0] == [splash, .7, False] and a['shake'] == 0 and a['blasts'] == 0, a)
    await pg.evaluate("() => new Promise(r => { const e = window.__eng; const t0 = performance.now(); const f = () => (e.projectiles.some(x => x.kind === 'nova' && x.progress > .5 && x.progress < .8) || performance.now() - t0 > 8000) ? r() : requestAnimationFrame(f); f(); })"); await pg.evaluate("() => { window.__eng.paused = true; }"); await shot(pg, 'nova_fly'); await pg.evaluate("() => { window.__eng.paused = false; }")
    await pg.evaluate("() => new Promise(r => { const e = window.__eng; const t0 = performance.now(); const f = () => (e.rings.some(x => x.novaStyle && x.age > .22) || performance.now() - t0 > 8000) ? r() : requestAnimationFrame(f); f(); })"); await pg.evaluate("() => { window.__eng.paused = true; }"); await shot(pg, 'nova_ring')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_r(b):
    pg = await open_(b, reduced=True); near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['nova', *sp[0]]); await pg.evaluate(SPAWN, ['a', 'gloommoth', .5, 0, 0, 1e6]); a = await pg.evaluate(FLY, 3000); await shot(pg, 'calm'); ck("Reduced Motion: a still ring, no error", a['n'] >= 1 and a['rings'] and a['rings'][0][2] and not errs_of(pg), [a, errs_of(pg)[:3]]); await pg.context.close()
async def part_c(b):
    pg = await open_(b); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(12900)  # since S-492 a card waits up to 12 seconds for a word on screen
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]')); ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A moth swarm came down the road'), t[:120]); await shot(pg, 'scout')
    f = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", f[0] >= 0 and f[1] <= f[2] + 1, f)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks the inference question, with an open sentence", q.strip() == 'The rim tower kept on. What can you tell about a moth? It can not jam a tower that is ...', q); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-far"]'); await pg.wait_for_timeout(4700); gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0)
    it = pg.get_by_role('button', name=re.compile('Intel'))
    if await it.count():
      await it.first.click(); await pg.wait_for_timeout(700); t = await txt(pg.locator('[role=dialog]').first) or await pg.evaluate("() => document.body.innerText"); ck("Rift Intel shows the Gloom Moth and the Prism Drake", 'Gloom Moth' in t and 'Prism Drake' in t, t[:160]); await shot(pg, 'intel')
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('e', part_e), ('m', part_m), ('n', part_n), ('r', part_r), ('c', part_c), ('v', part_v)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
