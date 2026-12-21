"""S-326 to S-329 in headless Chrome (Words batch as built): Storm Gantry opens after Cloud Deck with its 76 words and
runes, long words split in 2 to 4 tiles, the lock bar shows the two new locks, the live manifests hold the new clips and
rule lines, and every new clip ends inside its sound file (the S-319 and S-328 failure: a manifest synced without its
sound file). S-337: clips may be in words/ or words2/; each is checked against its own file. Cloud Deck keeps its own map and words. Console clean.
Usage: python3 -I s327_words_play.py WIDTH HEIGHT [PORT]"""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l4_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal')
    await pg.wait_for_timeout(1200)
    info = await pg.evaluate("""() => { const e = window.__eng, L = e.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length,
      words: L.realWords.map(w => w.w), runes: L.runes.map(w => w.w),
      split: L.realWords.every(w => w.tiles.length >= 2 && w.tiles.length <= 4 && w.tiles.join('') === w.w),
      four: L.realWords.filter(w => w.tiles.length === 4).map(w => w.w), scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
    ck("World 6 Level 4 opens as Storm Gantry with 76 words and runes, locks multi3 and v_v", info['id'] == 'w6-l4' and info['name'] == 'Storm Gantry' and info['n'] == 76 and info['locks'] == ['multi3', 'v_v'], {k: info[k] for k in ('id', 'name', 'n', 'locks')})
    ck("every word's tiles spell it in 2 to 4 parts; helicopter has four", info['split'] and 'helicopter' in info['four'], info['four'])
    ck("telescope, thunderstorm and druen in; asteroid, disaster and bruen out", all(w in info['words'] for w in ('telescope', 'thunderstorm')) and 'druen' in info['runes'] and not any(w in info['words'] + info['runes'] for w in ('asteroid', 'disaster', 'bruen')))
    ck("no sideways scroll", not info['scrollX'])
    txt = await pg.evaluate("() => document.body.innerText")
    ck("the lock bar shows long word and v | v", 'long word' in txt and 'v | v' in txt)
    await pg.screenshot(path=f"{OUT}/w6l4_words_{Wd}.png")
    m = await pg.evaluate("""async () => {
      // S-337: word clips may live in words/ or words2/; each clip is checked against its own sound file.
      const w1 = await (await fetch('assets/audio/words/manifest.json')).json(), um = await (await fetch('assets/audio/ui/manifest.json')).json();
      const w2r = await fetch('assets/audio/words2/manifest.json'); const w2 = await w2r.json().catch(() => null) || { en: {} }; const has2 = Object.keys(w2.en).length > 0;
      const wm = { en: Object.assign({}, w1.en, w2.en) }, packOf = k => (k in w2.en ? 'words2' : 'words');
      const dur = src => new Promise(r => { const a = new Audio(); a.preload = 'metadata'; a.onloadedmetadata = () => r(a.duration); a.onerror = () => r(-1); a.src = src; });
      const want = ['fantastic','syl:fan','syl:tas','syl:tic','helicopter','lion','syl:li','syl:on','telescope','druen','syl:i_soft','syl:di_ee','fantostic','fanpastic','gigontic'];
      const L = window.__eng.level, keys = L.realWords.concat(L.runes).map(w => w.w);
      const wd = await dur('assets/audio/words/sprite.mp3'), ud = await dur('assets/audio/ui/sprite.mp3');
      const w2d = has2 ? await dur('assets/audio/words2/sprite.mp3') : 0, end = { words: wd, words2: w2d };
      const past = keys.filter(k => wm.en[k] && wm.en[k][0] + wm.en[k][1] > end[packOf(k)] + 0.05);
      return { miss: want.filter(k => !wm.en[k]).concat(['rule.multi3.v1','rule.v_v.v1'].filter(k => !um.en[k])), wd, ud, past: past.length, sample: past.slice(0, 6),
        rulePast: ['rule.multi3.v1','rule.v_v.v1'].filter(k => um.en[k] && um.en[k][0] + um.en[k][1] > ud + 0.05) }; }""")
    ck("the live manifests have the new clips and both rule lines (sample of 17)", m['miss'] == [], m['miss'])
    ck("every Storm Gantry word and rune clip ends inside its own words sound file (words or words2)", m['past'] == 0, f"{m['past']} past the end of {m['wd']:.1f} s, e.g. {m['sample']}")
    ck("both rule lines end inside the UI sound file", m['rulePast'] == [], m['rulePast'])
    ck("console clean", not errs_of(pg), errs_of(pg)[:4])
    await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=3, diff='Normal')
    await pg.wait_for_timeout(700)
    h = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, bd: L.backdropImage, n: L.realWords.length + L.runes.length, two: L.realWords.every(w => w.tiles.length === 2) }; }")
    ck("Cloud Deck keeps its own map, 76 words and runes, two tiles each", h['id'] == 'w6-l3' and 'cloud_deck' in h['bd'] and h['n'] == 76 and h['two'], h)
    ck("console clean on Cloud Deck", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]
  print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
