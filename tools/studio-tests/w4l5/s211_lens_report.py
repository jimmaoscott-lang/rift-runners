"""S-211 in headless Chrome. Usage: python3 -I s211_lens_report.py WIDTH HEIGHT
Places one Sentinel Lens beside the road on The Leviathan Deep (Normal), lets it kill creatures, then checks the engine books the
kills to 'lens' (not 'archer') and, after a forced win, that the Level Report shows a "Sentinel Lens" row with that count."""
import asyncio, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=4, level=5, diff='Normal')
    await pg.wait_for_timeout(500)
    sn = pg.get_by_role("button", name="Send now")
    if await sn.count(): await sn.first.click(); await pg.wait_for_timeout(300)
    # Spawn weak visible ground creatures, let them walk a little, then put a Lens right beside the lead one.
    info = await pg.evaluate("""async () => { const e = window.__eng; e.crystals = 99999;
      e.spawnCreature('leviathan', 1, 0, undefined, false, 1); const c = e.creatures[e.creatures.length-1];
      await new Promise(r => setTimeout(r, 1500));
      const pad = { id: 'test-lens', kind: 'ground', x: c.x + 40, y: c.y, s: 0, def: null }; e.pads.push(pad);
      e.placeDefender(pad, 'lens'); c.hp = 1; const d = e.defenders.find(x => x.type === 'lens');
      const x0 = c.x; await new Promise(r => setTimeout(r, 500)); return { placed: !!d, moved: c.x !== x0, cx: c.x, cy: c.y, alive: c.alive }; }""")
    ck("Lens placed beside a spawned creature", info['placed'], info)
    for _ in range(60):
      await pg.wait_for_timeout(500)
      k = await pg.evaluate("() => ({...window.__eng.killsByWeapon})")
      if k.get('lens', 0) >= 1: break
    ck("Engine books the kill to the Lens", k.get('lens', 0) >= 1, k)
    ck("No Archer kills on a map with no Archer", k.get('archer', 0) == 0, k)
    await pg.evaluate("() => { const e = window.__eng; e.creatures.forEach(c => { c.alive = false; }); e.finishBattle(true, false); }")
    ok = pg.get_by_role("button", name="OK", exact=True)
    if await ok.count(): await ok.first.click()
    rows = []
    for _ in range(40):
      await pg.wait_for_timeout(500)
      rows = await pg.evaluate("""() => { const h = [...document.querySelectorAll('h2')].find(x => x.innerText.trim() === 'This level');
        if (!h) return null; const sec = h.closest('section');
        return [...sec.querySelectorAll('div.rounded-xl')].map(r => r.innerText.replace(/\\s+/g, ' ').trim()); }""")
      if rows: break
    ck("Level Report opened (This level card)", rows is not None, rows)
    lens = [r for r in (rows or []) if r.startswith('Sentinel Lens')]
    ck("This level card has a Sentinel Lens row with the kill", bool(lens) and re.search(r'\b1\b', lens[0]), rows)
    ck("This level card has no Archer row", not any('Archer' in r for r in (rows or [])), rows)
    await pg.screenshot(path=f"/home/claude/tests/s211_report_{Wd}.png")
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
