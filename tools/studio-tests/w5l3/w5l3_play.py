"""S-253 to S-257 in headless Chrome: Obsidian Hall (W5-L3) as built. Usage: python3 -I w5l3_play.py WIDTH HEIGHT [PORT]
Checks the painting, two roads, waves, start crystals, health, Prism Tower, Obsidian Knight (arrows, shield), Smoke Shade
(camo), placement on pillars and road, the smart plan's spots, creature counts, the scout report card and the Battle
Order that follows, console and sideways scroll."""
import asyncio, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, '..', '..', 'power-plan', 'step9w5l3')
PLAN = json.load(open(os.path.join(PP, 'smart', 'A_traced.json')))
WAVES = json.load(open(os.path.join(PP, 'waves_traced.json')))
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.phase = 'wave'; e.defenders = []; e.crystals = 99999; window.__c = {}; }"
SPOT = "() => { const e = window.__eng; const t = e.paths[0].pointAt(0.5); let best = null; for (let r = 60; r < 260 && !best; r += 10) for (let a = 0; a < 6.3 && !best; a += 0.3) { const x = t.x + r * Math.cos(a), y = t.y + r * Math.sin(a); if (e.evaluateFreePlacement(x, y, 'prism').valid) best = { x, y }; } window.__spot = best; window.__road = t; return best; }"
PLACE = """(a) => { const e = window.__eng; const [type, ups, spec] = a; const { x, y } = window.__spot; e.defenders = []; e.crystals = 99999;
  const q = { id: 'q' + Math.random(), kind: 'tower', x, y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[0]; if (!d) return null;
  e.selectedDef = d; for (let i = 0; i < ups; i++) e.upgradeSelected(); if (spec) e.upgradeSelected(spec); return { type: d.type, level: d.level, spec: d.spec || null }; }"""
SPAWN = """(a) => { const e = window.__eng; const [key, type, ds] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, 0.5 + ds, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; window.__c[key] = c; return { flying: e.isFlying(c), x: Math.round(c.x), y: Math.round(c.y) }; }"""
LOST = "(k) => k.map(n => 100000 - window.__c[n].hp)"
def counts(ws):
  out = []
  for w in ws:
    t = {}
    for g in w['groups']: t[g['type']] = t.get(g['type'], 0) + g['count']
    out.append(t)
  return out
SPAWNS = """() => { const e = window.__eng; const res = []; const W = (e.difficulty === 'easy' && e.level.wavesByDifficulty.easy) || e.level.waves;
  return W.map(w => { const t = {}; for (const g of w.groups) t[g.type] = (t[g.type] || 0) + g.count; return t; }); }"""
LIVE = """() => { const e = window.__eng; e.defenders = []; const res = []; for (const w of [0, 6]) { e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'build'; e.startNextWave();
    const t = {}; for (const q of e.spawnQueue) t[q.type] = (t[q.type] || 0) + 1; for (const c of e.creatures) t[c.type] = (t[c.type] || 0) + 1; res.push(t); } return res; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=5, level=3, diff='Normal')
    await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{OUT}/w5l3_open_{Wd}.png")
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, waves: L.waves.length, crystals: e.crystals, defs: L.defenders, nPaths: e.paths.length, bal: L.balance, bd: L.backdropImage,
      locked: L.lockedSpecs, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("W5-L3 opens as 'Obsidian Hall' with 7 waves", info['id'] == 'w5-l3' and info['name'] == 'Obsidian Hall' and info['waves'] == 7, info)
    ck("start crystals 640", info['crystals'] == 640, info['crystals'])
    ck("its own painting is wired", 'map_w5_l3_obsidian_hall' in info['bd'], info['bd'])
    loaded = await pg.evaluate("() => performance.getEntriesByType('resource').map(r => r.name).filter(n => /obsidian|prism|smoke_shade/.test(n))")
    ck("the painting file was loaded by the page", any('obsidian_hall' in n for n in loaded), loaded)
    ck("health matches the Lab file", info['bal'] == WAVES['balance'], info['bal'])
    ck("the Prism Tower is offered; Rainbow Prism locked", 'prism' in info['defs'] and info['locked'] == {'cryo': 'a', 'rocket': 'a', 'prism': 'a'}, info)
    ck("two roads", info['nPaths'] == 2, info['nPaths'])
    ck("no sideways scroll", not info['scrollX'])
    bt = await W.btns(pg)
    ck("the tower bar shows a Prism button", any('Prism' in x for x in bt), [x for x in bt if 'Prism' in x][:3])
    pl = await pg.evaluate("""(plan) => { const e = window.__eng; e.crystals = 99999; const f = (u, v, t) => { const r = e.evaluateFreePlacement(u * 1600, v * 900, t); return { valid: r.valid, reason: r.reason || '' }; };
      const road = (i, s) => { const t = e.paths[i].pointAt(s); return [t.x / 1600, t.y / 900]; };
      return { r0: f(...road(0, 0.3), 'archer'), r1: f(...road(1, 0.3), 'archer'), roadFog: f(...road(0, 0.8), 'fog'), plan: plan.map(t => ({ type: t.type, ...f(t.position.u, t.position.v, t.type) })) }; }""", PLAN)
    ck("a tower is refused on both roads", not pl['r0']['valid'] and not pl['r1']['valid'], [pl['r0'], pl['r1']])
    ck("a trail defender is fine on the road", pl['roadFog']['valid'], pl['roadFog'])
    bad = [t for t in pl['plan'] if not t['valid']]
    ck("every spot of the smart plan is legal in the game (one at a time)", not bad, bad)
    # Prism Tower
    await pg.evaluate(CLEAR); spot = await pg.evaluate(SPOT)
    ck("there is open ground beside the middle of the road", spot, spot)
    d = await pg.evaluate(PLACE, ['prism', 0, None])
    ck("the Prism Tower places", d and d['type'] == 'prism', d)
    await pg.evaluate(SPAWN, ['a', 'wisp', 0]); g = await pg.evaluate(SPAWN, ['g', 'gullswarm', 0.004]); await pg.evaluate(SPAWN, ['c', 'wisp', -0.006]); await pg.evaluate(SPAWN, ['far', 'wisp', -0.3])
    a = [0, 0, 0, 0]
    for _ in range(80):
      a = await pg.evaluate(LOST, ['a', 'g', 'c', 'far'])
      if all(a[:3]): break
      await pg.wait_for_timeout(50)
    await pg.screenshot(path=f"{OUT}/w5l3_prism_{Wd}.png")
    ck("the beam hits three creatures, a flier too, and not one far down the road", g['flying'] and a[0] > 0 and a[1] > 0 and a[2] > 0 and a[3] == 0, a)
    d = await pg.evaluate(PLACE, ['prism', 2, 'a'])
    ck("Rainbow Prism (a) can not be bought", d and d['spec'] is None and d['level'] == 3, d)
    d = await pg.evaluate(PLACE, ['prism', 2, 'b'])
    ck("Solar Prism (b) can be bought", d and d['spec'] == 'b', d)
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'obsidianknight', 0]); await pg.evaluate(PLACE, ['prism', 2, 'b'])
    await pg.wait_for_timeout(2500)
    a = await pg.evaluate(LOST, ['k'])
    ck("Solar Prism heats up on an Obsidian Knight", a[0] > 100, a)
    await pg.screenshot(path=f"{OUT}/w5l3_solar_{Wd}.png")
    # Knight: arrows do nothing, shield
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['k', 'obsidianknight', 0]); await pg.evaluate(PLACE, ['archer', 2, None]); await pg.wait_for_timeout(1800)
    a = await pg.evaluate(LOST, ['k'])
    ck("Archers do nothing to an Obsidian Knight", a[0] == 0, a)
    await pg.screenshot(path=f"{OUT}/w5l3_knight_{Wd}.png")
    await pg.evaluate(PLACE, ['harpoon', 2, None]); await pg.wait_for_timeout(2200)
    a2 = await pg.evaluate(LOST, ['k'])
    ck("a Harpoon does hurt the knight", a2[0] > a[0], a2)
    # Smoke Shade: camo
    await pg.evaluate(CLEAR); await pg.evaluate(SPAWN, ['s', 'smokephantom', 0]); await pg.evaluate(PLACE, ['prism', 2, None]); await pg.wait_for_timeout(1500)
    a = await pg.evaluate(LOST, ['s'])
    ck("on Normal the Prism cannot aim at a Smoke Shade without a Sentinel Lens", a[0] == 0, a)
    await pg.screenshot(path=f"{OUT}/w5l3_shade_{Wd}.png")
    live = await pg.evaluate(LIVE); want = counts(WAVES['waves'])
    ck("Wave 1 and Wave 7 spawn what the Lab file says (Normal)", live[0] == want[0] and live[1] == want[6], [live, want[0], want[6]])
    ck("all seven waves match the Lab file (Normal)", await pg.evaluate(SPAWNS) == want)
    await pg.wait_for_timeout(2500)
    await pg.screenshot(path=f"{OUT}/w5l3_wave_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean", not errs, errs[:4])
    await pg.context.close()
    # Scout report before Wave 3, Battle Order before Wave 4
    pg = await W.open_level(b, Wd, Ht, world=5, level=3, diff='Normal')
    await pg.wait_for_timeout(700)
    ck("no card before Wave 1", await pg.locator('[data-testid="scout-report-card"],[data-testid="battle-order-card"]').count() == 0)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; e.crystals = 640; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("a scout report card opens before Wave 3", await card.count() == 1)
    ck("no Battle Order at the same time", await pg.locator('[data-testid="battle-order-card"]').count() == 0)
    await pg.screenshot(path=f"{OUT}/w5l3_scout_{Wd}.png")
    if await card.count():
      c0 = await pg.evaluate("() => window.__eng.crystals")
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      c1 = await pg.evaluate("() => window.__eng.crystals")
      import re
      src = open(os.environ.get('SCOUT', '/home/claude/tests/scratch/src/data/scoutReports.ts'), encoding='utf-8').read()
      ans = re.search(r"w5t03.*?answer: '(\w+)'", src, re.S).group(1)
      await pg.click(f'[data-testid="scout-report-choice-{ans}"]'); await pg.wait_for_timeout(3800)
      c2 = await pg.evaluate("() => window.__eng.crystals")
      ck("reading pays about two words and the right answer one more", c1 > c0 and c2 > c1 and c1 - c0 > c2 - c1, [c0, c1, c2])
      ck("the card closes and does not come back for the same wave", await card.count() == 0)
      await pg.evaluate("() => { const e = window.__eng; e.wave = 3; e.phase = 'between'; }")
      await pg.wait_for_timeout(900)
      ck("a Battle Order opens before Wave 4", await pg.locator('[data-testid="battle-order-card"]').count() == 1 and await card.count() == 0)
      await pg.screenshot(path=f"{OUT}/w5l3_order_{Wd}.png")
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
    ck("console clean with the cards", not errs, errs[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
