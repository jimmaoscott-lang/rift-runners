"""S-395 and S-396 in headless Chrome: Gilded Crypt opens in World 7 with 76 words and runes and four locks. In the Forge the
first miss opens the "what a prefix is" card, then each lock's own card; the tiles (un | lock) play un and lock. With a stand-in
for the speech worker, "lock" said for unlock does not pass, and a whole "unlock" does. A Battle Order opens before Wave 3.
S404=1 (after S-404): "lock" opens the Sound check (unlock or lock). CLIPS=1 (after S-398) also checks every clip.
Usage: python3 w7l3_words_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder)"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import STATE, crystals
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/w7l3_shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""), flush=True)
def errs_of(pg): return [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
HOOK = r"""() => { window.__played = []; const o = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (w, off, d) { window.__played.push(d); return o.apply(this, arguments); }; }"""
DUR = "async (k) => { for (const n of ['words2', 'words']) { const m = await (await fetch(`assets/audio/${n}/manifest.json`)).json(); if (m.en[k]) return m.en[k][1]; } return null; }"
def reply(whole):
  ph = [('ʌ', 88 if whole else 4), ('n', 88 if whole else 3), ('l', 92), ('ɑ', 90), ('k', 88)]
  ph = [dict(p=p, score=q, best=[dict(p=p if q > 50 else 'h', score=100)]) for p, q in ph]
  return dict(status='Success', heard='unlock' if whole else 'lock', word=dict(word='unlock', accuracy=90 if whole else 62, error='None', phonemes=ph))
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
    pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal', extra_settings={'tapOnlyMode': True}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000)
    i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
    ck("World 7 Level 3 opens as Gilded Crypt, 76 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w7-l3', 'Gilded Crypt', 76, ['un', 're', 'pre', 'dis_mis']))
    ck("the lock bar shows the four locks", all(k in i['t'] for k in ('un-', 're-', 'pre-', 'dis-, mis-'))); ck("no sideways scroll", not i['x'])
    await pg.evaluate("() => { const e = window.__eng; e.paused = true; }")
    ok = await swap(pg, 'unlock'); t = await wrong(pg, 'unlock')
    ck("the first miss opens the card that says what a prefix is", ok and 'a word part that goes first' in t, t[:160]); await pg.wait_for_timeout(300); await pg.screenshot(path=f"{OUT}/w7l3_prefix_card_{Wd}.png")
    fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]').getBoundingClientRect(); return d.top >= 0 && d.bottom <= innerHeight; }"); ck("the card fits the screen", fit); await close(pg); await right(pg, 'unlock')
    for w, say in (('unsafe', 'not, or the other way'), ('restart', 'again or back'), ('prepaid', 'means before'), ('mistake', 'means wrong')):
      ok = await swap(pg, w); t = await wrong(pg, w); ck(f"a miss on {w} opens its own card", ok and say in t, t[:120]); await pg.wait_for_timeout(200); await pg.screenshot(path=f"{OUT}/w7l3_card_{w}_{Wd}.png")
      fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]').getBoundingClientRect(); return d.top >= 0 && d.bottom <= innerHeight; }"); ck(f"the {w} card fits the screen", fit); await close(pg); await right(pg, w)
    for w, want in (('unexpected', ['un', 'ex', 'pect', 'ed']), ('misunderstand', ['mis', 'un', 'der', 'stand']), ('unlock', ['un', 'lock'])):
      await swap(pg, w); t = await wrong(pg, w); await (close(pg) if t else pg.wait_for_timeout(300)); tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())"); m = await pg.locator('[data-split-mark]').count()
      off = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].some(e => e.getBoundingClientRect().right > innerWidth)")
      ck(f"Forge tiles are {' | '.join(want)} with one split mark after the prefix, on the screen", tiles == want and m == 1 and not off, (tiles, m)); await pg.screenshot(path=f"{OUT}/w7l3_forge_{w}_{Wd}.png")
      if w != 'unlock': await right(pg, w)
    await pg.evaluate(HOOK); got = []
    for k in range(2):
      await pg.evaluate("() => { window.__played = []; }"); await pg.locator('button[title="Tap to hear this part"]').nth(k).click()
      for _ in range(25):  # the first tap loads a 6 MB sound file
        await pg.wait_for_timeout(200); g = await pg.evaluate("() => window.__played")
        if g: break
      got.append(g)
    want = [await pg.evaluate(DUR, 'syl:un'), await pg.evaluate(DUR, 'lock')]
    ck("the prefix tile plays un, the base tile plays lock", all(any(abs((x or -1) - w) < 1e-3 for x in g) for g, w in zip(got, want)), (got, want))
    if os.environ.get('CLIPS'):
      miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en);
        return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).concat(['syl:un', 'syl:re', 'syl:pre', 'syl:dis', 'syl:mis']).filter(k => !m[k]); }"""); ck("every word, choice and prefix has a clip", not miss, miss[:8])
    await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(1200)
    c = pg.locator('[data-testid="battle-order-card"]'); n = await c.count(); ck("a Battle Order opens before Wave 3", n == 1, (await c.inner_text())[:120].replace('\n', ' ') if n else ''); await pg.screenshot(path=f"{OUT}/w7l3_order_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    for whole in (False, True):
      async def route(r, _q=None, whole=whole):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(whole)))
        else: await r.continue_()
      async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
      pg = await W.open_level(b, Wd, Ht, world=7, level=3, diff='Normal', extra_settings={'spanishL1Voice': False, 'speakFirst': 2}, before_goto=bg); await pg.wait_for_timeout(1200)
      ok = await swap(pg, 'unlock'); c0 = await crystals(pg)
      await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); st = {}
      for _ in range(40 if whole or os.environ.get('S404') else 15):
        await pg.wait_for_timeout(300); st = await pg.evaluate(STATE)
        if st['label'] or await pg.evaluate(WORD) != 'unlock': break
      if whole: ck('a whole "unlock" passes on the mic', ok and not st['label'] and await pg.evaluate(WORD) != 'unlock' or (await crystals(pg) or 0) > (c0 or 0))
      elif not os.environ.get('S404'): ck('before S-404: "lock" for unlock is not a pass', ok and await pg.evaluate(WORD) == 'unlock' and (await crystals(pg) or 0) <= (c0 or 0))
      else:
        ch = await pg.evaluate(CHOICES); ck('"lock" for unlock opens the Sound check with two choices, Spanish fit off', st['label'] and sorted(ch) == ['lock', 'unlock'] and st['choicesOnScreen'], ch)
        await pg.screenshot(path=f"{OUT}/w7l3_soundcheck_{Wd}.png")
        await pg.locator(f'button[aria-label="Sound {ch.index("unlock") + 1}"]').click(); await pg.wait_for_timeout(200); c0 = await crystals(pg)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(800); c1 = await crystals(pg)
        ck("the right tap pays like a read word", (c1 or 0) - (c0 or 0) >= 18, (c0, c1))
      ck("console clean on the mic run", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
