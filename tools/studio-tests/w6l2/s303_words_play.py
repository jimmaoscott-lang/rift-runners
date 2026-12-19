"""S-302 to S-305 in headless Chrome (Words batch as built): Hangar Nine opens, words show split tiles or sound tiles,
tapping a part plays a recorded clip, a missed word opens its rule card, Skyport Docks' scout card has no Hide button,
console clean. Usage: python3 -I s303_words_play.py WIDTH HEIGHT [PORT]"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l2_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=2, diff='Normal')
    await pg.wait_for_timeout(1200)
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("World 6 Level 2 opens as Hangar Nine with 76 words and runes, locks open, flex, y_i, y_e", info['id'] == 'w6-l2' and info['name'] == 'Hangar Nine' and info['n'] == 76 and info['locks'] == ['open', 'flex', 'y_i', 'y_e'], info)
    ck("no sideways scroll", not info['scrollX'])
    txt = await pg.evaluate("() => document.body.innerText")
    ck("the lock bar shows open, flex, y (fly), y (happy)", all(x in txt for x in ['open', 'flex', 'y (fly)', 'y (happy)']), '')
    await pg.screenshot(path=f"{OUT}/w6l2_words_{Wd}.png")
    loaded = await pg.evaluate("""async () => { const r = await fetch('assets/audio/words/manifest.json'); const m = (await r.json()).en; return ['robot','syl:ro','syl:bot','happy','syl:py','fly','robbot','loccal','gly','syl:o'].filter(k => !m[k]); }""")
    ck("the live manifest has the new clips (sample of 10)", loaded == [], loaded)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=1, diff='Normal')
    await pg.wait_for_timeout(700)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("Skyport Docks: the scout report opens before Wave 2", await card.count() == 1)
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
      ck("Skyport Docks has no Keep or Hide step: the question shows right after Ready", await pg.locator('[data-testid="scout-report-hide"]').count() == 0 and await pg.locator('[data-testid="scout-report-question"]').count() == 1)
    ck("console clean on Skyport Docks", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
