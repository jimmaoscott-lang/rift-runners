"""S-368 to S-372 in headless Chrome: Vault Gate opens in World 7 with 76 words and runes and three locks. In the Forge a wrong
tap opens the -ed card, later the doubling card, and the tiles (stopp | ed) play stop and the t sound. With a stand-in for the
speech worker: "jump" said for jumped opens the Sound check (jumped or jump) with the Spanish fit off, the right tap pays, and
a whole "jumped" passes. A Battle Order opens before Wave 3. CLIPS=1 (after S-372) also checks every clip.
Usage: python3 w7l1_words_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder)"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import STATE, crystals
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w7l1_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
HOOK = r"""() => { window.__played = []; const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push(d); return o.apply(this, arguments); }; }"""
DUR = "async (k) => { for (const n of ['words2', 'words']) { const m = await (await fetch(`assets/audio/${n}/manifest.json`)).json(); if (m.en[k]) return m.en[k][1]; } return null; }"
def reply(end):
  ph = [('dʒ', 92), ('ʌ', 90), ('m', 88), ('p', 86)]
  ph = [dict(p=p, score=s, best=[dict(p=p, score=100)]) for p, s in ph] + [dict(p='t', score=88 if end else 4, best=[dict(p='t' if end else 'p', score=100)])]
  return dict(status='Success', heard='jumped' if end else 'jump', word=dict(word='jumped', accuracy=90 if end else 72, error='None', phonemes=ph))
FORGE = r"""() => { const el = [...document.querySelectorAll('*')].find(e => Object.keys(e).some(k => k.startsWith('__reactFiber')));
  let f = el[Object.keys(el).find(k => k.startsWith('__reactFiber'))]; while (f.return) f = f.return; const st = [f.stateNode.current];
  while (st.length) { const x = st.pop(); if (x.sibling) st.push(x.sibling); if (x.child) st.push(x.child); if (typeof x.type !== 'function') continue;
    const hs = []; let h = x.memoizedState; while (h && hs.length < 200) { hs.push(h); h = h.next; }
    const cur = hs.find(h => { const v = h && h.memoizedState; return v && typeof v === 'object' && !Array.isArray(v) && typeof v.w === 'string' && Array.isArray(v.options) && h.queue && h.queue.dispatch; });
    if (cur) return { cur, ch: hs[hs.indexOf(hs.find(h => { const v = h && h.memoizedState; return h.queue && h.queue.dispatch && Array.isArray(v) && (v.length === 2 || v.length === 3) && v.every(z => typeof z === 'string'); }))] }; }
  return null; }"""
WORD = "() => (" + FORGE + ")()?.cur.memoizedState.w || null"
CHOICES = "() => (" + FORGE + ")()?.ch?.memoizedState || null"
SWAP = "(w) => { const r = (" + FORGE + ")(), lv = window.__eng.level, e = [...lv.realWords, ...lv.runes].find(e => e.w === w); r.cur.queue.dispatch({ ...e }); if (r.ch) r.ch.queue.dispatch([e.options[0], e.w, e.options[1]]); }"
async def swap(pg, w):
  for _ in range(8):
    await pg.evaluate(SWAP, w); await pg.wait_for_timeout(500)
    if await pg.evaluate(WORD) == w: return True
  return False
async def right(pg, w):
  ch = await pg.evaluate(CHOICES); await pg.locator(f'button[aria-label="Sound {ch.index(w) + 1}"]').click(); await pg.wait_for_timeout(200)
  await pg.get_by_role('button', name=re.compile('^Forge')).first.click()
  for _ in range(20):
    await pg.wait_for_timeout(300)
    if await pg.evaluate(WORD) != w: break
  await pg.wait_for_timeout(500)
async def wrong(pg, w):
  ch = await pg.evaluate(CHOICES); i = next(k for k, x in enumerate(ch) if x != w)
  await pg.locator(f'button[aria-label="Sound {i + 1}"]').click(); await pg.wait_for_timeout(300)
  await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(700)
  return await pg.evaluate("() => [...document.querySelectorAll('[role=dialog]')].map(e => e.innerText).join(' ')")
async def close(pg):
  g = pg.get_by_role('button', name='Got it')
  for _ in range(60):
    if await g.count() and await g.first.is_enabled(): await g.first.click(); break
    await pg.wait_for_timeout(400)
  await pg.wait_for_timeout(400)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal', extra_settings={'tapOnlyMode': True}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000)
    i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
    ck("World 7 Level 1 opens as Vault Gate, 76 words and runes, three locks", (i['id'], i['name'], i['n'], i['locks']) == ('w7-l1', 'Vault Gate', 76, ['s_es', 'ed', 'ing']))
    ck("the lock bar shows -s, -es and -ed and -ing", all(k in i['t'] for k in ('-s, -es', '-ed', '-ing'))); ck("no sideways scroll", not i['x'])
    await pg.evaluate("() => { const e = window.__eng; e.paused = true; }")
    ok = await swap(pg, 'jumped'); t = await wrong(pg, 'jumped')
    ck("first miss on an -ed word opens the -ed card", ok and 'It has three sounds' in t, t[:120]); await close(pg); await right(pg, 'jumped')
    ok = await swap(pg, 'stopped'); t = await wrong(pg, 'stopped')
    ck("a doubling word then opens the doubling card", ok and 'double that letter' in t, t[:120])
    await pg.wait_for_timeout(300); await pg.screenshot(path=f"{OUT}/w7l1_dbl_card_{Wd}.png")
    fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]').getBoundingClientRect(); return d.top >= 0 && d.bottom <= innerHeight; }"); ck("the card fits the screen", fit); await close(pg)
    tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())")
    ck("Forge tiles are stopp | ed with one split mark", tiles == ['stopp', 'ed'] and await pg.locator('[data-split-mark]').count() == 1, tiles)
    await pg.screenshot(path=f"{OUT}/w7l1_forge_{Wd}.png"); await pg.evaluate(HOOK); got = []
    for k in range(2):
      await pg.evaluate("() => { window.__played = []; }"); await pg.locator('button[title="Tap to hear this part"]').nth(k).click(); await pg.wait_for_timeout(900); got.append(await pg.evaluate("() => window.__played"))
    want = [await pg.evaluate(DUR, 'stop'), await pg.evaluate(DUR, 'snd:t')]
    ck("the base tile plays stop, the ending tile plays the t sound", all(any(abs((x or -1) - w) < 1e-3 for x in g) for g, w in zip(got, want)), (got, want))
    if os.environ.get('CLIPS'):
      miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en);
        return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).concat(['syl:iz', 'syl:ing', 'syl:id']).filter(k => !m[k]); }"""); ck("every word, choice and ending has a clip", not miss, miss[:8])
    await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(1200)
    c = pg.locator('[data-testid="battle-order-card"]'); n = await c.count(); ck("a Battle Order opens before Wave 3", n == 1, (await c.inner_text())[:120].replace('\n', ' ') if n else ''); await pg.screenshot(path=f"{OUT}/w7l1_order_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    for end in (False, True):
      async def route(r, _q=None, end=end):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(end)))
        else: await r.continue_()
      async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
      pg = await W.open_level(b, Wd, Ht, world=7, level=1, diff='Normal', extra_settings={'spanishL1Voice': False, 'speakFirst': 2}, before_goto=bg); await pg.wait_for_timeout(1200)
      ok = await swap(pg, 'jumped'); c0 = await crystals(pg)
      await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); st = {}
      for _ in range(40):
        await pg.wait_for_timeout(300); st = await pg.evaluate(STATE)
        if st['label'] or await pg.evaluate(WORD) != 'jumped': break
      if end: ck('a whole "jumped" passes on the mic', ok and not st['label'] and await pg.evaluate(WORD) != 'jumped' or (await crystals(pg) or 0) > (c0 or 0))
      else:
        ch = await pg.evaluate(CHOICES); ck('"jump" for jumped opens the Sound check with two choices, Spanish fit off', st['label'] and sorted(ch) == ['jump', 'jumped'] and st['choicesOnScreen'], ch)
        await pg.screenshot(path=f"{OUT}/w7l1_soundcheck_{Wd}.png")
        await pg.locator(f'button[aria-label="Sound {ch.index("jumped") + 1}"]').click(); await pg.wait_for_timeout(200); c0 = await crystals(pg)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(800); c1 = await crystals(pg)
        ck("the right tap pays like a read word", (c1 or 0) - (c0 or 0) >= 18, (c0, c1))
      ck("console clean on the mic run", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
