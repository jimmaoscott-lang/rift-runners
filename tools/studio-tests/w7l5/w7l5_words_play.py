"""S-434 and S-435 in headless Chrome: Keeper Throne opens in World 7 with 76 words and runes and four locks. A miss opens a rule card
of the level the word came from; the tiles are the word's own. With a stand-in for the speech worker, "protect" said for protection
opens the Sound check and a whole "protection" passes. A Battle Order opens before Wave 3. CLIPS=1 also checks the clips.
Usage: python3 w7l5_words_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder)"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import STATE, crystals
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w7l5_shots'); os.makedirs(OUT, exist_ok=True)
# Env PART=1, 2 or 3 splits the words so three runs can go side by side; unset runs them all.
WORDS = ['stopped', 'branches', 'planning', 'suddenly', 'strongest', 'fearless', 'darkness', 'unexpected', 'recharge', 'prevent', 'disappear', 'explosion', 'creature', 'invisible', 'inspect']
if os.environ.get('PART'): WORDS = WORDS[int(os.environ['PART']) - 1::3]
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
HOOK = r"""() => { window.__played = []; const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push(d); return o.apply(this, arguments); }; }"""
DUR = "async (k) => { for (const n of ['words2', 'words']) { const m = await (await fetch(`assets/audio/${n}/manifest.json`)).json(); if (m.en[k]) return m.en[k][1]; } return null; }"
def reply(word, ph, ok):
  return dict(status='Success', heard=word if ok else word[:-2], word=dict(word=word, accuracy=92 if ok else 60, error='None', phonemes=[dict(p=p, score=q, best=[dict(p=p if q > 50 else 't', score=100)]) for p, q in ph]))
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
    pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal', extra_settings={'tapOnlyMode': True}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000)
    i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
    ck("World 7 Level 5 opens as Keeper Throne, 76 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w7-l5', 'Keeper Throne', 76, ['ed', 'ly', 're', 'tion_sion']), [i['id'], i['name'], i['n'], i['locks']])
    ck("the lock bar shows the four locks", all(k in i['t'] for k in ('-ed', '-ly', 're-', '-tion, -sion')), re.findall(r"[^\n]*-(?:ed|ly|tion)[^\n]*|re-[^\n]*", i['t'])[:6]); ck("no sideways scroll", not i['x'])
    await pg.evaluate("() => { const e = window.__eng; e.paused = true; }")
    for w in WORDS:
      ok = await swap(pg, w); t = await wrong(pg, w); ck(f"a miss on {w} opens a rule card", ok and len(t) > 40, t[:110].replace('\n', ' ')); await pg.wait_for_timeout(150); await pg.screenshot(path=f"{OUT}/w7l5_card_{w}_{Wd}.png")
      if t:
        fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]')?.getBoundingClientRect(); return d && d.top >= 0 && d.bottom <= innerHeight; }"); ck(f"the {w} card fits the screen", fit); await close(pg)
      tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())")
      want = await pg.evaluate("(w) => window.__eng.level.realWords.find(e => e.w === w).tiles", w); ck(f"tiles of {w}: {' | '.join(want)}", tiles == want, tiles); await right(pg, w)
    if os.environ.get('CLIPS'):
      miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en);
        return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).filter(k => !m[k]); }"""); ck("every word and choice has a clip", not miss, miss[:8])
    await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(1200)
    c = pg.locator('[data-testid="battle-order-card"]'); n = await c.count(); ck("a Battle Order opens before Wave 3", n == 1, (await c.inner_text())[:120].replace('\n', ' ') if n else ''); await pg.screenshot(path=f"{OUT}/w7l5_order_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    # The World 7 mic rules run here too: a base word said without its ending opens the Sound check; the whole word passes.
    PRO = [('p', 92), ('ɹ', 90), ('ə', 88), ('t', 91), ('ɛ', 92), ('k', 90)]
    for word, ph, good, say in (('protection', PRO + [('ʃ', 90), ('ə', 88), ('n', 90)], True, ''), ('protection', PRO + [('ʃ', 4), ('ə', 3), ('n', 2)], False, 'protect')):
      async def route(r, _q=None, word=word, ph=ph, good=good):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(word, ph, good)))
        else: await r.continue_()
      async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
      pg = await W.open_level(b, Wd, Ht, world=7, level=5, diff='Normal', extra_settings={'speakFirst': 2}, before_goto=bg); await pg.wait_for_timeout(1200)
      ok = await swap(pg, word); c0 = await crystals(pg)
      await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); st = {}
      for _ in range(40):
        await pg.wait_for_timeout(300); st = await pg.evaluate(STATE)
        if st['label'] or await pg.evaluate(WORD) != word: break
      if good: ck(f'a whole "{word}" passes on the mic', ok and not st['label'] and (await pg.evaluate(WORD) != word or (await crystals(pg) or 0) > (c0 or 0)))
      else:
        ch = await pg.evaluate(CHOICES); ck(f'"{say}" for {word} opens the Sound check', st['label'] and word in ch and st['choicesOnScreen'], [ch, st]); await pg.screenshot(path=f"{OUT}/w7l5_soundcheck_{Wd}.png")
      ck("console clean on the mic run", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
