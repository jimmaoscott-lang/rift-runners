"""S-235, S-236 and the S-237 bridge rule in headless Chrome (the real game engine).
Usage: python3 -I s235_237_game.py WIDTH HEIGHT [PORT]
Uses Barnacle Wreck (W4-L4) as the test field (the Cryo Cannon is offered there for the test only).
Checks: the Cryo Cannon places and shows its card; its shell hurts and slows a ground creature (50%, about 1 s) and
never touches a flier; a Magma Slug heals 5% a second; fire does nothing to it (no damage, it keeps healing, NO HARM);
a frost hit stops the healing for 2 s (cooled), then it heals again; fire does nothing to an Ash Imp and arrows hurt
it; a trail defender is refused on a test bridge ("Not on a bridge") and fine beside it; a tower is not affected by
the bridge; console clean."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.phase = 'wave'; e.defenders = []; e.waveIndex = 0; e.crystals = 5000; }"
SPOT = """async () => { const e = window.__eng; e.phase = 'wave'; e.spawnCreature('wisp', 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0;
  await new Promise(r => setTimeout(r, 250)); window.__spot = { x: c.x + 70, y: c.y - 10 }; window.__land = null;
  for (let x = 300; x < 1300 && !window.__land; x += 20) for (let y = 200; y < 700 && !window.__land; y += 20) { const r = e.evaluateFreePlacement(x, y, 'archer'); if (r.valid) window.__land = { x, y }; }
  c.alive = false; e.creatures = []; return window.__spot; }"""
PLACE = """(a) => { const e = window.__eng; const [type, ups, spec] = a; const { x, y } = window.__spot; e.defenders = []; e.crystals = 5000;
  const q = { id: 'q' + Math.random(), kind: 'tower', x, y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[0]; if (!d) return null;
  e.selectedDef = d; for (let i = 0; i < ups; i++) e.upgradeSelected(); if (spec) e.upgradeSelected(spec); window.__d = d; return { type: d.type, level: d.level, spec: d.spec || null }; }"""
SPAWN = """(a) => { const e = window.__eng; const [type, dx, hpFrac] = a; const { x, y } = window.__spot; e.phase = 'wave';
  e.spawnCreature(type, 1, 0.5, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0;
  if (hpFrac) c.hp = c.maxHp * hpFrac; else { c.maxHp = c.hp = 100000; } (window.__c = window.__c || {})[type] = c; return { hp: c.hp, max: c.maxHp, flying: e.isFlying(c) }; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=4, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate("() => { const e = window.__eng; if (!e.level.defenders.includes('cryo')) e.level.defenders.push('cryo'); }")
    await pg.evaluate(CLEAR); await pg.evaluate(SPOT)
    # 1 Cryo Cannon: damage, slow, ground only
    d = await pg.evaluate(PLACE, ['cryo', 0, None])
    ck("the Cryo Cannon places (150 crystals)", d and d['type'] == 'cryo', d)
    await pg.evaluate(SPAWN, ['wisp', 60, 0]); await pg.evaluate(SPAWN, ['gullswarm', 80, 0])
    await pg.wait_for_timeout(2600)
    await pg.screenshot(path=f"{OUT}/s235_cryo_{Wd}.png")
    a = await pg.evaluate("() => { const c = window.__c; return { wisp: 100000 - c.wisp.hp, gull: 100000 - c.gullswarm.hp, slow: c.wisp.slowMult, timer: c.wisp.slowTimer, gslow: c.gullswarm.slowMult }; }")
    ck("its shell hurts a ground creature in steps of about 41", a['wisp'] > 0 and abs(a['wisp'] % 41) <= 2 or abs(a['wisp'] % 41 - 41) <= 2, a)
    ck("a flier takes nothing and is not slowed", a['gull'] == 0 and a['gslow'] == 1, a)
    slows = []
    for _ in range(12):
      slows.append(await pg.evaluate("() => window.__c.wisp.slowMult")); await pg.wait_for_timeout(150)
    ck("the creature is slowed to half speed after a hit, and the slow wears off between shots (1 s of every 1.67 s)", min(slows) == 0.5 and max(slows) == 1, slows)
    d = await pg.evaluate(PLACE, ['cryo', 2, 'b'])
    ck("Ice Lance (specialty b) can be bought on a level that does not lock it", d and d['spec'] == 'b', d)
    # 2 Magma Slug: heals; fire does nothing; frost stops the healing 2 s
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__c = {}; }")
    s0 = await pg.evaluate(SPAWN, ['magmaslug', 60, 0.5])
    await pg.wait_for_timeout(1000)
    h1 = await pg.evaluate("() => window.__c.magmaslug.hp")
    ck("a Magma Slug heals about 5% of its health a second", 0.03 * s0['max'] <= h1 - s0['hp'] <= 0.075 * s0['max'], [s0, h1])
    await pg.evaluate("() => { const c = window.__c.magmaslug; c.hp = c.maxHp * 0.3; }")
    await pg.evaluate(PLACE, ['flame', 2, None])
    await pg.wait_for_timeout(1500)
    await pg.screenshot(path=f"{OUT}/s236_noharm_{Wd}.png")
    f = await pg.evaluate("() => { const e = window.__eng; const c = window.__c.magmaslug; return { hp: c.hp, frac: c.hp / c.maxHp, burn: c.burnTimer, texts: (e.floatingTexts || e.floaters || []).map(t => t.text) }; }")
    ck("fire does nothing to the slug: it keeps healing under a Flamethrower and never burns", f['frac'] > 0.33 and f['burn'] == 0, f)
    await pg.evaluate("() => { const c = window.__c.magmaslug; c.hp = c.maxHp * 0.3; window.__h0 = c.hp; }")
    await pg.evaluate(PLACE, ['cryo', 0, None])
    await pg.evaluate("() => { const c = window.__c.magmaslug; c.maxHp = 100000; c.hp = 30000; }")
    seen = []
    for _ in range(30):
      seen.append(await pg.evaluate("() => { const c = window.__c.magmaslug; return [Math.round(c.hp), +(c.cooledTimer || 0).toFixed(2)]; }")); await pg.wait_for_timeout(100)
    cooled = [x for x in seen if x[1] > 0]
    ck("a frost hit cools the slug (cooled timer up to 2 s) and it does not heal while cooled", cooled and max(x[1] for x in cooled) <= 2.0 and all(seen[i + 1][0] <= seen[i][0] for i in range(len(seen) - 1) if seen[i][1] > 0.15 and seen[i + 1][1] > 0.15), seen[:14])
    await pg.screenshot(path=f"{OUT}/s236_cooled_{Wd}.png")
    await pg.evaluate("() => { window.__eng.defenders = []; window.__eng.projectiles = []; }")
    await pg.wait_for_timeout(2300)
    g0 = await pg.evaluate("() => { const c = window.__c.magmaslug; return [c.hp, c.cooledTimer || 0]; }")
    await pg.wait_for_timeout(600)
    g1 = await pg.evaluate("() => window.__c.magmaslug.hp")
    ck("2 s after the last frost hit it heals again", g0[1] == 0 and g1 > g0[0], [g0, g1])
    # 3 Ash Imp: fire nothing, arrows hurt
    await pg.evaluate(CLEAR); await pg.evaluate("() => { window.__c = {}; }")
    i0 = await pg.evaluate(SPAWN, ['ashimp', 50, 0])
    await pg.evaluate(PLACE, ['ember', 2, None]); await pg.wait_for_timeout(2500)
    e1 = await pg.evaluate("() => 100000 - window.__c.ashimp.hp")
    await pg.evaluate(PLACE, ['archer', 0, None]); await pg.wait_for_timeout(2000)
    e2 = await pg.evaluate("() => 100000 - window.__c.ashimp.hp")
    ck("the Ash Imp flies; an Ember Cannon does nothing to it; an Archer hurts it", i0['flying'] and e1 == 0 and e2 > 0, [i0, e1, e2])
    # 4 bridge rule
    await pg.evaluate(CLEAR)
    br = await pg.evaluate("""() => { const e = window.__eng; const W = 1600, H = 900; let on = null;
      for (let x = 200; x < 1400 && !on; x += 10) for (let y = 150; y < 750 && !on; y += 10) { const r = e.evaluateFreePlacement(x, y, 'golem'); if (r.valid) on = { x: r.x, y: r.y }; }
      const before = e.evaluateFreePlacement(on.x, on.y, 'golem');
      e.level.bridgePolys = [{ label: 'test bridge', points: [[(on.x - 60) / W, (on.y - 60) / H], [(on.x + 60) / W, (on.y - 60) / H], [(on.x + 60) / W, (on.y + 60) / H], [(on.x - 60) / W, (on.y + 60) / H]] }];
      const out = { before, golem: e.evaluateFreePlacement(on.x, on.y, 'golem'), spike: e.evaluateFreePlacement(on.x, on.y, 'spike'), fog: e.evaluateFreePlacement(on.x, on.y, 'fog') };
      let off = null; for (let x = 200; x < 1400 && !off; x += 10) for (let y = 150; y < 750 && !off; y += 10) { const r = e.evaluateFreePlacement(x, y, 'golem'); if (r.valid) off = r; }
      out.off = off; const s = window.__land; out.archer = e.evaluateFreePlacement(s.x, s.y, 'archer');
      e.level.bridgePolys = [{ label: 'test bridge 2', points: [[(s.x - 60) / W, (s.y - 60) / H], [(s.x + 60) / W, (s.y - 60) / H], [(s.x + 60) / W, (s.y + 60) / H], [(s.x - 60) / W, (s.y + 60) / H]] }];
      out.archerInBox = e.evaluateFreePlacement(s.x, s.y, 'archer'); e.level.bridgePolys = undefined; return out; }""")
    ck("a Stone Golem, a Spike Pit and a Poison Fog are refused on a bridge: Not on a bridge", br['before']['valid'] and all((not br[k]['valid']) and br[k]['reason'] == 'Not on a bridge' for k in ('golem', 'spike', 'fog')), br)
    ck("a trail defender is still fine on the road beside the bridge, and towers ignore bridges", br['off'] and br['off']['valid'] and br['archer']['valid'] and br['archerInBox']['valid'], br)
    errs = [x for x in pg._errs if 'speech' not in x.lower() and 'Failed to load resource' not in x]
    ck("no console errors (apart from the unreachable speech worker)", not errs, errs[:3])
    ck("no sideways scroll", not await pg.evaluate("() => document.documentElement.scrollWidth > innerWidth"))
    await b.close()
  ok = sum(1 for _, o in R if o); print(f"{ok} of {len(R)} passed"); sys.exit(0 if ok == len(R) else 1)
asyncio.run(main())
