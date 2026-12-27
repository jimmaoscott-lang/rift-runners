"""S-483 to S-485 in headless Chrome: Hydra Pools (W8-L3), World batch. Usage: python3 w8l3_world_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves, badges; b = Starfall Array, Rift Hydra, Shade Lord; c = scout report and Intel cards;
v = looks only (badges at camp and rift). The parts are independent, so run them at the same time. SHOTS env: where pictures go."""
import asyncio, sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, '..', 'w7l5', 'w7l5_play.py')).read()
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w8l3_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w8l3')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json'))); WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
exec(src[src.index('R = []'):src.index('async def part_a')].replace('w7l5_', 'w8l3_')); exec(src[src.index('FIND = '):src.index('K = "')].replace("'ion'", "'starfall'"))
async def open_(b, diff='Normal', **k): return await W.open_level(b, Wd, Ht, world=8, level=3, diff=diff, **k)
async def part_a(b):
    pg = await open_(b); await pg.wait_for_timeout(900); await shot(pg, 'open')
    i = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, rifts: e.riftsPos.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Hydra Pools: 7 waves, 820 crystals, one road, one rift, the Starfall Array offered, no locked specialty", i['id'] == 'w8-l3' and i['waves'] == 7 and i['crystals'] == 820 and i['n'] == 1 and i['rifts'] == 1 and i['last'] == 'starfall' and i['locked'] == {}, i)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /hydra_pools/.test(n))")
    ck("its own painting is wired and loaded", 'hydra_pools' in i['bd'] and loaded); ck("health, Chrono harm and Gamma glow match the Lab file", i['bal'] == WAVES['balance'] and i['tp'] == WAVES['trapPower'], [i['bal'], i['tp']])
    ck("no sideways scroll", not i['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Starfall Array", any('Starfall' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Starfall' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { r0: at(0, .1, 'archer'), r1: at(0, .5, 'archer'), rift: [.07, .08, .09, .1].map(v => f(.55, v, 'archer')).find(r => r.reason !== 'Outside map') || {}, pool: [f(.45, .5, 'archer'), f(.3, .5, 'archer'), f(.62, .5, 'archer')], north: f(.52, .3, 'starfall'), trap: [at(0, .5, 'spike'), at(0, .5, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on the road", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("no tower over the rift or in the pool, each with its message; a Starfall Array fits on the north shore", 'over the rift' in pl['rift'].get('reason', '') and all('in the pool' in x['reason'] for x in pl['pool']) and pl['north']['valid'], [pl['rift'], pl['pool'], pl['north']])
    ck("road traps are fine on the road", all(t['valid'] for t in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]; ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w in range(7):
      live = await pg.evaluate(LIVE, [w, True]); ck(f"Wave {w + 1} on Normal is the Lab's list, on the one road", live['t'] == counts(WAVES['waves'])[w] and len(live['p']) == 1, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, 'Easy'); live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()
    # Expert is locked until Hard is won, so the Hard battle is told it is Expert
    pg = await open_(b, 'Hard'); await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }"); live = await pg.evaluate(LIVE, [6, True]); ck("Expert has more creatures than the main list", sum(live['t'].values()) > sum(counts(WAVES['waves'])[6].values()), live); await pg.context.close()
async def part_v(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    for s, n in ((.03, 'rift'), (.42, 'shore'), (.97, 'camp')):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'rifthydra', s]); await pg.evaluate(SPAWN, ['w', 'shadelord', min(.99, s + .025)]); await pg.wait_for_timeout(500); await shot(pg, 'badge_' + n)
    await pg.context.close()
FALL = """(ms) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let n = 0, shake = 0, rings = 0; const seen = new Set(); const f = () => { const a = e.projectiles.filter(x => x.kind === 'starfall'); n = Math.max(n, a.length); shake = Math.max(shake, e.shakeTimer || 0); for (const g of e.rings) if (g.photonStyle && !seen.has(g)) { seen.add(g); rings++; } if (performance.now() - t0 > ms) r({ n, shake, rings, blasts: e.explosions.length }); else requestAnimationFrame(f); }; f(); })"""
async def part_b(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'rifthydra', .5]); r = await pg.evaluate(HIT); ck("Rift Hydra: every kind of hit does full harm", all(r[k] == 100 for k in r), r)
    n0 = await pg.evaluate("() => { const e = window.__eng; e.damageCreature(window.__c.g, 1e6, { damageType: 'true', source: 'starfall' }); const k = e.creatures.filter(c => c.alive && c.type === 'nullswarm'); return k.map(c => [Math.round(c.x), Math.round(c.y), Math.round(c.lane)]); }"); ck("a fallen hydra leaves three Null Swarm side by side", len(n0) == 3 and len({k[2] for k in n0}) == 3, n0)
    t = await pg.evaluate("() => window.__eng.floatingTexts.filter(x => /SPLIT/.test(x.text)).length"); ck("SPLIT! shows once", t == 1, t); await pg.wait_for_timeout(250); await shot(pg, 'split')
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'shadelord', .5]); r = await pg.evaluate(HIT); ck("Shade Lord: the shield cuts plain shots; zap, beams and true damage are whole", r['true'] == 100 and r['electric'] == 100 and r['laser'] == 100 and r['arrow'] == 50, r)
    s = await pg.evaluate("() => window.__eng.canTarget(window.__c.g)"); ck("a Shade Lord can not be aimed at with no Radar", s is False, s)
    await pg.evaluate(AT, ['starfall', *sp[0]]); log = await pg.evaluate(HITS, 2200); ck("a Starfall Array does not fire at a lone Shade Lord", not log, log[:3])
    await pg.evaluate(SPAWN, ['h', 'voidhulk', .505]); log = await pg.evaluate(HITS, 2600); ck("its blast hurts a Shade Lord that stands beside one it can see", {'g', 'h'} <= {x[1] for x in log}, log[:4]); await shot(pg, 'hidden')
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'shadelord', .5]); await pg.evaluate(AT, ['radar', *sp[0]]); await pg.wait_for_timeout(700); s = await pg.evaluate("() => [window.__eng.canTarget(window.__c.g), window.__c.g.camoVisAlpha]"); ck("a Radar shows it, and it fades in", s[0] is True and s[1] > .9, s); await shot(pg, 'radar')
    # the three shots: damage, blast, rate, nothing taken off, ground and air
    for spec, d, gap in ((None, 30.6, 1 / .7), ('a', 64.5, 1 / .72), ('b', 129, 1 / .6)):
      await pg.evaluate(CLEAR); await pg.evaluate(AT, ['starfall', *sp[0], spec])
      for i, ty in enumerate(('voidhulk', 'mirrorknight', 'jettrooper', 'riftwraith')): await pg.evaluate(SPAWN, ['abcd'[i], ty, .5 + .006 * i])
      log = await pg.evaluate(HITS, 4600); ts = sorted({x[4] for x in log}); g = [round(y - x, 2) for x, y in zip(ts, ts[1:]) if y - x > .3]
      ck(f"Starfall Array{' ' + spec if spec else ''}: {d} to each creature in the blast, plates, shield, air and wraith alike, about every {gap:.2f} seconds", log and all(abs(x[3] - d) < .6 and x[0] == 'starfall' for x in log) and len({x[1] for x in log}) == 4 and g and all(abs(x - gap) < .3 for x in g), [log[:4], g])
      a = await pg.evaluate(FALL, 1900); ck(f"{spec or 'plain'}: bolts fall, one soft ring lands, no shake, no blast flash", a['n'] >= 1 and a['rings'] >= 1 and a['shake'] == 0 and a['blasts'] == 0, a)
      await pg.evaluate("() => new Promise(r => { const e = window.__eng; const t0 = performance.now(); const f = () => (e.projectiles.some(x => x.kind === 'starfall' && x.progress > .6 && x.progress < .85) || performance.now() - t0 > 3500) ? r() : requestAnimationFrame(f); f(); })"); await pg.evaluate("() => { window.__eng.paused = true; }"); await shot(pg, 'star_' + (spec or 'plain')); await pg.evaluate("() => { window.__eng.paused = false; }")
    await pg.evaluate(CLEAR)
    for k, t, s in (('n', 'nullswarm', .47), ('m', 'mirrorknight', .53), ('r', 'rifthydra', .5), ('s', 'shadelord', .56), ('h', 'voidhulk', .44)): await pg.evaluate(SPAWN, [k, t, s])
    await pg.wait_for_timeout(500); await shot(pg, 'lineup'); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, 'Easy'); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'shadelord', .5]); s = await pg.evaluate("() => window.__eng.canTarget(window.__c.g)"); ck("on Easy the Shade Lord is plainly visible", s is True, s); await pg.context.close()
    pg = await open_(b, reduced=True); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['starfall', *sp[0]]); await pg.evaluate(SPAWN, ['a', 'rifthydra', .5]); a = await pg.evaluate(FALL, 2600); await shot(pg, 'calm'); ck("Reduced Motion: still streaks, no error", a['n'] >= 1 and not errs_of(pg), [a, errs_of(pg)[:3]]); await pg.context.close()
async def part_c(b):
    pg = await open_(b); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]')); ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('The scouts set up a radar'), t[:120]); await shot(pg, 'scout')
    f = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", f[0] >= 0 and f[1] <= f[2] + 1, f)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks the inference question, with an open sentence", q.strip() == 'The radar is beeping, but the scout sees no beast. What can you tell about the beast on the road? It is ...', q); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-hidden"]'); await pg.wait_for_timeout(4700); gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0)
    it = pg.get_by_role('button', name=re.compile('Intel'))
    if await it.count():
      await it.first.click(); await pg.wait_for_timeout(700); t = await txt(pg.locator('[role=dialog]').first) or await pg.evaluate("() => document.body.innerText"); ck("Rift Intel shows the Hydra and the Shade Lord", 'Rift Hydra' in t and 'Shade Lord' in t, t[:160]); await shot(pg, 'intel')
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c), ('v', part_v)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
