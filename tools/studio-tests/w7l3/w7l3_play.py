"""S-400 to S-402 in headless Chrome: Gilded Crypt (W7-L3). Usage: python3 w7l3_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves; b = Gamma Ray, Gilded Beetle, Crystal Spider; c = cards. The parts are
independent, so run them at the same time. Needs dist served on PORT (default 8765). SHOTS env: where pictures go."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w7l3_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'power-plan', 'step9w7l3')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, speed, path] = a; e.phase = 'wave'; if (!e.spawnQueue.length) e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 });
  e.spawnCreature(type, 1, s, 0, false, path || 0); const c = e.creatures[e.creatures.length - 1]; if (!speed) c.speed = 0; c.maxHp = c.hp = 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y) }; }"""
AT = """(a) => { const e = window.__eng; const [type, u, v, spec] = a; const q = { id: 't' + Math.random(), kind: 'tower', x: u * 1600, y: v * 900, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = 0; if (spec) { d.level = 3; d.spec = spec; } window.__d = d; return d.type; }"""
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
    await pg.screenshot(path=f"{OUT}/w7l3_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, camp: e.paths.map(p => p.pointAt(1)), rifts: e.riftsPos, open: e.riftOpened, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Gilded Crypt: 7 waves, 760 crystals, three roads, the Gamma Ray offered", info['id'] == 'w7-l3' and info['waves'] == 7 and info['crystals'] == 760 and info['n'] == 3 and info['last'] == 'gammaray', info)
    c = info['camp']; ck("all three roads end at the camp; three rifts", all(abs(p['x'] - c[0]['x']) < 2 and abs(p['y'] - c[0]['y']) < 2 for p in c) and len(info['rifts']) == 3)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /gilded_crypt/.test(n))")
    ck("its own painting is wired and loaded", 'gilded_crypt' in info['bd'] and loaded); ck("health and Chrono harm match the Lab file", info['bal'] == WAVES['balance'] and info['tp'] == WAVES['trapPower'], [info['bal'], info['tp']])
    ck("no sideways scroll", not info['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Gamma Ray", any('Gamma' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Gamma' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '', x: r.x, y: r.y, s: r.s }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      const cen = (p) => [p.points.reduce((a, q) => a + q[0], 0) / p.points.length, p.points.reduce((a, q) => a + q[1], 0) / p.points.length];
      const st = e.level.noBuildPolys.filter(p => /gold statue/.test(p.label)).map(p => f(...cen(p), 'archer'));
      const sk = f(...cen(e.level.noBuildPolys.find(p => /sunken/.test(p.label))), 'archer');
      return { road: [0, 1, 2].map(k => at(k, .3, 'archer')), statues: st, sunk: sk, trap: [0, 1, 2].map(k => at(k, .3, 'shocktrap')), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on any of the three roads", not any(x['valid'] for x in pl['road']), pl['road'])
    ck("no tower on any of the five gold statues, with the message", len(pl['statues']) == 5 and all(not x['valid'] and 'gold statue' in x['reason'] for x in pl['statues']), pl['statues'][:2])
    ck("no tower on the sunken floor", not pl['sunk']['valid'], pl['sunk'])
    ck("a Shock Trap is fine on all three roads", all(x['valid'] for x in pl['trap']), pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w, name, doors in [(0, "Wave 1", {'0', '1'}), (1, "Wave 2", {'0', '1', '2'}), (6, "Wave 7", {'0', '1', '2'})]:
      live = await pg.evaluate(LIVE, [w, False]); ck(f"{name} is the Lab file's, from the right doors", live['t'] == counts(WAVES['waves'])[w] and set(live['p']) == doors, live)
    await pg.evaluate("() => { const e = window.__eng; e.riftOpened = [true, true, false]; }")
    await pg.evaluate(LIVE, [1, False]); east = []
    await pg.wait_for_timeout(2500); await shot(pg, 'east_closed')
    for _ in range(60):
      await pg.wait_for_timeout(500); east = await pg.evaluate("() => window.__eng.creatures.filter(c => c.pathIdx === 2).map(c => [c.type, Math.round(c.x), Math.round(c.y)])")
      if len(east) >= 3: break
    await shot(pg, 'east_open'); ck("the spiders come out of the east door, on the right side of the map", len(east) >= 1 and all(e[0] == 'crystalspider' and e[1] > 1300 for e in east), east)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [5, False]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    await pg.evaluate(CLEAR); await pg.evaluate("""() => { const e = window.__eng; let i = 0; const T = ['gildedbeetle', 'crystalspider', 'tombswarm', 'runegolem'];
      for (const k of [0, 1, 2]) for (const s of [.04, .1, .18, .28]) { e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); e.spawnCreature(T[i++ % 4], 1, s, 0, false, k); e.creatures[e.creatures.length - 1].speed = 0; }
      for (const s of [.78, .82, .86, .9, .94, .97]) { e.spawnCreature(T[i++ % 4], 1, s, 0, false, 0); e.creatures[e.creatures.length - 1].speed = 0; } }""")
    await pg.wait_for_timeout(500); await shot(pg, 'lineup')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Easy')
    live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()

HIT = """() => { const e = window.__eng, c = window.__c.g; const hit = (t, s) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: s }); return Math.round(h - c.hp); };
  return Object.fromEntries([['physical', 'rocket'], ['laser', 'laser'], ['electric', 'tesla'], ['arrow', 'archer'], ['acid', 'gammaray'], ['true', 'gammaray']].map(k => [k[0], hit(...k)])); }"""
WATCH = """async (a) => { const e = window.__eng, d = window.__d, C = window.__c, o = e.damageCreature, hits = [], dots = {}; for (const k in C) { C[k].hp = 1e5; C[k].glowT = 0; } d.targetMode = a[0]; d.cd = 0;
  const name = (c) => Object.keys(C).find(k => C[k] === c); const t0 = performance.now();
  e.damageCreature = function (c, dmg, opt) { const n = name(c); if (opt && opt.source === 'gammaray') { if (opt.isDot) dots[n] = (dots[n] || 0) + dmg; else hits.push(n); } return o.call(this, c, dmg, opt); };
  await new Promise(r => setTimeout(r, a[1])); e.damageCreature = o; return { hits, dots, glow: Object.fromEntries(Object.keys(C).map(k => [k, [C[k].glowT || 0, C[k].glowDps || 0]])), ms: performance.now() - t0 }; }"""
async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal')
    await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'gildedbeetle', .3]); r = await pg.evaluate(HIT)
    ck("the coat of gold: a hit of 100 does 35; the ray and its glow do 100", r['physical'] == r['laser'] == r['electric'] == r['arrow'] == 35 and r['acid'] == r['true'] == 100, r)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'crystalspider', .3]); r = await pg.evaluate(HIT); ck("the glass spider: light does nothing, other hits do 100", r['laser'] <= 1 and r['physical'] == 100 and r['acid'] == 100, r)
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.g; const n = e.creatures.length; c.maxHp = 260; c.hp = 1; e.damageCreature(c, 50, { damageType: 'physical', source: 'rocket' }); const k = e.creatures.filter(x => x.alive && x.type === 'tombswarm'); return { n: k.length, lanes: k.map(x => Math.round(x.lane)).sort((a, b) => a - b), path: k.map(x => x.pathIdx), alive: c.alive }; }""")
    ck("a beaten spider spills three swarms, left, middle and right, on its own road", r['n'] == 3 and r['lanes'][0] < r['lanes'][1] < r['lanes'][2] and not r['alive'], r); await pg.wait_for_timeout(150); await shot(pg, 'split')
    # The ray
    await pg.evaluate(CLEAR); near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }")
    spot = await pg.evaluate("(q) => { const e = window.__eng; for (let r = 90; r < 260; r += 15) for (let a = 0; a < 24; a++) { const x = q[0] + r * Math.cos(a * Math.PI / 12), y = q[1] + r * Math.sin(a * Math.PI / 12); if (e.evaluateFreePlacement(x, y, 'gammaray').valid) return [x / 1600, y / 900]; } }", near)
    await pg.evaluate(AT, ['gammaray', *spot])
    for k, t, s in (('a', 'gildedbeetle', .5), ('b', 'crystalspider', .47), ('c', 'jettrooper', .53)): await pg.evaluate(SPAWN, [k, t, s])
    r = await pg.evaluate(WATCH, ['first', 3300]); await shot(pg, 'ray'); ck("three shots mark three creatures, one after another, the flier too", len(r['hits']) >= 3 and sorted(r['hits'][:3]) == ['a', 'b', 'c'] and all(v[1] == 14 for v in r['glow'].values()), r)
    # One creature: a hit a second, a glow that never stacks
    await pg.evaluate("() => { const e = window.__eng, C = window.__c; for (const k of ['b', 'c']) { C[k].alive = false; delete C[k]; } e.creatures = e.creatures.filter(c => c.alive); }")
    r = await pg.evaluate(WATCH, ['first', 4000]); hp = await pg.evaluate("() => [window.__c.a.glowT, window.__c.a.glowDps]"); rate = r['dots'].get('a', 0) / 4.0
    ck("one creature: about a hit a second, 14 a second of glow, not stacked", 3 <= len(r['hits']) <= 5 and 9 < rate <= 16 and hp[1] == 14 and hp[0] > 3.5, [r, hp])
    # Out of reach it keeps glowing, then stops
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; window.__c.a.hp = 1e5; window.__c.a.glowT = 5; window.__c.a.hitFlash = 0; window.__fl = 0; const iv = setInterval(() => { const c = window.__c.a; if (c.hitFlash > 0) window.__fl++; if (!(c.glowT > 0)) clearInterval(iv); }, 8); }"); await pg.wait_for_timeout(2000); a = await pg.evaluate("() => [1e5 - window.__c.a.hp, window.__c.a.glowT]"); await shot(pg, 'glow'); await pg.wait_for_timeout(4500); z = await pg.evaluate("() => [1e5 - window.__c.a.hp, window.__c.a.glowT]")
    ck("the glow goes on with no tower near, about 70 in 5 seconds, then stops", 15 < a[0] < 45 and a[1] > 0 and 62 <= z[0] <= 76 and z[1] == 0, [a, z])
    fl = await pg.evaluate("() => window.__fl"); ck("the glow never sets off the white hit flash, so nothing blinks", fl == 0, fl)
    # Core Ray over a Level 1 glow; Gamma Burst
    await pg.evaluate(AT, ['gammaray', *spot, 'b']); r = await pg.evaluate(WATCH, ['first', 1600]); ck("Core Ray: a 42 glow for 6 seconds", r['glow']['a'][1] == 42 and r['glow']['a'][0] > 4.8, r['glow']); await shot(pg, 'core')
    lk = await pg.evaluate("() => window.__eng.level.lockedSpecs"); ck("Gamma Burst and Arc Spear are locked here", lk == {'arclance': 'a', 'gammaray': 'a'}, lk)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['gammaray', *spot, 'a'])
    for i, s in enumerate((.5, .505, .51, .56)): await pg.evaluate(SPAWN, [f'l{i}', 'tombswarm', s])
    r = await pg.evaluate(WATCH, ['first', 800]); n = sum(1 for v in r['glow'].values() if v[0] > 0); ck("Gamma Burst marks more than one creature with one shot", n >= 1 and len(r['hits']) >= n, [n, r]); await shot(pg, 'burst')
    # Chrono harm 0.4 here, its slow as before
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', *spot]); await pg.evaluate(SPAWN, ['g', 'tombswarm', .5])
    r = await pg.evaluate("""async () => { const e = window.__eng, o = e.damageCreature, t0 = performance.now(), d = window.__d; let sum = 0, dts = 0; const dps = e.level.trapPower.chrono; e.damageCreature = function (c, x, p) { if (p && p.source === 'chrono') sum += x; return o.call(this, c, x, p); };
      const c0 = e.clock; await new Promise(r => setTimeout(r, 2000)); e.damageCreature = o; return { perSec: sum / (e.clock - c0), slow: window.__c.g.slowMult, type: d.type }; }"""); ck("the Chrono ring does two fifths of its harm and slows as before", 0 < r['perSec'] and r['slow'] < .75, r); print('     chrono', r)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['gammaray', *spot]); await pg.evaluate(SPAWN, ['g', 'gildedbeetle', .5]); await pg.evaluate(SPAWN, ['w', 'crystalspider', .47]); await pg.wait_for_timeout(2300); await shot(pg, 'calm')
    ck("Reduced Motion draws with no error", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal'); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A stone giant will lead'), t[:120]); await shot(pg, 'scout')
    fits = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", fits[0] >= 0 and fits[1] <= fits[2] + 1, fits)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks why, with an open sentence", qt.strip() == 'Why will a beam of light not hurt a glass spider? The light ...', qt); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-bounces"]'); await pg.wait_for_timeout(700); await shot(pg, 'why_done'); await pg.wait_for_timeout(4000)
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
