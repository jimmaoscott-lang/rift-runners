"""S-526 to S-528 in headless Chrome: Heart of the Rift (W8-L5), World batch. Usage: python3 w8l5_world_play.py WIDTH HEIGHT [PORT] [PART]
PARTS: a = map, placement, waves; e = Easy's and Expert's waves; g = the rifts take turns, their label and the pit; h = the Heart, its call and its fall;
f = Photon Fortress; m = Rift Champion; r = calm motion; c = scout report and Intel cards; s = the last Rift Seal, long; v = looks (badges).
Parts are independent: world_all.sh runs them side by side. SHOTS env: where pictures go."""
import asyncio, sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from playwright.async_api import async_playwright
import w3l2_open as W
src = open(os.path.join(HERE, '..', 'w7l5', 'w7l5_play.py')).read()
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'aeghfmrcsv'
OUT = os.environ.get('SHOTS', '/tmp/w8l5_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w8l5'); WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
PLANS = [json.load(open(os.path.join(PP, 'smart', f'{k}_traced.json'))) for k in ('A', 'E', 'F3')]
exec(src[src.index('R = []'):src.index('async def part_a')].replace('w7l5_', 'w8l5_').replace('_{Wd}.png', '_{Wd}x{Ht}.png')); exec(src[src.index('FIND = '):src.index('K = "')].replace("'ion'", "'fortress'"))
async def open_(b, diff='Normal', **k): return await W.open_level(b, Wd, Ht, world=8, level=5, diff=diff, **k)
async def part_a(b):
    pg = await open_(b); await pg.wait_for_timeout(900); await shot(pg, 'open')
    i = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Heart of the Rift: 7 waves, 940 crystals, three roads, the Photon Fortress offered, no locked specialty", i['id'] == 'w8-l5' and i['waves'] == 7 and i['crystals'] == 940 and i['n'] == 3 and i['last'] == 'fortress' and i['locked'] == {}, i)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /heart_of_the_rift|rift_behemoth|rift_champion|photon_fortress/.test(n)).length"); ck("its painting and three pictures are wired and loaded", 'heart_of_the_rift' in i['bd'] and loaded >= 4, loaded); ck("health, Chrono harm and Gamma glow match the Lab file", i['bal'] == WAVES['balance'] and i['tp'] == WAVES['trapPower']); ck("no sideways scroll", not i['scrollX'])
    pl = await pg.evaluate("""(plans) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { road: [at(0, .1, 'archer'), at(1, .1, 'archer'), at(0, .6, 'archer')], rift: f(.5, .08, 'archer'), pit: [f(.5, .5, 'fortress'), f(.44, .48, 'archer')], cracks: [f(.17, .3, 'archer'), f(.92, .35, 'archer')], ok: [f(.38, .41, 'fortress'), f(.59, .71, 'fortress'), f(.1, .7, 'fortress'), f(.85, .7, 'nova')], trap: [at(0, .5, 'spike'), at(1, .3, 'shocktrap')], bad: plans.flat().map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })).filter(t => !t.valid) }; }""", PLANS)
    ck("no tower on any road", not any(x['valid'] for x in pl['road']), pl['road']); ck("no tower over the rift, on the pit or on the two wide cracks, each with a message", not pl['rift']['valid'] and all('on the pit' in x['reason'] for x in pl['pit']) and all(not x['valid'] and x['reason'] for x in pl['cracks']), [pl['rift'], pl['pit'], pl['cracks']])
    ck("a Photon Fortress stands on open rock on both sides", all(x['valid'] for x in pl['ok']), pl['ok']); ck("road traps are fine on the road", all(t['valid'] for t in pl['trap']), pl['trap']); ck("every spot of three smart plans is legal in the game", not pl['bad'], pl['bad'])
    want = [{'0'}, {'1'}, {'0'}, {'1'}, {'0'}, {'0', '1'}, {'0', '1', '2'}]
    for w in range(7):
      live = await pg.evaluate(LIVE, [w, True]); ck(f"Wave {w + 1} on Normal is the Lab's list, from the right rift", live['t'] == counts(WAVES['waves'], True)[w] and set(live['p']) == want[w] and live['shake'] == 0 and not live['line'], live)
    live = await pg.evaluate(LIVE, [6, False]); ck("with the locks not full the Heart stays in the pit", 'heartrift' not in live['t'], live['t']); await pg.evaluate(CLEAR); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_e(b):
    pg = await open_(b, 'Easy'); live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'], True)[6], live); await pg.context.close()
    pg = await open_(b, 'Hard'); await pg.evaluate("() => { window.__eng.difficulty = 'expert'; }"); live = await pg.evaluate(LIVE, [6, True]); ck("Expert has more creatures and still one Heart", sum(live['t'].values()) > sum(counts(WAVES['waves'], True)[6].values()) and live['t']['heartrift'] == 1, live); await pg.context.close()
GLOW = "() => { const e = window.__eng; return { g: e.riftGlow.map(x => +x.toFixed(2)), open: [e.riftIsOpen(0), e.riftIsOpen(1)] }; }"
LABEL = """() => new Promise(r => { const p = CanvasRenderingContext2D.prototype, o = p.fillText, s = new Set(); p.fillText = function (t) { if (/rift/i.test(t) && !/Anchor|HEART/i.test(t)) s.add(t); return o.apply(this, arguments); }; setTimeout(() => { p.fillText = o; r([...s]); }, 300); })"""
async def part_g(b):
    pg = await open_(b); await pg.wait_for_timeout(700); g = await pg.evaluate(GLOW); lab = await pg.evaluate(LABEL); ck("before a wave both rifts are dim and the label does not say which is next", g['g'] == [0, 0] and lab == ['The rifts · quiet'], [g, lab]); await shot(pg, 'quiet')
    for w, on, say in ((0, [1, 0], 'The west rift is open'), (1, [0, 1], 'The east rift is open'), (5, [1, 1], 'Both rifts are open')):
      await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [w, True]); await pg.wait_for_timeout(1500); g = await pg.evaluate(GLOW); lab = await pg.evaluate(LABEL); ck(f"Wave {w + 1}: {say}", g['g'] == on and lab == [say], [g, lab]); await shot(pg, f'open_wave{w + 1}')
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['m', 'gloommoth', .5]); await pg.evaluate("() => { window.__eng.spawnQueue[0].path = 2; }"); await pg.wait_for_timeout(1300); g = await pg.evaluate(GLOW); ck("a rift goes dim when its last creature is out", g['g'] == [0, 0], g); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
BOSS = "() => { const e = window.__eng; return { n: e.creatures.filter(c => c.type === 'riftchampion').map(c => [c.pathIdx, +c.s.toFixed(3)]), used: window.__c.h.summonsUsed, shake: e.shakeTimer, ex: e.explosions.length, br: e.heartBreakups.length, ch: e.mirrorKnightBreakups.length }; }"
async def part_h(b):
    pg = await open_(b); await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); at = await pg.evaluate(SPAWN, ['h', 'heartrift', 0, 1, 2, 5000]); ck("the Heart starts in the pit", abs(at['x'] - 791) < 14 and abs(at['y'] - 386) < 14, at); await pg.wait_for_timeout(500); await shot(pg, 'heart_pit')
    await pg.evaluate("() => { window.__c.h.s = .12; }"); await pg.wait_for_timeout(400); await shot(pg, 'heart_road'); r = await pg.evaluate(BOSS); ck("no call at full health", r['n'] == [] and r['used'] == 0, r)
    await pg.evaluate("() => { const h = window.__c.h; h.hp = h.maxHp * .65; }"); await pg.wait_for_timeout(500); r = await pg.evaluate(BOSS); ck("under two thirds: one champion from the west rift and one from the east", sorted(x[0] for x in r['n']) == [0, 1] and all(x[1] < .06 for x in r['n']) and r['shake'] == 0, r); await shot(pg, 'heart_call')
    await pg.wait_for_timeout(700); r = await pg.evaluate(BOSS); ck("once each", len(r['n']) == 2, r); await pg.evaluate("() => { const h = window.__c.h; h.hp = h.maxHp * .32; }"); await pg.wait_for_timeout(400); r = await pg.evaluate(BOSS); ck("under one third: two more", sorted(x[0] for x in r['n']) == [0, 0, 1, 1], r)
    await pg.evaluate("() => { const e = window.__eng, h = window.__c.h; e.sealDone = true; e.damageCreature(e.creatures.find(c => c.type === 'riftchampion'), 1e9, { damageType: 'true', source: 'nova' }); e.damageCreature(h, 1e9, { damageType: 'true', source: 'fortress' }); }"); await pg.wait_for_timeout(450); r = await pg.evaluate(BOSS); ck("the Heart breaks in two halves and the champion sinks: no flash, no shake", r['br'] == 1 and r['ch'] == 1 and r['shake'] == 0 and r['ex'] == 0, r); await shot(pg, 'heart_fall'); await pg.wait_for_timeout(1500); r = await pg.evaluate("() => window.__eng.heartBreakups.length"); ck("and then it is gone", r == 0); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
FLY = """(ms) => new Promise(r => { const e = window.__eng, t0 = performance.now(); let n = 0, shake = 0, rings = []; const seen = new Set(); const f = () => { n = Math.max(n, e.projectiles.filter(x => x.kind === 'nova').length); shake = Math.max(shake, e.shakeTimer || 0); for (const g of e.rings) if (g.fortressStyle && !seen.has(g)) { seen.add(g); rings.push([Math.round(g.r1), g.life, !!g.still]); } if (performance.now() - t0 > ms) r({ n, shake, rings, blasts: e.explosions.length }); else requestAnimationFrame(f); }; f(); })"""
UNTIL = "(k) => new Promise(r => { const e = window.__eng, t0 = performance.now(); const f = () => ((k === 'fly' ? e.projectiles.some(x => x.kind === 'nova' && x.progress > .4) : k === 'ring' ? e.rings.some(x => x.fortressStyle && x.age > .25) : e.defenders[0].cd < .4 && e.defenders[0].cd > 0) || performance.now() - t0 > 9500) ? (e.paused = true, r(1)) : requestAnimationFrame(f); f(); })"
async def part_f(b):
    pg = await open_(b); await pg.wait_for_timeout(500); far = [.5, .71]
    for spec, d, gap, splash in ((None, 159, 1 / .12, 156), ('a', 339.2, 1 / .13, 208), ('b', 583, 1 / .12, 130)):
      await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__eng.rings = []; }"); await pg.evaluate(AT, ['fortress', *far, spec])
      for i, ty in enumerate(('riftchampion', 'heartrift', 'prismdrake')): await pg.evaluate(SPAWN, ['abc'[i], ty, .1 + .004 * i, 0, 1, 1e6])
      t1 = asyncio.create_task(pg.evaluate(FLY, 9900)); log = await pg.evaluate(HITS, 9900); a = await t1; ts = sorted({x[4] for x in log}); g = [round(y - x, 2) for x, y in zip(ts, ts[1:]) if y - x > .3]
      ck(f"Photon Fortress{' ' + spec if spec else ''}: from the middle it hits the first bend of the east road; {d} to each creature in the blast, coat and shell alike, about every {gap:.1f} seconds", log and all(abs(x[3] - d) < .6 and x[0] == 'fortress' for x in log) and len({x[1] for x in log}) == 3 and g and all(abs(x - gap) < .4 for x in g), [log[:4], g])
      ck(f"{spec or 'plain'}: one ball of light, one soft ring to the edge of the blast, no shake, no flash", a['n'] == 1 and a['rings'] and a['rings'][0] == [splash, .8, False] and a['shake'] == 0 and a['blasts'] == 0, a)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_p(b):  # pictures of the Fortress
    pg = await open_(b); await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['fortress', .38, .41, None]); await pg.evaluate(SPAWN, ['a', 'riftchampion', .47, 0, 0, 1e6])
    for k in ('fly', 'ring', 'loaded'): await pg.evaluate(UNTIL, k); await pg.wait_for_timeout(120); await shot(pg, 'fort_' + k); await pg.evaluate("() => { window.__eng.paused = false; }")
    sp = [.38, .41]; await pg.evaluate("(p) => { const e = window.__eng; e.buildSel = 'fortress'; e.hover = { x: p[0] * 1600, y: p[1] * 900 }; }", [.6, .71]); await pg.wait_for_timeout(300); await pg.evaluate("() => { const e = window.__eng; e.buildSel = null; }")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_m(b):
    pg = await open_(b); await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'riftchampion', .5]); r = await pg.evaluate(HIT); ck("Rift Champion: the coat takes 45%, the shell half of what is left; a beam or a zap passes the shell; true damage is whole", r['true'] == 100 and r['laser'] == 55 and r['electric'] == 55 and r['arrow'] in (27, 28), r)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'heartrift', .5]); r = await pg.evaluate(HIT); ck("the Heart: half from the coat, half again from the shell; true damage is whole", r['true'] == 100 and r['laser'] == 50 and r['arrow'] == 25, r); await pg.evaluate(CLEAR)
    for k, t, s in (('a', 'riftchampion', .30), ('b', 'mirrorknight', .335), ('c', 'riftchampion', .37), ('d', 'shadelord', .41), ('e', 'heartrift', .55), ('f', 'riftchampion', .62)): await pg.evaluate(SPAWN, [k, t, s])
    await pg.wait_for_timeout(500); await shot(pg, 'lineup'); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_r(b):
    pg = await open_(b, reduced=True); await pg.wait_for_timeout(400); await pg.evaluate(CLEAR); await pg.evaluate(AT, ['fortress', .38, .41, None]); await pg.evaluate(SPAWN, ['h', 'heartrift', .3, 0, 0, 1e6]); a = await pg.evaluate(FLY, 2600); ck("calm motion: a still ring", a['n'] >= 1 and a['rings'] and a['rings'][0][2], a); await pg.evaluate("() => { const e = window.__eng, h = window.__c.h; h.hp = h.maxHp * .6; }"); await pg.wait_for_timeout(300); await shot(pg, 'calm')
    await pg.evaluate("() => { const e = window.__eng; e.sealDone = true; e.damageCreature(window.__c.h, 1e9, { damageType: 'true', source: 'nova' }); }"); await pg.wait_for_timeout(300); ck("no error", not errs_of(pg), errs_of(pg)[:3]); await pg.context.close()
async def part_c(b):
    pg = await open_(b); await pg.wait_for_timeout(600); await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(12900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]')); ck("a scout report opens before Wave 2 and tells about the other side of the pit", await card.count() == 1 and t.startswith('The west rift is dark now'), t[:120]); await shot(pg, 'scout')
    f = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", f[0] >= 0 and f[1] <= f[2] + 1, f); await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    q = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks which rift is next", q.strip() == 'Which rift will open next? The ... rift.', q); await pg.click('[data-testid="scout-report-choice-east"]'); await pg.wait_for_timeout(4700); gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0); it = pg.get_by_role('button', name=re.compile('Intel')); await it.first.click(); await pg.wait_for_timeout(700); t = await pg.evaluate("() => document.body.innerText"); ck("Rift Intel shows the Rift Champion and the Heart of the Rift", 'Rift Champion' in t and 'The Heart of the Rift' in t, ''); await shot(pg, 'intel'); ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
DUE = "() => { const e = window.__eng; e.creatures.length = 0; e.spawnQueue = []; e.wave = 6; e.phase = 'between'; e.setLocksReady(true); e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }"
async def part_s(b):
    pg = await open_(b, extra_settings={'tapOnlyMode': True, 'sealLength': 'long', 'seenKillCapTip': True}); await pg.wait_for_timeout(600); await pg.evaluate(DUE); await pg.wait_for_timeout(1200)
    for _ in range(9):  # the cards that were due before come first
      if await pg.locator('[data-testid="rift-seal-offer-card"]').count() and not await pg.locator('[data-testid="battle-order-card"],[data-testid="scout-report-card"]').count(): break
      for sel in ('battle-order-ready', 'scout-report-ready', 'scout-report-hide', 'battle-order-got-it', 'scout-report-got-it'):
        l = pg.locator(f'[data-testid="{sel}"]')
        if await l.count() and await l.first.is_enabled(): await l.first.click(); await pg.wait_for_timeout(350)
      for sel in ('battle-order-choice-', 'scout-report-choice-'):
        l = pg.locator(f'[data-testid^="{sel}"]')
        if await l.count() and await l.first.is_enabled(): await l.first.click(); await pg.wait_for_timeout(600)
      await pg.wait_for_timeout(1500)
    o = pg.locator('[data-testid="rift-seal-offer-card"]'); n = await o.count(); ck("the last Rift Seal is offered before the Final Wave", n == 1, (await txt(o))[:140]); await pg.locator('[data-testid="rift-seal-open"]').click(); await pg.wait_for_timeout(900); t = await txt(pg.locator('[data-testid="rift-seal-screen"]')); ck("it opens as The Last Rift, the long text", 'The Last Rift' in t and 'we took the long road back' in t.replace('  ', ' '), t[:160]); await shot(pg, 'seal')
    d = pg.locator('[data-testid="rift-seal-done"]'); f = await pg.evaluate("() => { const s = document.querySelector('[data-testid=\"rift-seal-screen\"]').getBoundingClientRect(), d = document.querySelector('[data-testid=\"rift-seal-done\"]').getBoundingClientRect(); return [Math.round(s.top), Math.round(s.bottom), Math.round(d.top), Math.round(d.bottom), innerHeight, document.documentElement.scrollWidth > innerWidth]; }"); ck("the Done button is on the screen, and More below shows while there is more text", f[2] >= 0 and f[3] <= f[4] and not f[5] and await pg.locator('[data-testid="rift-seal-more"]').count() == 1, f); await d.first.click(); await pg.wait_for_timeout(600)
    sys.path.insert(0, os.path.join(HERE, '../../battle-orders')); a = sys.argv; sys.argv = a[:1]; import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): import w8l5_text as X
    sys.argv = a
    for k, (i, key, oth) in enumerate(X.SEAL_Q['Long']):
      c = await txt(pg.locator('[data-testid="rift-seal-question-counter"]')); await pg.locator(f'[data-testid="rift-seal-choice-{key}"]').click(); await pg.wait_for_timeout(400); nx = pg.locator('[data-testid="rift-seal-tap-next"]')
      if k == 0: ck("five questions", 'OF 5' in c.upper(), c); await shot(pg, 'seal_q')
      if await nx.count(): await nx.first.click(); await pg.wait_for_timeout(500)
    t = await txt(pg.locator('[data-testid="rift-seal-screen"]')); ck("five right answers: 5 of 5 right, and the Seal pays", '5 of 5 right' in t and 'Rift Seal' in t, t[-80:]); await shot(pg, 'seal_done'); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def part_v(b):
    pg = await open_(b); await pg.wait_for_timeout(500)
    for s, p, n in ((.05, 0, 'west'), (.05, 1, 'east'), (.985, 0, 'camp')): await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'riftchampion', s, 0, p]); await pg.evaluate(SPAWN, ['w', 'prismdrake', min(.995, s + .04), 0, p]); await pg.wait_for_timeout(700); await shot(pg, 'badge_' + n)
    await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k in PARTS: await globals()['part_' + k](b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
