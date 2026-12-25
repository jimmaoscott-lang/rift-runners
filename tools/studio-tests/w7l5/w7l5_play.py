"""S-437 to S-439 in headless Chrome: Keeper Throne (W7-L5). Usage: python3 w7l5_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves, badges; b = Phase Sniper, Vault Drake, the Vault Keeper and Sand Form; c = cards and
the Rift Seal; s = the Rift Seal alone (already part of c). The parts are independent, so run them at the same time. Needs dist served on PORT (default 8765). SHOTS env: where
pictures go."""
import asyncio, sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w7l5_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'power-plan', 'step9w7l5')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, speed, path] = a; e.phase = 'wave'; if (!e.spawnQueue.length) e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 });
  e.spawnCreature(type, 1, s, 0, false, path || 0); const c = e.creatures[e.creatures.length - 1]; if (!speed) c.speed = 0; c.maxHp = c.hp = a[5] || 100000; window.__c[key] = c; return { x: Math.round(c.x), y: Math.round(c.y) }; }"""
AT = """(a) => { const e = window.__eng; const [type, u, v, spec] = a; const q = { id: 't' + Math.random(), kind: 'tower', x: u * 1600, y: v * 900, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = .4; if (spec) { d.level = 3; d.spec = spec; } window.__d = d; return d.type; }"""
def counts(ws, final=False):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']:
      if g.get('finalOnly') and not final: continue
      t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
LIVE = """(a) => { const e = window.__eng; const [wave, locks] = a; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = wave; e.phase = 'build'; e.locksReady = locks; e.sealDone = true; e.shakeTimer = 0; e.startNextWave();
  const t = {}, p = {}; for (const q of e.spawnQueue) { t[q.type] = (t[q.type] || 0) + 1; p[q.path] = (p[q.path] || 0) + 1; } return { t, p, shake: e.shakeTimer, line: e.riftOpenLineAt, final: e.finalWave }; }"""
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def shot(pg, n):
    ok = pg.get_by_role("button", name="OK", exact=True)
    if await ok.count(): await ok.first.click(); await pg.wait_for_timeout(500)
    await pg.screenshot(path=f"{OUT}/w7l5_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

HIT = """() => { const e = window.__eng, c = window.__c.g; const hit = (t, s) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: s }); return Math.round(h - c.hp); };
  return Object.fromEntries([['physical', 'rocket'], ['laser', 'laser'], ['electric', 'tesla'], ['arrow', 'archer'], ['acid', 'gammaray'], ['frost', 'cryo'], ['true', 'meteor']].map(k => [k[0], hit(...k)])); }"""
HITS = """async (a) => { const e = window.__eng, C = window.__c, o = e.damageCreature, log = []; const name = (c) => Object.keys(C).find(k => C[k] === c); const c0 = e.clock;
  e.damageCreature = function (c, dmg, opt) { const h = c.hp; const r = o.call(this, c, dmg, opt); log.push([opt && opt.source, name(c), Math.round(dmg), Math.round(h - c.hp), +(e.clock - c0).toFixed(2)]); return r; };
  await new Promise(r => setTimeout(r, a)); e.damageCreature = o; return log; }"""
async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, rifts: e.riftsPos.length, bal: L.balance, tp: L.trapPower, bd: L.backdropImage, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Keeper Throne: 7 waves, 880 crystals, one road, one rift, the Phase Sniper offered", info['id'] == 'w7-l5' and info['waves'] == 7 and info['crystals'] == 880 and info['n'] == 1 and info['rifts'] == 1 and info['last'] == 'phasesniper', info)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /keeper_throne/.test(n))")
    ck("its own painting is wired and loaded", 'keeper_throne' in info['bd'] and loaded); ck("health and Chrono harm match the Lab file", info['bal'] == WAVES['balance'] and info['tp'] == WAVES['trapPower'], [info['bal'], info['tp']])
    ck("no sideways scroll", not info['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Phase Sniper", any('Sniper' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Sniper' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const at = (s, t) => { const p = e.paths[0].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      return { road: at(.5, 'archer'), steps: f(.42, .18, 'archer'), floor: f(.2, .7111, 'archer'), wall: f(.8, .07, 'archer'), trap: at(.5, 'shocktrap'), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on the road or the wall", not pl['road']['valid'] and not pl['wall']['valid'], [pl['road'], pl['wall']])
    ck("no tower on the throne steps or the sunken floor, with its message", 'throne steps' in pl['steps']['reason'] and 'sunken floor' in pl['floor']['reason'], [pl['steps'], pl['floor']])
    ck("a Shock Trap is fine on the road", pl['trap']['valid'], pl['trap']); bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)
    for w, locks in ((0, False), (2, False), (4, False), (6, False), (6, True)):
      live = await pg.evaluate(LIVE, [w, locks]); ck(f"Wave {w + 1}{' with full locks' if locks else ''} on Normal is the Lab's Normal list{', the Keeper only with full locks' if w == 6 else ''}", live['t'] == counts(WAVES['wavesNormal'], locks)[w] and bool(live['final']) == locks, live)
    await pg.evaluate(CLEAR); await pg.evaluate(LIVE, [6, True]); await pg.wait_for_timeout(12500); await shot(pg, 'waves')
    # the Keeper on the steps and beside the lamp: the badges stay clear of its name bar
    for s, n in ((.04, 'steps'), (.97, 'camp')):
      await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'vaultkeeper', s]); await pg.wait_for_timeout(500); await shot(pg, 'badge_' + n)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    for d, key in (('Easy', 'wavesEasy'), ('Hard', 'waves')):
      pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff=d)
      live = await pg.evaluate(LIVE, [6, True]); ck(f"{d} fights its own list", live['t'] == counts(WAVES[key], True)[6], live); await pg.context.close()

FIND = "(q) => { const e = window.__eng, out = []; for (let r = 90; r < 340 && out.length < 4; r += 15) for (let a = 0; a < 24; a++) { const x = q[0] + r * Math.cos(a * Math.PI / 12), y = q[1] + r * Math.sin(a * Math.PI / 12); if (e.evaluateFreePlacement(x, y, 'ion').valid && out.every(p => Math.hypot(p[0] * 1600 - x, p[1] * 900 - y) > 80)) { out.push([x / 1600, y / 900]); if (out.length === 4) break; } } return out; }"
K = "() => { const c = window.__c.k; return { sandT: +(c.sandT || 0).toFixed(2), sandVis: +(c.sandVis || 0).toFixed(2), solidT: +(c.solidT || 0).toFixed(2), used: c.summonsUsed, hp: Math.round(c.hp) }; }"
async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal'); await pg.wait_for_timeout(500)
    near = await pg.evaluate("() => { const q = window.__eng.paths[0].pointAt(.5); return [q.x, q.y]; }"); sp = await pg.evaluate(FIND, near)
    # the drake
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultdrake', .5]); r = await pg.evaluate(HIT)
    ck("drake: only light and true damage hurt it", r['laser'] == r['true'] == 100 and all(r[k] == 0 for k in ('physical', 'electric', 'arrow', 'acid', 'frost')), r)
    ck("the drake flies", await pg.evaluate("() => window.__eng.isFlying(window.__c.g)"))
    for i in (0, 1): await pg.evaluate(AT, ['archer', *sp[i]])
    log = await pg.evaluate(HITS, 2000); ck("Archers do not fire at it", not log, log[:3])
    await pg.evaluate(AT, ['ion', *sp[2]]); log = await pg.evaluate(HITS, 3500); await shot(pg, 'drake_ion'); ck("once the Ion Beam holds it, Archers hit it", any(x[0] == 'archer' and x[3] > 0 for x in log), log[:4])
    # the sniper: sand, coat, shell, hidden, no ring for others
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', *sp[0]]); await pg.evaluate(SPAWN, ['g', 'vaultdrake', .5]); log = await pg.evaluate(HITS, 4300); await shot(pg, 'sniper_drake')
    ck("the Phase Sniper hits the drake for 41, about every 1.8 seconds", 2 <= len(log) <= 3 and all(x[0] == 'phasesniper' and x[3] == 41 for x in log) and 1.6 < log[1][4] - log[0][4] < 2.1, log)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', *sp[0]]); await pg.evaluate(AT, ['archer', *sp[1]]); await pg.evaluate(SPAWN, ['t', 'shadowtwin', .5]); log = await pg.evaluate(HITS, 4000); al = await pg.evaluate("() => window.__c.t.camoVisAlpha"); await shot(pg, 'sniper_twin')
    ck("it hits a hidden twin with no ring of light; the Archer does not, and the twin stays faint", log and all(x[0] == 'phasesniper' for x in log) and al < .5, [log[:3], al])
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', *sp[0], 'b']); await pg.evaluate(SPAWN, ['k', 'vaultkeeper', .5]); log = await pg.evaluate(HITS, 2300); await shot(pg, 'void')
    ck("Void Round: 154 on the Keeper, nothing taken off by the coat or the shell", log and log[0][2] == log[0][3] == 154, log[:3])
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', *sp[0], 'a'])
    for k, s in (('w', .5), ('x', .515), ('y', .53), ('z', .545)): await pg.evaluate(SPAWN, [k, 'vaultguardian', s])
    log = await pg.evaluate(HITS, 900); ck("Ghost Round (World 8): one shot, no more than three beasts, 88 on the first", 1 <= len(log) <= 3 and log[0][2] == 88, log); await shot(pg, 'ghost')
    lk = await pg.evaluate("() => window.__eng.level.lockedSpecs"); ck("Ghost Round, Ion Storm, Gamma Burst and Arc Spear are locked here", lk == {'arclance': 'a', 'gammaray': 'a', 'ion': 'a', 'phasesniper': 'a'}, lk)
    lim = await pg.evaluate("() => { const e = window.__eng; e.defenders = [0,1,2].map(() => ({ type: 'phasesniper' })); const t = e.getDefenderLimitToast('phasesniper'); e.defenders = []; return t; }"); ck("at most 3, with a message", lim == 'You can have 3 Phase Snipers at a time. Sell one to move it.', lim)
    # the Keeper and Sand Form
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'vaultkeeper', .5]); r = await pg.evaluate(HIT)
    ck("the Keeper: 55% coat, the shell halves plain hits; a blast, light and zaps pass the shell; true damage passes both", r['laser'] == 45 and r['electric'] == 45 and r['physical'] == 45 and r['frost'] < 45 and 22 <= r['arrow'] <= 23 and r['true'] == 100, r)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'vaultkeeper', .5, 0, 0, 4400]); await pg.wait_for_timeout(400); await shot(pg, 'keeper'); a = await pg.evaluate(K)
    await pg.evaluate("() => { window.__c.k.hp = 4400 * .65; window.__c.g = window.__c.k; }"); await pg.wait_for_timeout(300); m = await pg.evaluate(K); await pg.wait_for_timeout(600); f = await pg.evaluate(K); await shot(pg, 'sand')
    ck("under two thirds it turns to sand, with a slow fade", a['used'] == 0 and m['used'] == 1 and 0 < m['sandVis'] < 1 and f['sandVis'] == 1, [a, m, f])
    r = await pg.evaluate(HIT.replace('window.__c.g', 'window.__c.k')); ck("while it is sand only light and true damage hurt it", r['laser'] == 45 and r['true'] == 100 and all(r[k] == 0 for k in ('physical', 'electric', 'arrow', 'acid', 'frost')), r)
    await pg.evaluate(AT, ['archer', *sp[1]]); log = await pg.evaluate(HITS, 900); ck("an Archer waits while it is sand", not log, log[:3])
    await pg.wait_for_timeout(1900); z = await pg.evaluate(K); await pg.wait_for_timeout(700); y = await pg.evaluate(K); log = await pg.evaluate(HITS, 1500); ck("after 3 seconds it is solid gold again and the Archer hits it", z['sandT'] == 0 and y['sandVis'] == 0 and y['used'] == 1 and log, [z, y, log[:2]])
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.projectiles = []; }"); await pg.evaluate(AT, ['ion', *sp[2]]); await pg.evaluate(AT, ['archer', *sp[1]]); await pg.evaluate("() => { window.__c.k.hp = 4400 * .32; }")
    log = await pg.evaluate(HITS, 1700); q = await pg.evaluate(K); await shot(pg, 'solid'); ck("under one third again; an Ion Beam hit makes it solid at once and the Archer hits it", q['used'] == 2 and q['solidT'] > 0 and any(x[0] == 'archer' and x[3] > 0 for x in log), [q, log[:4]])
    await pg.evaluate("() => { window.__eng.defenders = []; window.__c.k.hp = 4400 * .1; }"); await pg.wait_for_timeout(3600); w = await pg.evaluate(K); ck("no third time", w['used'] == 2 and w['sandT'] == 0, w)
    await pg.evaluate("() => { const e = window.__eng, c = window.__c.k; c.hp = 1; window.__txt = []; const o = e.spawnFloatingText.bind(e); e.spawnFloatingText = (...a) => { window.__txt.push(a[2]); return o(...a); }; e.damageCreature(c, 9999, { damageType: 'laser', source: 'ion' }); }"); await pg.wait_for_timeout(350); await shot(pg, 'falls')
    tx = await pg.evaluate("() => [window.__c.k.alive, window.__txt]"); ck("it can be beaten: THE KEEPER FALLS!", not tx[0] and 'THE KEEPER FALLS!' in tx[1], tx)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'vaultkeeper', .45]); await pg.evaluate(SPAWN, ['d', 'vaultdrake', .4]); await pg.evaluate(SPAWN, ['s', 'sandwraith', .37]); await pg.evaluate(SPAWN, ['v', 'vaultguardian', .52]); await pg.evaluate(AT, ['phasesniper', *sp[0]]); await pg.evaluate(AT, ['ion', *sp[2]]); await pg.wait_for_timeout(700); await shot(pg, 'lineup')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['phasesniper', *sp[0]]); await pg.evaluate(SPAWN, ['k', 'vaultkeeper', .5, 0, 0, 4400]); await pg.evaluate(SPAWN, ['d', 'vaultdrake', .45]); await pg.evaluate("() => { window.__c.k.hp = 4400 * .65; }"); await pg.wait_for_timeout(900); await shot(pg, 'calm')
    ck("Reduced Motion draws Sand Form with no error and no loose grains", not errs_of(pg) and await pg.evaluate("() => !window.__c.k.sandGrains && window.__c.k.sandVis === 1"), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal'); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A sand wraith or two will lead'), t[:120]); await shot(pg, 'scout')
    FIT = "() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"
    fits = await pg.evaluate(FIT); ck("the card fits the screen", fits[0] >= 0 and fits[1] <= fits[2] + 1, fits)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks why, with an open sentence", qt.strip() == 'Why will you not see a wisp without a ring of light? It is ...', qt); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-hidden"]'); await pg.wait_for_timeout(4700)
    gi = pg.locator('[data-testid="scout-report-got-it"]')
    if await gi.count(): await gi.first.click(); await pg.wait_for_timeout(500)
    ck("the card closes after the right answer", await card.count() == 0); ck("console clean with the card", not errs_of(pg), errs_of(pg)[:4])
    # the Intel cards
    it = pg.get_by_role('button', name=re.compile('Intel'))
    if await it.count():
      await it.first.click(); await pg.wait_for_timeout(700); t = await txt(pg.locator('[role=dialog]').first) or await pg.evaluate("() => document.body.innerText")
      ck("Rift Intel shows the Keeper and the Drake", 'Vault Keeper' in t and 'Vault Drake' in t, t[:160]); await shot(pg, 'intel')
    await pg.context.close()
    await part_s(b)

async def part_s(b):
    # the Rift Seal alone (part s): works as soon as S-435 is in
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal'); await pg.wait_for_timeout(600)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.locksReady = true; e.wave = 6; e.phase = 'between'; e.emitSnapshot(); }"); await pg.wait_for_timeout(900)
    seal = pg.locator('[data-testid="rift-seal-open"]')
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
      await seal.click(); await pg.wait_for_timeout(1300); t = await txt(pg.locator('[data-testid="rift-seal-screen"]'))
      ck("the Seal is 'The Last Throne'", 'the last throne' in t.lower() and 'keeper stepped down' in t, t[:300]); await shot(pg, 'seal')
    ck("console clean with the Seal", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k, f in (('a', part_a), ('b', part_b), ('c', part_c), ('s', part_s)):
      if k in PARTS: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed ({PARTS}, {Wd}x{Ht})"); sys.exit(1 if bad else 0)
asyncio.run(main())
