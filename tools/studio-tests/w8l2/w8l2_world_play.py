"""S-469 to S-471 in headless Chrome: Null Field (W8-L2), World batch. Usage: python3 w8l2_world_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves, badges; b = Photon Spire, Null Swarm, Mirror Knight, a road trap at the crossing; c = scout report and Intel cards;
v = looks only (badges at camp and rift). The parts are independent, so run them at the same time. SHOTS env: where pictures go."""
import asyncio, sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, '..', 'w7l5', 'w7l5_play.py')).read()
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w8l2_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w8l2')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json'))); WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
exec(src[src.index('R = []'):src.index('async def part_a')].replace('w7l5_', 'w8l2_')); exec(src[src.index('FIND = '):src.index('K = "')].replace("'ion'", "'photonspire'"))
async def open_(b, diff='Normal', **k): return await W.open_level(b, Wd, Ht, world=8, level=2, diff=diff, **k)
async def part_a(b):
    pg = await open_(b); await pg.wait_for_timeout(900); await shot(pg, 'open')
    i = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, rifts: e.riftsPos.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Null Field: 7 waves, 820 crystals, one road, one rift, the Photon Spire offered, no locked specialty", i['id'] == 'w8-l2' and i['waves'] == 7 and i['crystals'] == 820 and i['n'] == 1 and i['rifts'] == 1 and i['last'] == 'photonspire' and i['locked'] == {}, i)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /null_field/.test(n))")
    ck("its own painting is wired and loaded", 'null_field' in i['bd'] and loaded); ck("health, Chrono harm and Gamma glow match the Lab file", i['bal'] == WAVES['balance'] and i['tp'] == WAVES['trapPower'], [i['bal'], i['tp']])
    ck("no sideways scroll", not i['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Photon Spire", any('Spire' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Spire' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { r0: at(0, .1, 'archer'), r1: at(0, .5, 'archer'), rift: [[.2, .72], [.22, .74], [.25, .8], [.28, .85]].map(q => f(...q, 'archer')).find(r => r.reason !== 'Keep HUD clear') || {}, glass: f(.47, .17, 'archer'), edge: f(.6, .05, 'archer'), trap: [f(.4687, .4128, 'shocktrap'), at(0, .5, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on the road", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("no tower over the rift or on the null glass, each with its message, and none on the edge", 'over the rift' in pl['rift'].get('reason', '') and 'null glass' in pl['glass']['reason'] and not pl['edge']['valid'], [pl['rift'], pl['glass'], pl['edge']])
    ck("a Shock Trap is fine on the crossing and on the road", all(t['valid'] for t in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]; ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w in range(7):
      live = await pg.evaluate(LIVE, [w, True]); ck(f"Wave {w + 1} on Normal is the Lab's list, on the one road", live['t'] == counts(WAVES['waves'])[w] and len(live['p']) == 1, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, 'Easy'); live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()
    # Expert is locked until Hard is won, so the Hard battle is told it is Expert
    pg = await open_(b, 'Hard'); await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }"); live = await pg.evaluate(LIVE, [6, True]); ck("Expert has more creatures than the main list", sum(live['t'].values()) > sum(counts(WAVES['waves'])[6].values()), live); await pg.context.close()
async def part_v(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    for s, n in ((.03, 'rift'), (.17, 'cross'), (.97, 'camp')):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'mirrorknight', s]); await pg.evaluate(SPAWN, ['w', 'nullswarm', s + .025]); await pg.wait_for_timeout(500); await shot(pg, 'badge_' + n)
    await pg.context.close()
ARCS = """(ms) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let best = [], shake = 0; const f = () => { const a = e.lightningArcs.filter(x => x.style === 'photonspire'); if (a.length > best.length) best = a.map(x => [x.points.length, +x.width.toFixed(1), x.life]); shake = Math.max(shake, e.shakeTimer || 0); if (performance.now() - t0 > ms) r([best, shake, e.explosions.length]); else requestAnimationFrame(f); }; f(); })"""
async def part_b(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'nullswarm', .5]); r = await pg.evaluate(HIT); ck("Null Swarm: a zap does nothing, everything else does full harm", r['electric'] == 0 and all(r[k] == 100 for k in r if k != 'electric'), r)
    t = await pg.evaluate("() => window.__eng.floatingTexts.filter(x => /No effect/.test(x.text)).length"); ck('one "No effect" mark for the pack', t == 1, t)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'mirrorknight', .5]); r = await pg.evaluate(HIT); ck("Mirror Knight: a beam does nothing, the shield and plates cut shots, true damage is whole, a zap goes through the shield", r['laser'] == 0 and r['true'] == 100 and r['arrow'] == 30 and r['physical'] in (30, 60) and r['electric'] == 60, r)
    # the chain: four in reach, 86% a jump, a swarm and a knight and a jet alike
    for spec, d, n, gap in ((None, 16.2, 4, 1 / 1.2), ('a', 33.3, 6, 1 / 1.25), ('b', 50.8, 2, 1 / 1.3)):
      await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photonspire', *sp[0], spec])
      for i, ty in enumerate(('nullswarm', 'mirrorknight', 'jettrooper', 'riftwraith', 'nullswarm', 'mirrorknight', 'voidhulk')): await pg.evaluate(SPAWN, ['abcdefg'[i], ty, .5 + .012 * i])
      log = await pg.evaluate(HITS, 3400); first = [x for x in log if abs(x[4] - log[0][4]) < .01] if log else []; want = [round(d * max(.55, .86 ** i)) for i in range(n)]; ts = sorted({x[4] for x in log}); g = [round(y - x, 2) for x, y in zip(ts, ts[1:]) if y - x > .05]
      ck(f"Photon Spire{' ' + spec if spec else ''}: {n} creatures a shot, {want}, nothing taken off, about every {gap:.2f} seconds", [x[3] for x in first] == want and len({x[1] for x in first}) == n and all(x[0] == 'photonspire' for x in log) and g and all(abs(x - gap) < .12 for x in g), [first, g])
      a = await pg.evaluate(ARCS, 1300); ck(f"{spec or 'plain'}: one thin line for each creature, a quarter second, no shake, no blast", len(a[0]) >= n and all(x[0] == 2 and x[1] <= 3.4 and x[2] == .25 for x in a[0]) and a[1] == 0 and a[2] == 0, a)
      await pg.evaluate("() => new Promise(r => { const e = window.__eng; const t0 = performance.now(); const f = () => (e.lightningArcs.some(x => x.style === 'photonspire' && x.age < .06) || performance.now() - t0 > 2500) ? r() : requestAnimationFrame(f); f(); })"); await pg.evaluate("() => { window.__eng.paused = true; }"); await shot(pg, 'spire_' + (spec or 'plain')); await pg.evaluate("() => { window.__eng.paused = false; }")
    # zap towers: a Tesla never aims at a swarm; an Arc Lance does and wastes the shot (as the Lab has it)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['tesla', *sp[0]]); await pg.evaluate(SPAWN, ['a', 'nullswarm', .5]); log = await pg.evaluate(HITS, 1600); ck("a Tesla does not fire at a Null Swarm", not log, log[:3])
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['ion', *sp[0]]); await pg.evaluate(SPAWN, ['a', 'mirrorknight', .5]); log = await pg.evaluate(HITS, 1600); ck("an Ion Beam does not fire at a Mirror Knight", not log, log[:3])
    # the Gamma Ray's glow does half here
    q = await pg.evaluate("async () => { const e = window.__eng; e.defenders = []; const c = window.__c.a, run = async () => { c.glowT = 5; c.glowDps = 1000; const h = c.hp, k = e.clock; await new Promise(r => setTimeout(r, 700)); c.glowT = 0; return (h - c.hp) / (e.clock - k); }; const half = await run(); const tp = e.level.trapPower; e.level.trapPower = undefined; const full = await run(); e.level.trapPower = tp; return half / full; }"); ck("the Gamma Ray's glow does half its harm here", abs(q - .5) < .04, q)
    # a road trap on the crossing works on both passes
    q = await pg.evaluate("""async () => { const e = window.__eng, P = e.paths[0]; let s1 = null, s2 = null, X = .4687 * 1600, Y = .4128 * 900, d1 = 1e9, d2 = 1e9; for (let s = 0; s < 1; s += .002) { const p = P.pointAt(s), d = Math.hypot(p.x - X, p.y - Y); if (s < .4) { if (d < d1) { d1 = d; s1 = s; } } else if (d < d2) { d2 = d; s2 = s; } } return { s1, s2, d1, d2 }; }""")
    await pg.evaluate(CLEAR); await pg.evaluate(AT.replace("kind: 'tower'", "kind: 'trail'").replace("s: 0,", "s: .5,"), ['spike', .4687, .4128]); await pg.evaluate(SPAWN, ['a', 'voidhulk', q['s1']]); await pg.evaluate(SPAWN, ['b', 'voidhulk', q['s2']]); await pg.evaluate(SPAWN, ['c', 'voidhulk', .5]); log = await pg.evaluate(HITS, 1500); hit = {x[1] for x in log}
    ck("a road trap on the crossing hurts a creature on its first pass and on its second", hit == {'a', 'b'}, [q, sorted(hit)]); await shot(pg, 'crossing')
    await pg.evaluate(CLEAR)
    for k, t, s in (('n', 'nullswarm', .47), ('n2', 'nullswarm', .485), ('n3', 'nullswarm', .5), ('m', 'mirrorknight', .53), ('o', 'obsidianknight', .56), ('h', 'voidhulk', .44), ('w', 'riftwraith', .41)): await pg.evaluate(SPAWN, [k, t, s])
    await pg.evaluate(AT, ['photonspire', *sp[0]]); await pg.evaluate("() => { window.__d.cd = 99; }"); await pg.wait_for_timeout(500); await shot(pg, 'lineup')
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'mirrorknight', .45]); await pg.evaluate("() => { const e = window.__eng; e.damageCreature(window.__c.g, 10, { damageType: 'arrow', source: 'archer' }); }"); s = await pg.evaluate("() => window.__c.g.shieldShimmerTimer"); ck("a shot makes the knight's shield shimmer", s and s > 0, s)
    mv = await pg.evaluate("() => { const e = window.__eng, c = window.__c.g; e.damageCreature(c, 1e6, { damageType: 'true', source: 'photonspire' }); return c.alive; }"); await pg.wait_for_timeout(200); ck("the knight can be beaten", not mv)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, reduced=True); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photonspire', *sp[0]]); await pg.evaluate(SPAWN, ['a', 'nullswarm', .5]); await pg.evaluate(SPAWN, ['b', 'mirrorknight', .515]); a = await pg.evaluate(ARCS, 2000); await shot(pg, 'calm')
    ck("Reduced Motion: plain lines, no error", len(a[0]) >= 2 and not errs_of(pg), [a, errs_of(pg)[:3]]); await pg.context.close()
async def part_c(b):
    pg = await open_(b); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]')); ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A scout hit a glass knight'), t[:120]); await shot(pg, 'scout')
    f = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", f[0] >= 0 and f[1] <= f[2] + 1, f)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks the inference question, with an open sentence", q.strip() == 'What can you tell about darts and a glass knight? Darts are ... on it.', q); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-weak"]'); await pg.wait_for_timeout(4700); gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0)
    it = pg.get_by_role('button', name=re.compile('Intel'))
    if await it.count():
      await it.first.click(); await pg.wait_for_timeout(700); t = await txt(pg.locator('[role=dialog]').first) or await pg.evaluate("() => document.body.innerText"); ck("Rift Intel shows the Swarm and the Knight", 'Null Swarm' in t and 'Mirror Knight' in t, t[:160]); await shot(pg, 'intel')
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c), ('v', part_v)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
