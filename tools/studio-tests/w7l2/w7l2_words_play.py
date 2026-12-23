"""S-381 to S-385 in headless Chrome: Rune Hall opens in World 7 with 76 words and runes and four locks. In the Forge a wrong
tap opens the -ness card, later the y to i card, and the tiles (quick | ly) play quick and the ly part. With a stand-in for the
speech worker: "dark" said for darkness opens the Sound check (darkness or dark) with the Spanish fit off, the right tap pays,
and a whole "darkness" passes. A Battle Order opens before Wave 3. CLIPS=1 (after S-385) also checks every clip.
Usage: python3 w7l2_words_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder)"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import STATE, crystals
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w7l2_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
HOOK = r"""() => { window.__played = []; const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push(d); return o.apply(this, arguments); }; }"""
DUR = "async (k) => { for (const n of ['words2', 'words']) { const m = await (await fetch(`assets/audio/${n}/manifest.json`)).json(); if (m.en[k]) return m.en[k][1]; } return null; }"
def reply(end):
  ph = [('d', 92), ('ɑɹ', 90), ('k', 88)]
  ph = [dict(p=p, score=s, best=[dict(p=p, score=100)]) for p, s in ph]
  ph += [dict(p=p, score=88 if end else 4, best=[dict(p=p if end else 'k', score=100)]) for p in ('n', 'ə', 's')]
  return dict(status='Success', heard='darkness' if end else 'dark', word=dict(word='darkness', accuracy=90 if end else 66, error='None', phonemes=ph))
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
    pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal', extra_settings={'tapOnlyMode': True}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000)
    i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
    ck("World 7 Level 2 opens as Rune Hall, 76 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w7-l2', 'Rune Hall', 76, ['er_est', 'ly', 'ful_less', 'ness_ment']))
    ck("the lock bar shows the four locks", all(k in i['t'] for k in ('-er, -est', '-ly', '-ful, -less', '-ness, -ment'))); ck("no sideways scroll", not i['x'])
    await pg.evaluate("() => { const e = window.__eng; e.paused = true; }")
    ok = await swap(pg, 'darkness'); t = await wrong(pg, 'darkness')
    ck("first miss on a -ness word opens the -ness and -ment card", ok and 'a thing you can name' in t, t[:120]); await close(pg); await right(pg, 'darkness')
    ok = await swap(pg, 'happiness'); t = await wrong(pg, 'happiness')
    ck("happiness then opens the y to i card", ok and 'change the y to i' in t, t[:120])
    await pg.wait_for_timeout(300); await pg.screenshot(path=f"{OUT}/w7l2_ytoi_card_{Wd}.png")
    fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]').getBoundingClientRect(); return d.top >= 0 && d.bottom <= innerHeight; }"); ck("the card fits the screen", fit); await close(pg)
    tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())")
    ck("Forge tiles are happi | ness with one split mark", tiles == ['happi', 'ness'] and await pg.locator('[data-split-mark]').count() == 1, tiles)
    await pg.screenshot(path=f"{OUT}/w7l2_forge_{Wd}.png"); await swap(pg, 'quickly'); await pg.evaluate(HOOK); got = []
    for k in range(2):
      await pg.evaluate("() => { window.__played = []; }"); await pg.locator('button[title="Tap to hear this part"]').nth(k).click(); 
      for _ in range(25):  # the first tap loads a 6 MB sound file
        await pg.wait_for_timeout(200); g = await pg.evaluate("() => window.__played")
        if g: break
      got.append(g)
    want = [await pg.evaluate(DUR, 'quick'), await pg.evaluate(DUR, 'syl:ly')]
    ck("the base tile plays quick, the ending tile plays ly", all(any(abs((x or -1) - w) < 1e-3 for x in g) for g, w in zip(got, want)), (got, want))
    if os.environ.get('CLIPS'):
      miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en);
        return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).concat(['syl:er', 'syl:est', 'syl:ly', 'syl:ful', 'syl:less', 'syl:ness', 'syl:ment']).filter(k => !m[k]); }"""); ck("every word, choice and ending has a clip", not miss, miss[:8])
    await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(1200)
    c = pg.locator('[data-testid="battle-order-card"]'); n = await c.count(); ck("a Battle Order opens before Wave 3", n == 1, (await c.inner_text())[:120].replace('\n', ' ') if n else ''); await pg.screenshot(path=f"{OUT}/w7l2_order_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    for end in (False, True):
      async def route(r, _q=None, end=end):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(end)))
        else: await r.continue_()
      async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
      pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal', extra_settings={'spanishL1Voice': False, 'speakFirst': 2}, before_goto=bg); await pg.wait_for_timeout(1200)
      ok = await swap(pg, 'darkness'); c0 = await crystals(pg)
      await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); st = {}
      for _ in range(40):
        await pg.wait_for_timeout(300); st = await pg.evaluate(STATE)
        if st['label'] or await pg.evaluate(WORD) != 'darkness': break
      if end: ck('a whole "darkness" passes on the mic', ok and not st['label'] and await pg.evaluate(WORD) != 'darkness' or (await crystals(pg) or 0) > (c0 or 0))
      else:
        ch = await pg.evaluate(CHOICES); ck('"dark" for darkness opens the Sound check with two choices, Spanish fit off', st['label'] and sorted(ch) == ['dark', 'darkness'] and st['choicesOnScreen'], ch)
        await pg.screenshot(path=f"{OUT}/w7l2_soundcheck_{Wd}.png")
        await pg.locator(f'button[aria-label="Sound {ch.index("darkness") + 1}"]').click(); await pg.wait_for_timeout(200); c0 = await crystals(pg)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(800); c1 = await crystals(pg)
        ck("the right tap pays like a read word", (c1 or 0) - (c0 or 0) >= 18, (c0, c1))
      ck("console clean on the mic run", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    # The checker's own replies (ending_replies.json): it writes "faster" for both.
    rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ending_replies.json'), encoding='utf8'))['rows']
    for said in ('fastest', 'faster'):
      x = dict(next(q for q in rows if q['said'] == said and q['ref'] == 'faster' and q['voice'] == 'en-us')); ph = [dict(p=q, score=90, best=[dict(p=q, score=100)]) for q in ('f', 'æ', 's', 't')] + x['phonemes'][-1:]
      body = dict(status='Success', heard=x['heard'], word=dict(word='faster', accuracy=x['accuracy'], error='None', phonemes=ph))
      async def route2(r, _q=None, body=body):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(body))
        else: await r.continue_()
      async def bg2(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route2)
      pg = await W.open_level(b, Wd, Ht, world=7, level=2, diff='Normal', extra_settings={'spanishL1Voice': False, 'speakFirst': 2}, before_goto=bg2); await pg.wait_for_timeout(1200)
      ok = await swap(pg, 'faster'); await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); st = {}
      for _ in range(40):
        await pg.wait_for_timeout(300); st = await pg.evaluate(STATE)
        if st['label'] or await pg.evaluate(WORD) != 'faster': break
      ch = await pg.evaluate(CHOICES)
      if said == 'faster': ck('a real "faster" passes on the mic', ok and not st['label'] and await pg.evaluate(WORD) != 'faster')
      else:  # before S-384 fastest has no clip, so the word's three choices show
        ck('"fastest" for faster opens the Sound check with fastest as a choice, no pass', ok and st['label'] and {'faster', 'fastest'} <= set(ch), ch); await pg.screenshot(path=f"{OUT}/w7l2_fastest_{Wd}.png")
      ck(f"console clean ({said})", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
