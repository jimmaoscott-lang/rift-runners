"""S-359 to S-361 in headless Chrome (Words batch as built): Overlord Spire opens after Storm Gantry as a boss level with
its 76 words and runes and four locks, every clip its words, orders and Seal need is in a sound file and ends inside it, the five S-361
clips decode with sound, a Battle Order opens before Wave 3, and every word on it plays its own clip when tapped. Storm Gantry
keeps its own words. Console clean. Needs a server that answers byte ranges (vite preview).
Usage: python3 s359_words_play.py WIDTH HEIGHT [PORT]   (with PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder)"""
import asyncio, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w6l5_shots'); os.makedirs(OUT, exist_ok=True)
NEW = ['alone', 'behind', 'escort', 'overlord', 'zigzag']
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
HOOK = r"""() => { window.__played = [];
  const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push({ d }); return o.apply(this, arguments); };
  const ss = speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak = u => { window.__played.push({ tts: u.text }); try { ss(u) } catch (e) {} }; }"""
AUDIO = r"""async (NEW) => {
  const g = async n => (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en, w1 = await g('words'), w2 = await g('words2');
  const dur = src => new Promise(r => { const a = new Audio(); a.preload = 'metadata'; a.onloadedmetadata = () => r(a.duration); a.onerror = () => r(-1); a.src = src; });
  const d1 = await dur('assets/audio/words/sprite.mp3'), d2 = await dur('assets/audio/words2/sprite.mp3');
  const L = window.__eng.level, keys = L.realWords.concat(L.runes).flatMap(w => [w.w, ...(w.options || [])]).concat(NEW);
  const miss = keys.filter(k => !w1[k] && !w2[k]), past = keys.filter(k => w2[k] ? w2[k][0] + w2[k][1] > d2 + 0.05 : w1[k] && w1[k][0] + w1[k][1] > d1 + 0.05);
  const c = new OfflineAudioContext(1, 1, 24000), full = (await c.decodeAudioData(await (await fetch('assets/audio/words2/sprite.mp3')).arrayBuffer())).getChannelData(0);
  const peak = {}; for (const k of NEW) { let p = 0; const [s, d] = w2[k] || [0, 0]; for (let i = Math.round(s * 24000); i < (s + d) * 24000; i++) p = Math.max(p, Math.abs(full[i] || 0)); peak[k] = +(20 * Math.log10(p || 1e-9)).toFixed(1); }
  return { n: keys.length, miss, past, peak, d2, w: Object.fromEntries(Object.entries({ ...w1, ...w2 }).map(([k, v]) => [k, v[1]])) }; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    pg = await W.open_level(b, Wd, Ht, world=6, level=5, diff='Normal'); await pg.wait_for_timeout(1200)
    i = await pg.evaluate("""() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, real: L.realWords.length, runes: L.runes.length,
      split: L.realWords.every(w => w.tiles.length >= 2 && w.tiles.join('') === w.w), scrollX: document.documentElement.scrollWidth > innerWidth, txt: document.body.innerText }; }""")
    ck("World 6 Level 5 opens as Overlord Spire, 64 words and 12 runes", (i['id'], i['name'], i['real'], i['runes']) == ('w6-l5', 'Overlord Spire', 64, 12), (pg._picked, i['real'], i['runes']))
    ck("every word's tiles spell it", i['split']); ck("no sideways scroll", not i['scrollX'])
    low = i['txt'].lower()
    ck("four locks, and the lock bar names them", i['locks'] == ['vccv', 'open', 'cle', 'multi3'] and 'long word' in low and 'open' in low and re.search(r'c\s*\+\s*le', low) and re.search(r'vc\s*[/|]\s*cv', low), re.findall(r'[^\n]*(?:vc|le|open|long word)[^\n]*', low)[:8])
    await pg.screenshot(path=f"{OUT}/w6l5_words_{Wd}.png")
    a = await pg.evaluate(AUDIO, NEW)
    ck("every word, rune and tap choice has a clip, inside its sound file", not a['miss'] and not a['past'], (a['n'], a['miss'][:5], a['past'][:5]))
    ck("the five new clips have sound (peak near -3 dB)", all(-6 < x < 0 for x in a['peak'].values()), a['peak'])
    await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(1000)
    card = pg.locator('[data-testid="battle-order-card"]'); n = await card.count()
    ck("a Battle Order opens before Wave 3", n == 1, (await card.inner_text())[:200].replace('\n', ' ') if n else '')
    if n:
      await pg.screenshot(path=f"{OUT}/w6l5_order_{Wd}.png"); await pg.evaluate(HOOK)
      ws = card.locator('p').first.locator('button'); bad = []; tot = await ws.count()
      for k in range(tot):
        t = re.sub(r"[^a-z']", '', (await ws.nth(k).inner_text()).lower()); await pg.evaluate("() => { window.__played = []; }")
        await ws.nth(k).click(); await pg.wait_for_timeout(700)
        got = await pg.evaluate("() => window.__played")
        if not any(abs((x.get('d') or -1) - a['w'].get(t, -9)) < 1e-3 for x in got): bad.append((t, got))
      ck("every word on the order plays its own clip when tapped", tot > 3 and not bad, (tot, bad[:4]))
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    pg = await W.open_level(b, Wd, Ht, world=6, level=4, diff='Normal'); await pg.wait_for_timeout(700)
    h = await pg.evaluate("() => { const L = window.__eng.level; return [L.id, L.realWords.length, L.runes.length, L.vowels.join()]; }")
    ck("Storm Gantry keeps its own words and locks", h == ['w6-l4', 64, 12, 'multi3,v_v'], h); ck("console clean on Storm Gantry", not errs_of(pg), errs_of(pg)[:4])
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
