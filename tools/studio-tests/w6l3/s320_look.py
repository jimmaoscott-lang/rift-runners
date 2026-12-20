"""S-320 look check (Claude, Dec 20): Cloud Deck looks in headless Chrome. Usage: python3 s320_look.py WIDTH HEIGHT [PORT]
(PYTHONPATH=tools/studio-tests/pyshim). A Radar Tower shows its ring; a hidden Cloud Ray outside it is faint (0.35) and
fades in (to 1) inside it; a Tesla Spire next to a Storm Mech shows "No effect" and does no damage; calm motion keeps the
look and the console stays clean. Screenshots go to SHOTS (default /tmp/s320_shots) for a person to look at."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s320_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
CLEAR = "() => { const e = window.__eng; e.creatures = []; e.spawnQueue = []; e.projectiles = []; e.defenders = []; e.phase = 'wave'; e.crystals = 99999; window.__c = {}; }"
SPAWN = """(a) => { const e = window.__eng; const [key, type, s, path] = a; e.phase = 'wave';
  e.spawnCreature(type, 1, s, path, false, 0); const c = e.creatures[e.creatures.length - 1]; c.speed = 0; c.maxHp = c.hp = 100000; window.__c[key] = c; return [Math.round(c.x), Math.round(c.y)]; }"""
TOWER = """(a) => { const e = window.__eng; const [type, key, dx, dy] = a; const c = window.__c[key]; const q = { id: 't' + Math.random(), kind: 'tower', x: c.x + dx, y: c.y + dy, s: 0, def: null };
  e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; d.cd = 0; return d.type; }"""

async def run(b, calm):
    errs = []
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Normal', reduced=calm)
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'workers.dev' not in m.text and 'ERR_' not in m.text else None)
    tag = 'calm' if calm else 'full'
    await pg.wait_for_timeout(800); await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['ray', 'cloudray', 0.35, 0])
    await pg.wait_for_timeout(700)
    a0 = await pg.evaluate("() => window.__c.ray.camoVisAlpha")
    ck(f"[{tag}] a hidden Cloud Ray with no radar is faint", a0 is not None and abs(a0 - 0.35) < 0.02, a0)
    await pg.evaluate(TOWER, ['radar', 'ray', 60, 60])
    await pg.wait_for_timeout(120)
    a1 = await pg.evaluate("() => window.__c.ray.camoVisAlpha")
    await pg.wait_for_timeout(600)
    a2 = await pg.evaluate("() => window.__c.ray.camoVisAlpha")
    ck(f"[{tag}] inside the radar ring it fades in over about 0.3 s", a1 is not None and 0.35 < a1 < 1 and abs(a2 - 1) < 0.01, [a1, a2])
    await pg.screenshot(path=f"{OUT}/s320_radar_{tag}_{Wd}.png")
    await pg.evaluate(CLEAR)
    await pg.evaluate(SPAWN, ['mech', 'stormmech', 0.55, 1])
    await pg.evaluate(TOWER, ['tesla', 'mech', 70, 50])
    await pg.wait_for_timeout(900)
    r = await pg.evaluate("() => { const e = window.__eng, c = window.__c.mech; return { hp: c.hp, max: c.maxHp, txt: e.floatingTexts.filter(t => t.text === 'No effect').length }; }")
    ck(f"[{tag}] a Tesla by the Storm Mech shows 'No effect' and does no damage", r['txt'] >= 1 and r['hp'] == r['max'], r)
    await pg.wait_for_timeout(150)
    await pg.screenshot(path=f"{OUT}/s320_mech_{tag}_{Wd}.png")
    await pg.wait_for_timeout(2500)
    n = await pg.evaluate("() => window.__eng.floatingTexts.filter(t => t.text === 'No effect').length")
    ck(f"[{tag}] 'No effect' shows at most once at a time (2 s gap)", n <= 1, n)
    ck(f"[{tag}] console clean", not errs, errs[:3])
    await pg.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        await run(b, False); await run(b, True)
        await b.close()
    print(sum(ok for _, ok in R), 'of', len(R), 'passed')
asyncio.run(main())
