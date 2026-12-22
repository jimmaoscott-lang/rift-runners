"""S-380 in headless Chrome: Expert on the new build must send the same creatures, with the same health, as the old build with
Mr. Scott's dials (120% health, 110% creatures); Easy, Normal and Hard must not move. Usage: python3 -I s380_dials.py OLD_PORT NEW_PORT"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
M = """([dial, diff]) => { const e = window.__eng, r0 = Math.random; e.difficulty = diff.toLowerCase(); if (dial) e.difficultyDials = { ...e.difficultyDials, expert: { ...e.difficultyDials.expert, healthPct: 120, countPct: 110 } };
  const out = []; for (let w = 0; w < 7; w++) { e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'build'; e.locksReady = true; e.sealDone = true; e.startNextWave();
    const t = {}; for (const q of e.spawnQueue) t[q.type] = (t[q.type] || 0) + 1; Math.random = () => .5; const hp = {};
    for (const q of e.spawnQueue) if (!hp[q.type]) { e.spawnCreature(q.type, q.hpMult, 0, 0, false, 0); hp[q.type] = e.creatures[e.creatures.length - 1].maxHp; } Math.random = r0; out.push([t, hp]); }
  return out; }"""
async def one(b, port, diff, dial):
  u = f"http://localhost:{port}/rift-runners-studio/"; W.URL = u
  pg = await W.open_level(b, 1366, 768, world=7, level=1, diff='Normal'); await pg.wait_for_timeout(500); r = await pg.evaluate(M, [dial, diff]); await pg.context.close(); return r
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); bad = 0
    for diff in ('Expert', 'Easy', 'Normal', 'Hard'):
      W0 = sys.argv; o = await one(b, W0[1], diff, diff == 'Expert'); n = await one(b, W0[2], diff, False); ok = o == n; bad += not ok
      print('PASS' if ok else 'FAIL', diff, 'same creatures and health in all 7 waves; creatures per wave', [sum(x[0].values()) for x in n], '' if ok else (o, n))
    await b.close(); sys.exit(1 if bad else 0)
asyncio.run(main())
