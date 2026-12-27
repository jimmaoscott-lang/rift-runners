"""S-478 to S-480 in headless Chrome: Hydra Pools words, mixed locks, rule cards, tiles, Sound check, Battle Order, and the sentence card by
tap and by mic (a stand-in for the speech worker answers, and made-up sound entries stand in for the sentence clips until S-482).
CLIPS=1 (after S-482) uses the real clips and checks they are all there.
Usage: python3 w8l3_words_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder; PART=cards, tap or mic runs one part, so three can go side by side)"""
import asyncio, json, os, re, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H), os.path.join(os.path.dirname(H), 'w7l5')]
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import STATE, crystals
F75 = os.path.join(os.path.dirname(H), 'w7l5/w7l5_words_play.py'); src = open(F75, encoding='utf8').read().replace('asyncio.run(main())', '')
PART = os.environ.pop('PART', None)
Q = {'__file__': F75, '__name__': 'w75'}; exec(compile(src, F75, 'exec'), Q)
swap, right, wrong, close, reply, errs_of, WORD, CHOICES, FORGE, R, ck = (Q[k] for k in ('swap', 'right', 'wrong', 'close', 'reply', 'errs_of', 'WORD', 'CHOICES', 'FORGE', 'R', 'ck'))
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); OUT = os.environ.get('SHOTS', '/tmp/w8l3_shots'); os.makedirs(OUT, exist_ok=True)
WORDS = [('confirm', 'mean together'), ('insist', 'in'), ('subside', 'sub-'), ('translation', 'trans-'), ('telescopic', 'means far'), ('photons', 'means light'), ('biotech', 'means life'), ('odometer', 'means measure'), ('incomplete', 'not'), ('zoology', 'the study of'), ('autonomy', 'strong beat'), ('graphical', 'ph says f'), ('methodology', '')]
LINES = {'comma': ['short pause', 'ends a sentence'], 'question': ['go up at the end'], 'exclamation': ['strong feeling'], 'quote': ['exact words']}
NEXT = "() => { const r = (" + FORGE + ")(); return r && r.cur.memoizedState.w; }"
async def to_phrase(pg):
  """Forges words by the teacher buttons' own path (tap the right choice) until a phrase card shows."""
  for k in range(9):
    if await pg.locator('[data-phrase-card]').count(): return k
    await pg.evaluate("() => { window.__eng.crystals = 100; }"); await pg.wait_for_timeout(300)  # the Forge rests when the crystals are full
    w = await pg.evaluate(WORD); await right(pg, w)
  return -1
CARD = """() => { const c = document.querySelector('[data-phrase-card]'); if (!c) return null; const mk = c.querySelector('[data-phrase-mic]'); const a = document.querySelector('aside[data-tut=forge]'), r = c.getBoundingClientRect(), f = a.getBoundingClientRect();
  return { words: [...c.querySelectorAll('[data-phrase-word]')].map(e => e.innerText.trim()), miss: [...c.querySelectorAll('[data-phrase-word=missed]')].map(e => e.innerText.trim()), choices: c.querySelectorAll('[data-phrase-choice]').length, mic: c.querySelector('[data-phrase-mic]')?.dataset.phraseMic || null,
    text: c.innerText, inside: r.left >= f.left && r.right <= f.right + 1 && r.bottom <= innerHeight && c.scrollWidth <= c.clientWidth + 1 }; }"""
FB = "() => document.querySelector('aside[data-tut=forge]').innerText"
async def cards(b):
    pg = await W.open_level(b, Wd, Ht, world=8, level=3, diff='Normal', extra_settings={'tapOnlyMode': True}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000)
    i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
    ck("World 8 Level 3 opens as Hydra Pools, 76 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w8-l3', 'Hydra Pools', 76, ['con_com', 'ex_sub', 'tele_auto', 'bio_geo']), [i['id'], i['name'], i['n'], i['locks']])
    ck("the lock bar shows the four locks", all(k in i['t'] for k in ('con-, in-', 'ex-, inter-', 'tele-, photo-', 'bio-, -meter'))); ck("no sideways scroll", not i['x'])
    await pg.evaluate("() => { window.__eng.paused = true; }"); await pg.screenshot(path=f"{OUT}/w8l3_open_{Wd}x{Ht}.png")
    for w, says in WORDS:
      print('crystals', await crystals(pg)); await pg.evaluate("() => { window.__eng.crystals = 100; }"); await pg.wait_for_timeout(200)  # the Forge rests when the crystals are full (Test 219)
      ok = await swap(pg, w); t = await wrong(pg, w); ck(f"a miss on {w} opens its rule card", ok and len(t) > 40 and (not says or says in t), t[:160].replace('\n', ' ')); await pg.screenshot(path=f"{OUT}/w8l3_card_{w}_{Wd}x{Ht}.png")
      if t:
        fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]')?.getBoundingClientRect(); return d && d.top >= 0 && d.bottom <= innerHeight; }"); ck(f"the {w} card fits the screen", fit); await close(pg)
      tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())"); want = await pg.evaluate("(w) => window.__eng.level.realWords.find(e => e.w === w).tiles", w); ck(f"tiles of {w}: {' | '.join(want)}", tiles == want, tiles); await right(pg, w)
      if await pg.locator('[data-phrase-card]').count(): await tap_right(pg)
    if os.environ.get('CLIPS'):
      miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en); return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).filter(k => !m[k]); }"""); ck("every word and choice has a clip", not miss, miss[:8])
    await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(12800)  # since S-492 a card waits up to 12 seconds for a word on screen
    c = pg.locator('[data-testid="battle-order-card"]'); n = await c.count(); ck("a Battle Order opens before Wave 3", n == 1, (await c.inner_text())[:120].replace('\n', ' ') if n else ''); await pg.screenshot(path=f"{OUT}/w8l3_order_{Wd}.png")
    ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
CH = """() => { const el = document.querySelector('[data-phrase-card]'); let f = el[Object.keys(el).find(k => k.startsWith('__reactFiber'))]; while (f && !(f.memoizedProps && f.memoizedProps.phrase)) f = f.return; const p = f.memoizedProps.phrase; let h = f.memoizedState; while (h) { const v = h.memoizedState; if (Array.isArray(v) && Array.isArray(v[0]) && v[0].includes(p.text) && v[0].length === 3) return { text: p.text, ch: v[0], word: p.word, mark: p.mark }; h = h.next; } return { text: p.text, ch: null, word: p.word }; }"""
async def tap_choice(pg, good):
  c = await pg.evaluate(CH); off = [await pg.locator(f'[data-phrase-choice="{k}"]').is_disabled() for k in (1, 2, 3)]; i = next(k for k, x in enumerate(c['ch']) if (x == c['text']) == good and not off[k]); await pg.locator(f'[data-phrase-choice="{i + 1}"]').click(); await pg.wait_for_timeout(200); await pg.locator('[data-phrase-forge]').click(); await pg.wait_for_timeout(500); return c, c['ch'][i]
async def tap_right(pg): return await tap_choice(pg, True)
async def tap(b):
    pg = await W.open_level(b, Wd, Ht, world=8, level=3, diff='Normal', extra_settings={'tapOnlyMode': True, 'spanishRules': True, 'textSize': 'xlarge'}); pg.set_default_timeout(6000); await pg.wait_for_timeout(1000); await pg.evaluate("() => { window.__eng.paused = true; window.__eng.wordsUntilWave = 60; }") # since S-471 a scout report opens before Wave 2 and holds the Forge
    k = await to_phrase(pg); c = await pg.evaluate(CARD); ck("a phrase card shows after 2 to 4 words", 2 <= k <= 4, k); q = await pg.evaluate(CH); ck("the sentence with its capital letter and marks, the line for its mark in English and Spanish, and three sound choices show; no mic button in Tap only mode", c and ' '.join(c['words']) == q['text'] and all(x in c['text'] for x in LINES[q['mark']]) and any(x in c['text'] for x in ('en español', 'En español')) and 'Sentence' in c['text'] and c['choices'] == 3 and not c['mic'], [c, q]); ck("the phrase card fits inside the Forge at the largest text size", c and c['inside']); await pg.screenshot(path=f"{OUT}/w8l3_phrase_tap_{Wd}x{Ht}.png")
    c0 = await crystals(pg); got, _ = await tap_right(pg); c1 = await crystals(pg); t = await pg.evaluate(FB); ck("the right phrase, first try, pays two tap words (48 in World 8)", c1 - c0 == 2 * round(12 * 1.15 ** 5) and not await pg.locator('[data-phrase-card]').count(), [c0, c1]); ck("the phrase is in the recent list", got['text'] in t)
    k = await to_phrase(pg); c, said = await tap_choice(pg, False); s = await pg.evaluate(CARD); w = c['text'].split(' '); d = [x for x, y in zip(w, said.split(' ')) if x != y]; ck("a wrong phrase lights the one word that differs in amber", s['miss'] == d, [s['miss'], d, said]); await pg.screenshot(path=f"{OUT}/w8l3_phrase_wrong_{Wd}x{Ht}.png")
    await tap_choice(pg, False); s = await pg.evaluate(FB); ck("after two wrong tries the phrase is said and shown", 'Listen to the sentence' in s); c0 = await crystals(pg); await tap_right(pg); c1 = await crystals(pg); ck("a shown phrase still pays a little", 0 < c1 - c0 < 48, c1 - c0)
    seen = set()  # each kind of mark fits inside the Forge at the largest text size, with the Spanish lines on
    for _ in range(14):
      if len(seen) == 4: break
      if await to_phrase(pg) < 0: break
      q = await pg.evaluate(CH); c = await pg.evaluate(CARD)
      if q['mark'] not in seen: seen.add(q['mark']); ck(f"the {q['mark']} card fits, its line is there", c['inside'] and all(x in c['text'] for x in LINES[q['mark']]), c); await pg.screenshot(path=f"{OUT}/w8l3_{q['mark']}_{Wd}x{Ht}.png")
      await tap_right(pg)
    ck("all four kinds of mark came up", len(seen) == 4, seen)
    # with two words left before a wave no phrase comes, however long it has been due
    ph = 0
    for _ in range(6):
      if await pg.locator('[data-phrase-card]').count(): await tap_right(pg)
      await pg.evaluate("() => { const e = window.__eng; e.crystals = 100; e.wordsUntilWave = 3; e.phase = 'build'; }"); await pg.wait_for_timeout(250); await right(pg, await pg.evaluate(WORD)); ph += await pg.locator('[data-phrase-card]').count()
    ck("no phrase with two words left before a wave, so the last-word warning always shows", ph == 0, ph); await pg.evaluate("() => { window.__eng.wordsUntilWave = 9; }")
    k = await to_phrase(pg); await pg.locator('[data-phrase-word]').first.click(); await pg.keyboard.press('h'); await pg.wait_for_timeout(200); ck("words and the phrase can be tapped to hear, and keys work", await pg.locator('[data-phrase-card]').count() == 1); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def mic(b):
    st = {'bad': None, 'refs': []}
    async def route(r):
      u = r.request.url
      if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
      elif '/passage' in u:
        ref = urllib.parse.unquote(u.split('ref=')[1]); st['refs'].append(ref); ws = re.findall('[a-z]+', ref.lower()); await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'words': [dict(w=w, accuracy=20 if st['bad'] == i else 95, error='Mispronunciation' if st['bad'] == i else 'None', phonemes=[]) for i, w in enumerate(ws)]}))
      elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(*st['one'])))
      else: await r.continue_()
    async def man(r):
      u = await r.fetch(); m = await u.json(); src2 = open(PHR, encoding='utf8').read(); e = next(iter(v for v in m['en'].values() if v[1] > .6))
      for t in re.findall(r'"((?:[^"\\\\]|\\\\.)*)"', src2[src2.index('W8_L3_SENTENCES'):]): m['en'].setdefault(' '.join(re.findall('[a-z]+', t.lower())), [e[0], 1.6, *e[2:]])
      await r.fulfill(status=200, content_type='application/json', body=json.dumps(m))
    PHR = os.environ.get('PHRASES') or ''
    async def bg(ctx):
      await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
      if PHR: await ctx.route(re.compile(r'.*words2/manifest.json.*'), man)
    pg = await W.open_level(b, Wd, Ht, world=8, level=3, diff='Normal', extra_settings={'speakFirst': 0}, before_goto=bg); pg.set_default_timeout(6000); await pg.wait_for_timeout(1200); await pg.evaluate("() => { window.__eng.paused = true; }")
    async def say():
      await pg.locator('[data-phrase-mic]').click()
      for _ in range(30):
        await pg.wait_for_timeout(200)
        if (await pg.evaluate(CARD) or {}).get('mic') == 'reading': break
      await pg.wait_for_timeout(1200); await pg.screenshot(path=f"{OUT}/w8l3_phrase_mic_{Wd}x{Ht}.png"); await pg.locator('[data-phrase-mic]').click(); await pg.wait_for_timeout(900)
    await to_phrase(pg); ref = (await pg.evaluate(CH))['text']; st['bad'] = 1; await say(); s = await pg.evaluate(CARD); ck("the checker gets the whole phrase", st['refs'] == [ref], [st['refs'], ref]); w1 = re.findall('[a-z]+', ref.lower())[1]; small = w1 in ('a', 'an', 'the', 'of', 'at')
    if small: ck("a light little word is not a miss", s is None or not s['miss'], s and s['miss'])
    else: ck("a missed word turns amber and the phrase stays", s and [re.sub('[^a-z]', '', x.lower()) for x in s['miss']] == [w1], s and s['miss'])
    await pg.screenshot(path=f"{OUT}/w8l3_phrase_amber_{Wd}x{Ht}.png")
    if s and s['mic'] == 'model': await pg.wait_for_timeout(4500); s = await pg.evaluate(CARD)  # a small word passed: the recorded sentence plays first (Test 219)
    if s is None: await to_phrase(pg)
    st['bad'] = None; c0 = await crystals(pg); await say(); s = await pg.evaluate(CARD); fb = await pg.evaluate(FB)
    if PHR or os.environ.get('CLIPS'): ck("after a right read the recorded sentence plays, and the card waits for it", s and s['mic'] == 'model' and 'LISTEN' in s['text'] and 'how the marks sound' in fb, [s, fb[:200]]); await pg.screenshot(path=f"{OUT}/w8l3_model_{Wd}x{Ht}.png")
    await pg.wait_for_timeout(2600); c1 = await crystals(pg); ck("a clean read forges the sentence and pays", c1 > c0 and (not await pg.locator('[data-phrase-card]').count()), [c0, c1]); ck("the feedback says sentence", 'That sentence counts as two words' in await pg.evaluate(FB) or c1 - c0 > 150)
    if await to_phrase(pg) >= 0:
      c0 = await crystals(pg); await say()
      if PHR or os.environ.get('CLIPS'): await pg.locator('[data-phrase-mic]').click(); await pg.wait_for_timeout(400); ck("one tap skips the recorded sentence", not await pg.locator('[data-phrase-card]').count())
      c1 = await crystals(pg); ck("a first-try read aloud pays two spoken words (72 in World 8)", c1 - c0 in (72, 187), [c0, c1])  # 187: the Mega Forge bonus came with it
    await pg.context.close(); FIRM = [('f', 92), ('ɝ', 92), ('m', 90)]; full = lambda xs: [(p, 92) for p, _ in xs]; CON = [('k', 3), ('ə', 4), ('n', 5)]
    ZOO = [('z', 92), ('oʊ', 90), ('ɑ', 90), ('l', 90), ('ə', 80), ('dʒ', 92), ('i', 90)]
    for word, ph, good, want in (('confirm', full(CON) + FIRM, True, None), ('confirm', CON + FIRM, False, ['confirm', 'firm']), ('zoology', ZOO, True, None)):
      st['one'] = (word, ph, good); pg = await W.open_level(b, Wd, Ht, world=8, level=3, diff='Normal', extra_settings={'speakFirst': 2}, before_goto=bg); await pg.wait_for_timeout(1200); ok = await swap(pg, word); await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); q = {}
      for _ in range(40):
        await pg.wait_for_timeout(300); q = await pg.evaluate(STATE)
        if q['label'] or await pg.evaluate(WORD) != word: break
      if good: ck(f'a whole "{word}" passes on the mic', ok and not q['label'] and await pg.evaluate(WORD) != word)
      else: ch = await pg.evaluate(CHOICES); ck('"firm" for confirm opens the Sound check', q['label'] and sorted(ch) == (want if os.environ.get('CLIPS') else sorted(ch)), [ch, q]); await pg.screenshot(path=f"{OUT}/w8l3_soundcheck_{Wd}.png")
      ck("console clean on the mic run", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for n, f in (('cards', cards), ('tap', tap), ('mic', mic)):
      if not PART or PART == n: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
