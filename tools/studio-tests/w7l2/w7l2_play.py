"""S-386 to S-388 in headless Chrome: Rune Hall (W7-L2). Usage: python3 w7l2_play.py WIDTH HEIGHT [PORT] [PARTS]
PARTS (default abc): a = map, placement, waves; b = Arc Lance, Rune Golem, Glyph Wisp; c = cards. The parts are
independent, so run them at the same time. Needs dist served on PORT (default 8765). SHOTS env: where pictures go."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PARTS = sys.argv[4] if len(sys.argv) > 4 else 'abc'
OUT = os.environ.get('SHOTS', '/tmp/w7l2_shots'); os.makedirs(OUT, exist_ok=True)
PP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'power-plan', 'step9w7l2')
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
    await pg.screenshot(path=f"{OUT}/w7l2_{n}_{Wd}.png")
async def txt(loc): return (await loc.inner_text()).replace('\n', ' ') if await loc.count() else ''

async def part_a(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal')
    await pg.wait_for_timeout(900); await shot(pg, 'open')
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, last: L.defenders[L.defenders.length - 1], n: e.paths.length, bal: L.balance, bd: L.backdropImage, camp: [e.paths[0].pointAt(1), e.paths[1].pointAt(1)], rifts: e.riftsPos, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("opens as Rune Hall: 7 waves, 760 crystals, two roads, the Arc Lance offered", info['id'] == 'w7-l2' and info['waves'] == 7 and info['crystals'] == 760 and info['n'] == 2 and info['last'] == 'arclance', info)
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /rune_hall/.test(n))")
    ck("its own painting is wired and loaded", 'rune_hall' in info['bd'] and loaded); ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("no sideways scroll", not info['scrollX']); bt = await W.btns(pg); ck("the tower bar or the Loadout offers the Arc Lance", any('Arc' in x for x in bt) or any('Loadout' in x for x in bt), [x for x in bt if 'Arc' in x])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '', x: r.x, y: r.y, s: r.s }; };
      const at = (k, s, t) => { const p = e.paths[k].pointAt(s); return f(p.x / 1600, p.y / 900, t); };
      const cen = (p) => [p.points.reduce((a, q) => a + q[0], 0) / p.points.length, p.points.reduce((a, q) => a + q[1], 0) / p.points.length];
      const st = e.level.noBuildPolys.filter(p => /rune stone/.test(p.label)).map(p => f(...cen(p), 'archer'));
      let c = null; for (let s = .02; s < .5 && !c; s += .004) for (let t = .02; t < .5 && !c; t += .004) { const a = e.paths[0].pointAt(s), b2 = e.paths[1].pointAt(t); if (Math.hypot(a.x - b2.x, a.y - b2.y) < 8) c = [a.x, a.y, s, t]; }
      return { road: [at(0, .3, 'archer'), at(1, .3, 'archer')], stones: st, sunk: f(.32, .78, 'archer'), cross: c, trap: [at(0, .3, 'shocktrap'), at(1, .3, 'shocktrap'), f((c[0] - 14) / 1600, c[1] / 900, 'shocktrap')], plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("no tower on either road", not any(x['valid'] for x in pl['road']), pl['road'])
    ck("no tower on any of the seven rune stones, with the message", len(pl['stones']) == 7 and all(not x['valid'] and 'rune stone' in x['reason'] for x in pl['stones']), pl['stones'][:2])
    ck("no tower on the sunken floor, with the message", not pl['sunk']['valid'] and 'sunken floor' in pl['sunk']['reason'], pl['sunk'])
    ck("a Shock Trap is fine on both roads and right beside the crossing", all(x['valid'] for x in pl['trap']), [pl['cross'], pl['trap']]); bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game", not bad, bad)
    # A trap on the crossing hurts creatures of both roads.
    await pg.evaluate(CLEAR); c = pl['cross']; tr = pl['trap'][2]
    await pg.evaluate("(q) => { const e = window.__eng, p = { id: 'tt', kind: 'trail', x: q.x, y: q.y, s: q.s, def: null }; e.pads.push(p); e.buildSel = 'shocktrap'; e.placeDefender(p, 'shocktrap'); }", tr)
    await pg.evaluate(SPAWN, ['w', 'tombswarm', c[2], False, 0]); await pg.evaluate(SPAWN, ['n', 'tombswarm', c[3], False, 1]); await pg.wait_for_timeout(1200)
    h = await pg.evaluate("() => [window.__c.w.hp, window.__c.n.hp]"); ck("a trap beside the crossing works for both roads", h[0] < 100000 and h[1] < 100000, h); await shot(pg, 'crossing')
    for w, name in [(0, "Wave 1"), (1, "Wave 2"), (6, "Wave 7")]:
      live = await pg.evaluate(LIVE, [w, False]); ck(f"{name} is the Lab file's, from both doors", live['t'] == counts(WAVES['waves'])[w] and len(live['p']) == 2, live)
    await pg.evaluate(LIVE, [5, False]); await pg.wait_for_timeout(9000); await shot(pg, 'waves')
    roads = await pg.evaluate("() => window.__eng.creatures.map(c => [c.type, c.pathIdx, Math.round(c.x)])")
    ck("creatures come from the west and the north door", {r[1] for r in roads} == {0, 1}, roads[:8])
    await pg.evaluate(CLEAR); await pg.evaluate("() => { const e = window.__eng; let i = 0; for (const s of [.8, .82, .84, .86, .88, .9, .93, .96]) { e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); e.spawnCreature(i++ % 2 ? 'vaultguardian' : 'tombswarm', 1, s, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; } }")
    await pg.wait_for_timeout(500); await shot(pg, 'lantern')
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Easy')
    live = await pg.evaluate(LIVE, [6, True]); ck("Easy fights its own list", live['t'] == counts(WAVES['wavesEasy'])[6], live)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'glyphwisp', .5]); v = await pg.evaluate("() => window.__eng.canTarget(window.__c.g)"); ck("on Easy a wisp can be aimed at with no ring of light", v is True); await pg.wait_for_timeout(500); await shot(pg, 'easy_wisp'); await pg.context.close()

HIT = """() => { const e = window.__eng, c = window.__c.g; const hit = (t, s) => { const h = c.hp; e.damageCreature(c, 100, { damageType: t, source: s }); return Math.round(h - c.hp); };
  const kinds = [['physical', 'rocket'], ['laser', 'laser'], ['fire', 'ember'], ['arrow', 'archer'], ['rail', 'rail']];
  c.runeDown = 0; const up = kinds.map(k => hit(...k)); const zap = hit('electric', 'tesla'), t = c.runeDown; const down = kinds.map(k => hit(...k)); return { up, zap, t, down }; }"""
async def part_b(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal')
    await pg.wait_for_timeout(500); await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['g', 'runegolem', .62]); await pg.wait_for_timeout(400); await shot(pg, 'shell_up')
    r = await pg.evaluate(HIT)
    ck("the rune shell: every kind of hit does 23 of 100 while it is up; a zap does 70 and breaks it for 4 s; then 70", r['up'] == [23] * 5 and r['zap'] == 70 and r['t'] == 4 and r['down'] == [70] * 5, r)
    await pg.wait_for_timeout(1200); v = await pg.evaluate("() => [window.__c.g.runeVis, window.__c.g.runeDown]"); await shot(pg, 'shell_down'); ck("the ring of runes is gone while the shell is broken", v[0] < .05 and v[1] > 1, v)
    await pg.wait_for_timeout(4800); v = await pg.evaluate("() => [window.__c.g.runeVis, window.__c.g.runeDown]"); ck("and it grows back", v[0] > .9 and v[1] == 0, v)
    # Arc Lance: one creature, ground and air, strongest or first; nothing on a Storm Mech
    await pg.evaluate(CLEAR); near = await pg.evaluate("() => { const p = window.__eng.paths[0]; const q = p.pointAt(.5); return [q.x, q.y]; }")
    spot = await pg.evaluate("(q) => { const e = window.__eng; for (let r = 90; r < 260; r += 15) for (let a = 0; a < 24; a++) { const x = q[0] + r * Math.cos(a * Math.PI / 12), y = q[1] + r * Math.sin(a * Math.PI / 12); if (e.evaluateFreePlacement(x, y, 'arclance').valid) return [x / 1600, y / 900]; } }", near)
    await pg.evaluate(AT, ['arclance', *spot]); await pg.evaluate(SPAWN, ['g', 'runegolem', .5]); await pg.evaluate(SPAWN, ['m', 'stormmech', .53]); await pg.evaluate(SPAWN, ['j', 'jettrooper', .47])
    async def shoot(mode, ms, ids):
        return await pg.evaluate("""async (a) => { const e = window.__eng, d = window.__d, C = window.__c; d.targetMode = a[0]; for (const k in C) { C[k].hp = 100000; } let shots = 0, last = d.cd; const t0 = e.clock;
          const iv = setInterval(() => { if (d.cd > last + .3) shots++; last = d.cd; }, 5); await new Promise(r => setTimeout(r, a[1])); clearInterval(iv); return { lost: Object.fromEntries(Object.keys(C).map(k => [k, Math.round(100000 - C[k].hp)])), shots, t: e.clock - t0 }; }""", [mode, ms])
    r = await shoot('first', 3000, 0); n = sum(1 for x in r['lost'].values() if x)
    ck("first: the lance picks the creature in front (a Storm Mech) and a zap does nothing to it", r['lost'] == {'g': 0, 'm': 0, 'j': 0} and r['shots'] >= 2, r); await shot(pg, 'nozap')
    await pg.evaluate("() => { window.__c.m.alive = false; window.__eng.creatures = window.__eng.creatures.filter(c => c !== window.__c.m); delete window.__c.m; }")
    r = await shoot('first', 3000, 0); lost = r['lost']; per = lost['g'] / max(1, r['shots'])
    ck("then it hits the golem in full (27 of 38.7 after its coat) about once a second, one creature at a time", 24 <= per <= 30 and lost['j'] == 0 and .7 <= r['shots'] / r['t'] <= 1.4, r); await shot(pg, 'bolt')
    ck("its bolt keeps the shell broken", await pg.evaluate("() => window.__c.g.runeDown > 2"))
    r = await shoot('last', 2500, 0); ck("it reaches a flying creature", r['lost']['j'] > 40, r)
    # Specialties
    await pg.evaluate("() => { const d = window.__d; d.level = 3; d.spec = 'b'; }"); r = await shoot('first', 2500, 0); v = await pg.evaluate("() => window.__c.g.armorShredTimer"); ck("Breaker Lance hits hard and strips the metal coat", r['lost']['g'] > 200 and v > 2, [r, v]); await shot(pg, 'breaker')
    lk = await pg.evaluate("() => { const e = window.__eng; return e.level.lockedSpecs; }"); ck("Arc Spear is locked here", lk == {'arclance': 'a'}, lk)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['arclance', .3, .34, 'a'])
    await pg.evaluate("""() => { const e = window.__eng; window.__c = {}; e.spawnQueue.push({ at: 1e9, type: 'wisp', hpMult: 1, path: 0 }); }""")
    for i in range(6): await pg.evaluate(SPAWN, [f'l{i}', 'tombswarm', .5])
    hits = await pg.evaluate("""async () => { const e = window.__eng, C = window.__c, d = window.__d, o = e.damageCreature, s = e.sortTargetsByPriority, bolts = [];
      const put = () => { let i = 0; for (const k in C) { const c = C[k]; c.x = d.pad.x + 116 + 40 * i; c.y = d.pad.y - 38; c.hp = 1e5; i++; } };
      e.sortTargetsByPriority = function (list, ...a) { put(); bolts.push([]); return s.call(this, this.creatures.filter(c => c.alive), ...a); };
      e.damageCreature = function (c, ...a) { if (bolts.length) bolts[bolts.length - 1].push(Object.keys(C).find(k => C[k] === c)); return o.call(this, c, ...a); };
      await new Promise(r => setTimeout(r, 3500)); e.damageCreature = o; e.sortTargetsByPriority = s; return bolts.filter(x => x.length); }""")
    ck("Arc Spear: with six creatures in a line, every bolt hits exactly four", len(hits) >= 2 and all(h == ['l0', 'l1', 'l2', 'l3'] for h in hits), hits); await shot(pg, 'spear')
    # The wisp
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['w', 'glyphwisp', .5]); await pg.wait_for_timeout(600); v = await pg.evaluate("() => { const c = window.__c.w; return [window.__eng.canTarget(c), c.camoVisAlpha]; }"); await shot(pg, 'wisp_hidden'); ck("a wisp is hidden: faint, and no tower can aim at it", v[0] is False and abs(v[1] - .35) < .01, v)
    await pg.evaluate(AT, ['radar', *spot]); await pg.wait_for_timeout(900); v = await pg.evaluate("() => { const c = window.__c.w; return [window.__eng.canTarget(c), c.camoVisAlpha]; }"); await shot(pg, 'wisp_seen'); ck("inside a ring of light it is plain and can be hit", v[0] is True and v[1] > .95, v)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal', reduced=True)
    await pg.evaluate(CLEAR); await pg.evaluate(AT, ['arclance', *spot]); await pg.evaluate(SPAWN, ['g', 'runegolem', .5]); await pg.evaluate(SPAWN, ['w', 'glyphwisp', .55]); await pg.wait_for_timeout(1300); await shot(pg, 'calm')
    ck("Reduced Motion draws with no error", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()

async def part_c(b):
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal'); await pg.wait_for_timeout(600)
    await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]'); t = await txt(pg.locator('[data-testid="scout-report-text"]'))
    ck("a scout report opens before Wave 2", await card.count() == 1 and t.startswith('A swarm will rush in'), t[:120]); await shot(pg, 'scout')
    fits = await pg.evaluate("() => { const r = document.querySelector('[data-testid=\"scout-report-card\"]').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; }"); ck("the card fits the screen", fits[0] >= 0 and fits[1] <= fits[2] + 1, fits)
    await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300); await pg.click('[data-testid="scout-report-hide"]'); await pg.wait_for_timeout(300)
    qt = await txt(pg.locator('[data-testid="scout-report-question"]')); ck("it asks why, with an open sentence", qt.strip() == 'Why can the wisps slip past you? The wisps are ...', qt); await shot(pg, 'why')
    await pg.click('[data-testid="scout-report-choice-fast"]'); await pg.wait_for_timeout(700); await shot(pg, 'why_done'); await pg.wait_for_timeout(4000)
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
