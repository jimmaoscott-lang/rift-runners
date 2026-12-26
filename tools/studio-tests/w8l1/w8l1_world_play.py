"""S-452 to S-454 in headless Chrome: Rift Edge (W8-L1), World batch. Usage: python3 w8l1_world_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves, badges; b = Photon Cannon, Rift Wraith, Void Hulk; c = scout report and Intel cards;
v = looks only (badges at camp and rift). The parts are independent, so run them at the same time. SHOTS env: where pictures go."""
import asyncio, sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, '..', 'w7l5', 'w7l5_play.py')).read()
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w8l1_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w8l1')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json'))); WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
exec(src[src.index('R = []'):src.index('async def part_a')].replace('w7l5_', 'w8l1_')); exec(src[src.index('FIND = '):src.index('K = "')].replace("'ion'", "'photon'"))
async def open_(b, diff='Normal', **k): return await W.open_level(b, Wd, Ht, world=8, level=1, diff=diff, **k)
async def part_a(b):
    pg = await open_(b); await pg.wait_for_timeout(900); await shot(pg, 'open')
    i = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, rifts: e.riftsPos.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Rift Edge: 7 waves, 820 crystals, two roads, two rifts, the Photon Cannon offered, no locked specialty", i['id'] == 'w8-l1' and i['waves'] == 7 and i['crystals'] == 820 and i['n'] == 2 and i['rifts'] == 2 and i['last'] == 'photon' and i['locked'] == {}, i)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /rift_edge/.test(n))")
    ck("its own painting is wired and loaded", 'rift_edge' in i['bd'] and loaded); ck("health and Chrono harm match the Lab file", i['bal'] == WAVES['balance'] and i['tp'] == WAVES['trapPower'], [i['bal'], i['tp']])
    ck("no sideways scroll", not i['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Photon Cannon", any('Photon' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Photon' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { r0: at(0, .5, 'archer'), r1: at(1, .5, 'archer'), rift: [[.2, .7], [.25, .74], [.27, .78], [.3, .83]].map(q => f(...q, 'archer')).find(r => r.reason !== 'Keep HUD clear') || {}, crack: f(.5607, .42, 'archer'), edge: f(.6, .05, 'archer'), trap: [at(0, .5, 'shocktrap'), at(1, .5, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on either road", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("no tower over the rift, the crack or the edge, with its message", 'over the rift' in pl['rift'].get('reason', '') and not pl['crack']['valid'] and not pl['edge']['valid'], [pl['rift'], pl['crack'], pl['edge']])
    ck("a Shock Trap is fine on both roads", all(t['valid'] for t in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]; ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w in range(7):
      live = await pg.evaluate(LIVE, [w, True]); ck(f"Wave {w + 1} on Normal is the Lab's list, on the right roads", live['t'] == counts(WAVES['waves'])[w] and len(live['p']) == 2, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, 'Easy'); live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()
    # Expert is locked until Hard is won, so the Hard battle is told it is Expert
    pg = await open_(b, 'Hard'); await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }"); live = await pg.evaluate(LIVE, [6, True]); ck("Expert has more creatures than the main list", sum(live['t'].values()) > sum(counts(WAVES['waves'])[6].values()), live); await pg.context.close()
async def part_v(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    for s, n in ((.04, 'rift'), (.3, 'mid'), (.97, 'camp')):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'voidhulk', s, 0, 0]); await pg.evaluate(SPAWN, ['w', 'riftwraith', s + .02, 0, 1]); await pg.wait_for_timeout(500); await shot(pg, 'badge_' + n)
    await pg.context.close()
async def part_b(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'riftwraith', .5]); r = await pg.evaluate(HIT)
    ck("wraith: only light and true damage hurt it", r['laser'] == r['true'] == 100 and all(r[k] == 0 for k in ('physical', 'electric', 'arrow', 'acid', 'frost')), r)
    for i in (0, 1): await pg.evaluate(AT, ['archer', *sp[i]])
    log = await pg.evaluate(HITS, 2000); ck("Archers do not fire at it", not log, log[:3])
    await pg.evaluate(AT, ['ion', *sp[2]]); log = await pg.evaluate(HITS, 3500); await shot(pg, 'wraith_ion'); ck("once the Ion Beam holds it, Archers hit it", any(x[0] == 'archer' and x[3] > 0 for x in log), log[:4])
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'voidhulk', .5]); r = await pg.evaluate(HIT); ck("hulk: plates take 55% off plain hits and light, nothing off true damage", r['true'] == 100 and r['laser'] == 45 and r['arrow'] == 45 and r['electric'] == 45, r)
    # the Photon Cannon: one shot, everything in the ring, both roads, ground and air
    for spec, dmg, gap in ((None, 47, 1 / .45), ('a', 94, 1 / .48), ('b', 188, 1 / .42)):
      await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photon', *sp[0], spec])
      for k, t, s in (('h', 'voidhulk', .5), ('w', 'riftwraith', .515), ('j', 'jettrooper', .49)): await pg.evaluate(SPAWN, [k, t, s])
      log = await pg.evaluate(HITS, 5400); hits = {}
      for x in log: hits.setdefault(x[1], []).append(x)
      ok = set(hits) == ({'h', 'w'} if spec == 'b' else {'h', 'w', 'j'}) and all(x[0] == 'photon' and x[3] == dmg for x in log); g = [round(b_[4] - a_[4], 2) for a_, b_ in zip(hits.get('h', []), hits.get('h', [])[1:])]
      ck(f"Photon{' ' + spec if spec else ''}: {dmg} on a hulk{' and a wraith close by (a tight blast)' if spec == 'b' else ', a wraith and a jet'} at once, about every {gap:.1f} seconds", ok and g and all(abs(x - gap) < .25 for x in g), [log[:4], g])
    both = await pg.evaluate("""() => { const e = window.__eng; let best = null; for (let s = .2; s < .95; s += .01) { const a = e.paths[0].pointAt(s); for (let t = .1; t < .95; t += .01) { const c = e.paths[1].pointAt(t), d = Math.hypot(a.x - c.x, a.y - c.y); if (d < 230 && d > 100 && (!best || d > best.d)) best = { s, t, d, x: (a.x + c.x) / 2, y: (a.y + c.y) / 2 }; } } return best; }""")
    ck("the two roads run close enough for one blast (reported)", both is not None, both)
    # the shot and the ring, held still for a picture
    for spec, nm in ((None, 'photon'), ('a', 'burst'), ('b', 'lance')):
      await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photon', *sp[0], spec]); await pg.evaluate(SPAWN, ['h', 'voidhulk', .5]); await pg.evaluate(SPAWN, ['w', 'riftwraith', .53])
      await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => (e.projectiles.some(p => p.kind === 'photon' && p.progress > .4) || performance.now() - t0 > 4000) ? r() : requestAnimationFrame(f); f(); })"); await shot(pg, nm + '_shot')
      q = await pg.evaluate("(sp) => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => { const g = e.rings.find(z => (z.photonStyle || z.color === '#fcd98a')); if (g) r([g.r1, g.life, e.shakeTimer || 0]); else if (performance.now() - t0 > 4000) r(null); else requestAnimationFrame(f); }; f(); })", spec)
      ck(f"{nm}: the ring opens to the blast's edge, half a second, no shake", q and q[1] == .5 and not q[2], q); await pg.wait_for_timeout(150); await shot(pg, nm + '_ring')
    await pg.evaluate(CLEAR)
    for k, t, s, r_ in (('h', 'voidhulk', .5, 0), ('w', 'riftwraith', .54, 0), ('v', 'vaultguardian', .46, 0), ('s', 'sandwraith', .57, 0), ('h2', 'voidhulk', .5, 1), ('w2', 'riftwraith', .55, 1)): await pg.evaluate(SPAWN, [k, t, s, 0, r_])
    await pg.evaluate(AT, ['photon', *sp[0]]); await pg.wait_for_timeout(600); await shot(pg, 'lineup')
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['h', 'voidhulk', .4, 1]); await pg.evaluate(SPAWN, ['w', 'riftwraith', .4, 1, 1]); await pg.wait_for_timeout(1500)
    g = await pg.evaluate("() => (window.__c.w.sandGrains || []).map(x => x.color)"); ck("the wraith trails violet wisps, no more than four", 0 < len(g) <= 4 and all(c in ('#ddd6fe', '#a78bfa', '#7c6bd6', '#c4b5fd', '#7c3aed') for c in g), g); await shot(pg, 'walk')
    mv = await pg.evaluate("() => { const e = window.__eng, c = window.__c.h; e.damageCreature(c, 1e6, { damageType: 'true', source: 'photon' }); return c.alive; }"); await pg.wait_for_timeout(200); ck("the hulk can be beaten", not mv)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await open_(b, reduced=True); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['photon', *sp[0]]); await pg.evaluate(SPAWN, ['h', 'voidhulk', .5]); await pg.evaluate(SPAWN, ['w', 'riftwraith', .52])
    q = await pg.evaluate("() => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => { const g = e.rings.find(z => (z.photonStyle || z.color === '#fcd98a')); if (g) r([g.r0 === g.r1, g.still, !window.__c.w.sandGrains]); else if (performance.now() - t0 > 5000) r(null); else requestAnimationFrame(f); }; f(); })"); await shot(pg, 'calm')
    ck("Reduced Motion: a plain still ring, no loose wisps, no error", q == [True, True, True] and not errs_of(pg), [q, errs_of(pg)[:3]]); await pg.context.close()
async def part_c(b):
    pg = await open_(b); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]')); ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('Jets will lead this wave'), t[:120]); await shot(pg, 'scout')
    f = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", f[0] >= 0 and f[1] <= f[2] + 1, f)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks the inference question, with an open sentence", q.strip() == 'The ground shakes with each step. What can you tell about the hulk? It is ...', q); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-heavy"]'); await pg.wait_for_timeout(4700); gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0)
    it = pg.get_by_role('button', name=re.compile('Intel'))
    if await it.count():
      await it.first.click(); await pg.wait_for_timeout(700); t = await txt(pg.locator('[role=dialog]').first) or await pg.evaluate("() => document.body.innerText"); ck("Rift Intel shows the Wraith and the Hulk", 'Rift Wraith' in t and 'Void Hulk' in t, t[:160]); await shot(pg, 'intel')
    ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c), ('v', part_v)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
