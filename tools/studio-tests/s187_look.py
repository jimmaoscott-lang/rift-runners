"""S-187 look check (Test 92). Usage: python3 -I s187_look.py WIDTH HEIGHT [PORT]
Opens Siren Reef on Normal, holds a Reef Crab and a Gull Swarm still on the road, builds a Laser Turret, a Flamethrower
and a Flak Cannon next to them, and saves screenshots. Reads the laser arc width at its first hit, checks the flame
and flak projectiles exist, and measures frame time with six of these towers firing."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLEAR = "() => { const e = window.__eng; for (const c of e.creatures) c.alive = false; e.creatures = []; e.spawnQueue = []; e.phase = 'wave'; e.defenders = []; }"
SETUP = """(types) => { const e = window.__eng; e.level.lockedSpecs = {};
  const add = (k, t) => { e.spawnCreature(k, 0, t, 0, false, 0); const c = e.creatures[e.creatures.length - 1]; c.hp = c.maxHp = 900000; c.speed = 0; return c; };
  add('reefcrab', 0.42); add('gullswarm', 0.42); add('reefcrab', 0.58); add('gullswarm', 0.58);
  const out = [];
  types.forEach((ty, i) => { const t = i % 2 ? 0.58 : 0.42; const pt = e.paths[0].pointAt(t);
    const q = { id: 'lk' + e.pads.length, kind: 'tower', x: pt.x + (i < 3 ? 90 : -90), y: pt.y + (i % 3 - 1) * 60, s: 0, def: null }; e.pads.push(q);
    e.crystals = 99999; e.placeDefender(q, ty); const d = e.defenders[e.defenders.length - 1]; out.push(d && d.type); });
  window.__arcs = []; const p0 = e.lightningArcs.push.bind(e.lightningArcs);
  e.lightningArcs.push = (...x) => { for (const a of x) window.__arcs.push({ style: a.style, width: a.width }); return p0(...x); };
  return out; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=3, diff='Normal')
    await pg.wait_for_timeout(600)
    await pg.evaluate(CLEAR)
    got = await pg.evaluate(SETUP, ['laser', 'flame', 'flak'])
    ck("Laser Turret, Flamethrower and Flak Cannon placed", got == ['laser', 'flame', 'flak'], got)
    shots = []
    for i in range(6):
      await pg.wait_for_timeout(180)
      await pg.screenshot(path=f"{OUT}/s187_{Wd}_{i}.png")
      shots.append(await pg.evaluate("() => window.__eng.projectiles.map(p => p.kind)"))
    arcs = await pg.evaluate("() => window.__arcs")
    las = [a for a in arcs if a['style'] == 'laser']
    ck("the laser draws as style 'laser', at least 4 px at its first hit", las and las[0]['width'] >= 4, las[:3])
    ck("flame and flak shots are in flight", any('flame' in s for s in shots) and any('flak' in s for s in shots), shots)
    await pg.evaluate(CLEAR)
    await pg.evaluate(SETUP, ['laser', 'flame', 'flak', 'laser', 'flame', 'flak'])
    ft = await pg.evaluate("""() => new Promise(res => { const t = []; let last = performance.now(); let n = 0;
      const f = (now) => { t.push(now - last); last = now; if (++n < 120) requestAnimationFrame(f); else res(t); }; requestAnimationFrame(f); })""")
    ft.sort(); med = ft[len(ft)//2]; p95 = ft[int(len(ft)*0.95)]
    await pg.screenshot(path=f"{OUT}/s187_{Wd}_six.png")
    ck("six of these towers firing: median frame under 34 ms", med < 34, f"median {med:.1f} ms, 95th {p95:.1f} ms (headless, software drawing)")
    await b.close()
  print(sum(ok for _, ok in R), "of", len(R), "passed")
asyncio.run(main())
