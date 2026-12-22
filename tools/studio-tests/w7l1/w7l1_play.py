"""S-373 to S-375 in headless Chrome: Vault Gate (W7-L1). Usage: python3 -I w7l1_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves; b = Chrono Tower, Vault Guardian, Tomb Swarm; c = cards. The parts are
independent, so run them at the same time. Needs dist served on PORT (default 8765). SHOTS env: where pictures go."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w7l1_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'power-plan', 'step9w7l1')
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
    await pg.screenshot(path=f"{OUT}/w7l1_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, opened: e.riftOpened, bal: L.balance, bd: L.backdropImage, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Vault Gate: 7 waves, 760 crystals, two roads, the Chrono offered", info['id'] == 'w7-l1' and info['waves'] == 7 and info['crystals'] == 760 and info['n'] == 2 and info['last'] == 'chrono', info)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /vault_gate/.test(n))")
    ck("its own painting is wired and loaded", 'vault_gate' in info['bd'] and loaded); ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("no sideways scroll", not info['scrollX']); bt = await W.btns(pg); ck("the tower bar shows a Chrono button", any('Chrono' in x for x in bt))
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { road: [at(0, .3, 'archer'), at(1, .3, 'archer')], pool: [f(.4, .43, 'archer'), f(.55, .4, 'missile')], gate: f(.5, .08, 'archer'), trap: [at(0, .3, 'shocktrap'), at(1, .3, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on either road or the gate", not any(x['valid'] for x in pl['road'] + [pl['gate']]), [pl['road'], pl['gate']])
    ck("no tower on the sunken floor", all(not x['valid'] and 'sunken floor' in x['reason'] for x in pl['pool']), pl['pool'])
    ck("a Shock Trap is fine on both roads", all(x['valid'] for x in pl['trap'])); bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w, name in [(0, "Wave 1"), (1, "Wave 2"), (6, "Wave 7")]:
      live = await pg.evaluate(LIVE, [w, False]); ck(f"{name} is the Lab file's; no second rift burst, shake or warning", live['t'] == counts(WAVES['waves'])[w] and not live['shake'] and not live['line'] and len(live['p']) == 2, live)
    await pg.evaluate(LIVE, [1, False]); await pg.wait_for_timeout(9000); await shot(pg, 'fork')
    roads = await pg.evaluate("() => window.__eng.creatures.map(c => [c.type, c.pathIdx, Math.round(c.x)])")
    ck("creatures take the west and the east road", {r[1] for r in roads} == {0, 1}, roads[:8])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Easy')
    live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live); await pg.context.close()

async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal')
    await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultguardian', .62])
    r = await pg.evaluate("""() => { const e = window.__eng, c = window.__c.g, hit = (t, s) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: s }); return Math.round(h - c.hp); };
      return { rail: hit('rail', 'rail'), arrow: hit('arrow', 'archer'), light: hit('laser', 'laser'), fire: hit('fire', 'ember'), zap: hit('electric', 'tesla'), blast: hit('physical', 'rocket') }; }""")
    ck("the stone rule: Rail and arrows 0; light, fire and a zap 70; a blast 28", r == {'rail': 0, 'arrow': 0, 'light': 70, 'fire': 70, 'zap': 70, 'blast': 28}, r); await pg.wait_for_timeout(150); await shot(pg, 'stone')
    # Chrono: half speed for ground and air
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', .5, .62])
    lim = await pg.evaluate("() => { const e = window.__eng; e.defenders.push({ ...window.__d, id: 'x2' }); const t = e.getDefenderLimitToast('chrono'); e.defenders.pop(); return t; }")
    ck("at most 2 Chrono Towers, with a message", lim and '2 Chrono Towers' in lim, lim)
    at = await pg.evaluate("() => { const e = window.__eng, d = window.__d, p = e.paths[0]; let best = [1e9, 0]; for (let s = .3; s < .9; s += .005) { const q = p.pointAt(s), r = Math.hypot(q.x - d.pad.x, q.y - d.pad.y); if (r < best[0]) best = [r, s]; } return best; }")
    s0 = at[1]
    for k, t in [('m', 'stormmech'), ('j', 'jettrooper'), ('w', 'tombswarm')]: await pg.evaluate(SPAWN, [k, t, s0])
    await pg.wait_for_timeout(700)
    v = await pg.evaluate("() => { const c = window.__c; return Object.fromEntries(Object.keys(c).map(k => [k, [c[k].slowMult, c[k].slowTimer > 0, c[k].hp < 100000, (c[k].chronoTimer || 0) > 0]])); }")
    ck("half speed in the ring, ground and air, and a little harm", all(abs(x[0] - .5) < .001 and x[1] and x[2] and x[3] for x in v.values()), v); await shot(pg, 'ring')
    # Time Lock
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', .5, .62, 'a']); await pg.evaluate("() => { window.__d.freezeCd = 0.2; }"); await pg.evaluate(SPAWN, ['m', 'stormmech', s0]); await pg.evaluate(SPAWN, ['w', 'tombswarm', min(.95, s0 + .02)])
    await pg.wait_for_timeout(600); f = await pg.evaluate("() => { const c = window.__c.m; return [c.freezeTimer, c.timeLocked, window.__d.freezeCd]; }"); await shot(pg, 'timelock')
    ck("Time Lock stops time for a moment", 0 < f[0] <= 1.6 and f[1] is True and f[2] > 3, f)
    await pg.wait_for_timeout(2200); f = await pg.evaluate("() => { const c = window.__c.m; return [c.freezeTimer, c.timeLocked]; }"); ck("and lets go again", f[0] == 0 and not f[1], f)
    # Decay Field
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', .5, .62, 'b']); await pg.evaluate(SPAWN, ['w', 'tombswarm', s0])
    h = await pg.evaluate("async () => { const c = window.__c.w, e = window.__eng, t0 = e.clock, h0 = c.hp; let blink = 0; const iv = setInterval(() => { blink = Math.max(blink, c.hitFlash); }, 10); await new Promise(r => setTimeout(r, 2000)); clearInterval(iv); return [(h0 - c.hp) / (e.clock - t0), c.slowMult, blink]; }")
    ck("Decay Field: about 30 damage a second, 45% slower, no blinking", 26 <= h[0] <= 34 and h[2] == 0 and abs(h[1] - .55) < .001, h); await shot(pg, 'decay')
    await pg.evaluate(CLEAR)
    for i, (t, s) in enumerate([('vaultguardian', .56), ('tombswarm', .6), ('tombswarm', .612), ('tombswarm', .624), ('riotmech', .66), ('stormmech', .5)]): await pg.evaluate(SPAWN, [f'l{i}', t, s])
    await pg.evaluate(AT, ['chrono', .36, .72]); await pg.wait_for_timeout(700); await shot(pg, 'lineup')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['chrono', .5, .62, 'a']); await pg.evaluate(SPAWN, ['m', 'stormmech', s0]); await pg.wait_for_timeout(1500); await shot(pg, 'calm')
    ck("Reduced Motion draws a plain ring with no error", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    for wave, start, q, right in [(1, 'The storm brute pack', 'Why can the swarm pass the giants? The swarm is ...', 'fast'), (5, 'Rays will drift in', 'What will a ray do when no light shines on it?', 'hide')]:
      pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal'); await pg.wait_for_timeout(600)
      await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", wave); await pg.wait_for_timeout(900)
      card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]'))
      if wave == 1:
        ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith(start), t[:120]); await shot(pg, 'scout')
        fits = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", fits[0] >= 0 and fits[1] <= fits[2] + 1, fits)
        await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
        qt = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks why, with an open sentence", qt.strip() == q, qt); await shot(pg, 'why')
        await pg.click(f'[data-testid="scout-report-choice-{right}"]'); await pg.wait_for_timeout(700); await shot(pg, 'why_done'); await pg.wait_for_timeout(4000)
        gi = pg.locator('[data-testid="scout-report-got-it"]')
        if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
        ck("the card closes after the right answer", await card.count() == 0)
      ck("console clean with the cards", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
      if wave == 1: continue

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
