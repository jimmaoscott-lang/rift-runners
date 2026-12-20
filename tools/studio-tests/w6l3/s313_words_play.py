"""S-312 to S-315 in headless Chrome (Words batch as built): Cloud Deck opens after Hangar Nine with its 76 words and
runes, the lock bar shows the two new locks, the live manifests hold the new clips and rule lines, Hangar Nine keeps its
own map and its scout bonus card, console clean. Usage: python3 -I s313_words_play.py WIDTH HEIGHT [PORT]"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l3_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Normal')
    await pg.wait_for_timeout(1200)
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length,
      words: L.realWords.map(w => w.w), split: L.realWords.every(w => w.tiles.length === 2 && w.targetTileIdx === 1), scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("World 6 Level 3 opens as Cloud Deck with 76 words and runes, locks cle and vcccv", info['id'] == 'w6-l3' and info['name'] == 'Cloud Deck' and info['n'] == 76 and info['locks'] == ['cle', 'vcccv'], {k: info[k] for k in ('id', 'name', 'n', 'locks')})
    ck("every word has two tiles split before the second; humble is in, rumble is out", info['split'] and 'humble' in info['words'] and 'rumble' not in info['words'])
    ck("no sideways scroll", not info['scrollX'])
    txt = await pg.evaluate("() => document.body.innerText")
    ck("the lock bar shows c + le and vcccv", 'c + le' in txt and 'vcccv' in txt)
    await pg.screenshot(path=f"{OUT}/w6l3_words_{Wd}.png")
    miss = await pg.evaluate("""async () => { const m = (await (await fetch('assets/audio/words/manifest.json')).json()).en; const u = (await (await fetch('assets/audio/ui/manifest.json')).json()).en;
      return ['candle','syl:can','syl:dle','table','syl:ta','syl:ble','hundred','syl:dred','humble','pruggle','litle','tabble','hoomble'].filter(k => !m[k]).concat(['rule.cle.v1','rule.vcccv.v1'].filter(k => !u[k])); }""")
    ck("the live manifests have the new clips and both rule lines (sample of 15)", miss == [], miss)
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=2, diff='Normal')
    await pg.wait_for_timeout(700)
    h = await pg.evaluate("() => ({ id: window.__eng.level.id, bd: window.__eng.level.backdropImage })")
    ck("Hangar Nine keeps its own map", h['id'] == 'w6-l2' and 'hangar_nine' in h['bd'], h)
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 1; e.phase = 'between'; e.crystals = 700; }")
    await pg.wait_for_timeout(900)
    card = pg.locator('[data-testid="scout-report-card"]')
    ck("Hangar Nine: the scout report opens before Wave 2", await card.count() == 1)
    if await card.count():
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(400)
      ck("Hangar Nine still offers Keep and Hide", await pg.locator('[data-testid="scout-report-hide"]').count() == 1 and await pg.locator('[data-testid="scout-report-keep"]').count() == 1)
    ck("console clean on Hangar Nine", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
