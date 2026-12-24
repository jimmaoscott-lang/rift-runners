"""S-420 to S-422 in headless Chrome: Shifting Sands (W7-L4). Usage: python3 w7l4_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves; b = Ion Beam, Sand Wraith, Shadow Twin; c = cards. The parts are
independent, so run them at the same time. Needs dist served on PORT (default 8765). SHOTS env: where pictures go."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w7l4_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'power-plan', 'step9w7l4')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, speed, path] = a; e.phase = 'wave'; if (!e.spawnQueue.length) e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 });
  e.spawnCreature(type, 1, s, 0, false, path || 0); const c = e.creatures[e.creatures.length - 1]; if (!speed) c.speed = 0; c.maxHp = c.hp = 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y) }; }"""
AT = """(a) => { const e = window.__eng; const [type, u, v, spec] = a; const q = { id: 't' + Math.random(), kind: 'tower', x: u * 1600, y: v * 900, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = .4; if (spec) { d.level = 3; d.spec = spec; } window.__d = d; return d.type; }"""
def counts(ws):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']: t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
LIVE = """(a) => { const e = window.__eng; const [wave, locks] = a; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = wave; e.phase = 'build'; e.locksReady = locks; e.sealDone = true; e.shakeTimer = 0; e.startNextWave();
  const t = {}, p = {}; for (const q of e.spawnQueue) { t[q.type] = (t[q.type] || 0) + 1; p[q.path] = (p[q.path] || 0) + 1; } return { t, p, shake: e.shakeTimer, line: e.riftOpenLineAt, final: e.finalWave }; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def shot(pg, n):
    ok = pg.get_by_role("button", name="OK", exact=True)
    if await ok.count(): await ok.first.click(); await pg.wait_for_timeout(500)
    await pg.screenshot(path=f"{OUT}/w7l4_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, camp: e.paths.map(p => p.pointAt(1)), start: e.paths.map(p => p.pointAt(0)), open: e.riftOpened, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Shifting Sands: 7 waves, 760 crystals, two roads, the Ion Beam offered", info['id'] == 'w7-l4' and info['waves'] == 7 and info['crystals'] == 760 and info['n'] == 2 and info['last'] == 'ion', info)
    c, st = info['camp'], info['start']; ck("both roads leave one rift (open from the start) and end at the camp", all(abs(q[0][k] - q[1][k]) < 2 for q in (c, st) for k in 'xy') and info['open'] == [True, True])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /shifting_sands/.test(n))")
    ck("its own painting is wired and loaded", 'shifting_sands' in info['bd'] and loaded); ck("health and Chrono harm match the Lab file", info['bal'] == WAVES['balance'] and info['tp'] == WAVES['trapPower'], [info['bal'], info['tp']])
    ck("no sideways scroll", not info['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Ion Beam", any('Ion' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Ion' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      const cen = (p) => [p.points.reduce((a, q) => a + q[0], 0) / p.points.length, p.points.reduce((a, q) => a + q[1], 0) / p.points.length];
      return { road: [0, 1].map(k => at(k, .5, 'archer')), no: e.level.noBuildPolys.filter(p => /No tower/.test(p.label)).map(p => ({ label: p.label, ...f(...cen(p), 'archer') })), trap: [0, 1].map(k => at(k, .5, 'shocktrap')), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on either road", not any(x['valid'] for x in pl['road']), pl['road'])
    ck("no tower on the sand pit or the sunken floor, with its message", len(pl['no']) == 2 and all(not x['valid'] and x['label'] in x['reason'] for x in pl['no']), pl['no'])
    ck("a Shock Trap is fine on both roads", all(x['valid'] for x in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w in (0, 1, 2, 6):
      live = await pg.evaluate(LIVE, [w, False]); ck(f"Wave {w + 1} on Normal is the Lab's Normal list, on both roads", live['t'] == counts(WAVES['wavesNormal'])[w] and set(live['p']) == {'0', '1'}, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [5, False]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    await pg.evaluate(CLEAR); await pg.evaluate("""() => { const e = window.__eng; let i = 0; const T = ['sandwraith', 'shadowtwin', 'gildedbeetle', 'glyphwisp'];
      for (const k of [0, 1]) for (const s of [.05, .15, .3, .4, .5, .6, .7, .8, .9, .96]) { e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); e.spawnCreature(T[i++ % 4], 1, s, 0, false, k); e.creatures[e.creatures.length - 1].speed = 0; } }""")
    await pg.wait_for_timeout(500); await shot(pg, 'lineup')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    for d, key in (('Easy', 'wavesEasy'), ('Hard', 'waves')):
      pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff=d)
      live = await pg.evaluate(LIVE, [6, True]); ck(f"{d} fights its own list", live['t'] == counts(WAVES[key])[6], live); await pg.context.close()

HIT = """() => { const e = window.__eng, c = window.__c.g; const hit = (t, s) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: s }); return Math.round(h - c.hp); };
  return Object.fromEntries([['physical', 'rocket'], ['laser', 'laser'], ['electric', 'tesla'], ['arrow', 'archer'], ['acid', 'gammaray'], ['frost', 'cryo'], ['true', 'meteor']].map(k => [k[0], hit(...k)])); }"""
HITS = """async (a) => { const e = window.__eng, C = window.__c, o = e.damageCreature, log = []; const name = (c) => Object.keys(C).find(k => C[k] === c); const c0 = e.clock;
  e.damageCreature = function (c, dmg, opt) { const h = c.hp; const r = o.call(this, c, dmg, opt); log.push([opt && opt.source, name(c), Math.round(dmg), Math.round(h - c.hp), +(e.clock - c0).toFixed(2)]); return r; };
  await new Promise(r => setTimeout(r, a)); e.damageCreature = o; return log; }"""
async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff='Normal')
    await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'sandwraith', .3]); r = await pg.evaluate(HIT)
    ck("sand: only light and true damage hurt a wraith", r['laser'] == r['true'] == 100 and all(r[k] == 0 for k in ('physical', 'electric', 'arrow', 'acid', 'frost')), r); await pg.wait_for_timeout(120); await shot(pg, 'noharm')
    await pg.evaluate("() => { window.__c.g.solidT = 3; }"); r = await pg.evaluate(HIT); ck("solid: every hit counts", all(v == 100 for v in r.values()), r)
    await pg.wait_for_timeout(600); a = await pg.evaluate("() => [window.__c.g.solidT, window.__c.g.solidVis]"); await pg.wait_for_timeout(3600); z = await pg.evaluate("() => [window.__c.g.solidT, window.__c.g.solidVis]")
    ck("it is solid for 3 seconds, then sand again, with a soft change", 1.8 < a[0] < 3 and a[1] == 1 and z == [0, 0], [a, z])
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }")
    FIND = "(q) => { const e = window.__eng, out = []; for (let r = 90; r < 300 && out.length < 3; r += 15) for (let a = 0; a < 24; a++) { const x = q[0] + r * Math.cos(a * Math.PI / 12), y = q[1] + r * Math.sin(a * Math.PI / 12); if (e.evaluateFreePlacement(x, y, 'ion').valid && out.every(p => Math.hypot(p[0] * 1600 - x, p[1] * 900 - y) > 80)) { out.push([x / 1600, y / 900]); if (out.length === 3) break; } } return out; }"
    sp = await pg.evaluate(FIND, near)
    # Without light no tower fires at sand
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['w', 'sandwraith', .5]); await pg.evaluate(AT, ['archer', *sp[0]]); await pg.evaluate(AT, ['rail', *sp[1]]); await pg.evaluate(AT, ['gammaray', *sp[2]])
    log = await pg.evaluate(HITS, 2500); ck("an Archer, a Rail and a Gamma Ray do not fire at sand", not log and not await pg.evaluate("() => window.__eng.projectiles.length"), log[:5])
    # With an Ion Beam they do
    await pg.evaluate("() => { const e = window.__eng; e.defenders = e.defenders.filter(d => d.type !== 'gammaray'); }"); await pg.evaluate(AT, ['ion', *sp[2]]); log = await pg.evaluate(HITS, 4500); await shot(pg, 'ion')
    ion = [x for x in log if x[0] == 'ion']; oth = [x for x in log if x[0] in ('archer', 'rail')]
    ck("the Ion Beam holds the wraith, stronger each hit", len(ion) >= 4 and all(ion[i][2] > ion[i - 1][2] for i in range(1, min(len(ion), 7))) and ion[0][2] == 14, ion[:8]); ck("then the Archer and the Rail hit it for real", len(oth) >= 2 and all(x[3] > 0 for x in oth), oth[:6])
    # The beam holds; it hits a flier; it skips the glass spider
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['ion', *sp[2]]); await pg.evaluate(SPAWN, ['s', 'crystalspider', .5]); log = await pg.evaluate(HITS, 1800); ck("it never aims at a glass spider", not log, log[:4])
    await pg.evaluate(SPAWN, ['j', 'jettrooper', .5]); log = await pg.evaluate(HITS, 1800); ck("it hits a jet", len(log) >= 1 and all(x[1] == 'j' for x in log), log[:4]); await shot(pg, 'jet')
    lk = await pg.evaluate("() => window.__eng.level.lockedSpecs"); ck("Ion Storm, Gamma Burst and Arc Spear are locked here", lk == {'arclance': 'a', 'gammaray': 'a', 'ion': 'a'}, lk)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['ion', *sp[2], 'b']); await pg.evaluate(SPAWN, ['w', 'sandwraith', .5]); log = await pg.evaluate(HITS, 2500); await shot(pg, 'spear'); ck("Ion Spear starts at 36", log and log[0][2] == 36, log[:4])
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['ion', *sp[2], 'a'])
    for k, s in (('w', .5), ('x', .48), ('y', .49)): await pg.evaluate(SPAWN, [k, 'sandwraith', s])
    log = await pg.evaluate(HITS, 900); ck("Ion Storm (World 8) hops to two more", len({x[1] for x in log}) == 3, log[:4]); await shot(pg, 'storm')
    # The twin: hidden until a ring of light
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['archer', *sp[0]]); await pg.evaluate(SPAWN, ['t', 'shadowtwin', .5]); log = await pg.evaluate(HITS, 2000); await shot(pg, 'twin_hidden'); al = await pg.evaluate("() => window.__c.t.camoVisAlpha"); ck("a hidden twin is faint and is not hit", not log and al < .5, [log[:3], al])
    await pg.evaluate(AT, ['lens', *sp[1]]); log = await pg.evaluate(HITS, 2500); await shot(pg, 'twin_seen'); al = await pg.evaluate("() => window.__c.t.camoVisAlpha"); ck("in a ring of light it is plain and is hit", len(log) >= 2 and al > .95, [log[:3], al])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.t; c.hp = 1; c.maxHp = 280; e.damageCreature(c, 50, { damageType: 'physical', source: 'rocket' }); return e.creatures.filter(x => x.alive && x.type === 'glyphwisp').map(x => [Math.round(x.lane), x.pathIdx]); }""")
    ck("a beaten twin leaves two wisps on its own road", len(r) == 2 and r[0][0] != r[1][0], r); await pg.wait_for_timeout(200); await shot(pg, 'twin_split')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff='Easy', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['ion', *sp[2]]); await pg.evaluate(AT, ['archer', *sp[0]]); await pg.evaluate(SPAWN, ['t', 'shadowtwin', .5]); log = await pg.evaluate(HITS, 2000); await pg.evaluate(SPAWN, ['w', 'sandwraith', .47]); await pg.wait_for_timeout(700); await shot(pg, 'calm')
    ck("Easy: a twin is plain to see and can be hit with no ring of light", any(x[0] == 'archer' for x in log), log[:3]); ck("Reduced Motion draws with no error", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=4, diff='Normal'); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A gold beetle will lead'), t[:120]); await shot(pg, 'scout')
    fits = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", fits[0] >= 0 and fits[1] <= fits[2] + 1, fits)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks why, with an open sentence", qt.strip() == 'Why must you plan for more beasts than you see? A shadow twin ...', qt); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-splits"]'); await pg.wait_for_timeout(700); await shot(pg, 'why_done'); await pg.wait_for_timeout(4000)
    gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0)
    ck("console clean with the card", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
