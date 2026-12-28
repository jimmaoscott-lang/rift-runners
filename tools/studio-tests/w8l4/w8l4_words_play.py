"""S-500 to S-502 in headless Chrome: Blackout Hollow words, locks, rule cards and tiles, and the passage card by tap and by mic (a stand-in
answers for the speech checker). CLIPS=1 (after S-504) also checks that every clip is there.
Usage: python3 w8l4_words_play.py WIDTH HEIGHT PORT   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder;
PART=cards, cards2, tap, tap2, mic or mic2 runs one part, so they can go side by side)"""
import asyncio, json, os, re, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H), os.path.join(os.path.dirname(H), 'w7l5')]
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import crystals
F75 = os.path.join(os.path.dirname(H), 'w7l5/w7l5_words_play.py'); src = open(F75, encoding='utf8').read().replace('asyncio.run(main())', '')
PART = os.environ.pop('PART', None)
Q = {'__file__': F75, '__name__': 'w75'}; exec(compile(src, F75, 'exec'), Q)
swap, right, wrong, close, errs_of, WORD, R, ck = (Q[k] for k in ('swap', 'right', 'wrong', 'close', 'errs_of', 'WORD', 'R', 'ck')); reply = Q['reply']
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); OUT = os.environ.get('SHOTS', '/tmp/w8l4_shots'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(H, '../../battle-orders')); import w8l4_orders as O
import w8l4_list as LS
from w7l2_list import sounds
PASS = {'w8h%02d' % n: p for n, p in enumerate(O.PASSAGES, 1)}
WORDS = [('construct', 'mean together'), ('communicate', ''), ('autocomplete', 'means self'), ('telepathy', 'strong beat'), ('photocopies', 'means light'), ('imprint', ''), ('biodegradable', 'means life'), ('graphed', 'means write'), ('altimeter', 'strong beat'), ('intersection', '')]
CARD = """() => { const c = document.querySelector('[data-passage-card]'); if (!c) return null; const f = document.querySelector('aside[data-tut=forge]'), a = f.getBoundingClientRect(), r = c.getBoundingClientRect(); const q = (s) => [...c.querySelectorAll(s)];
  return { id: c.dataset.passageCard, read: +c.dataset.passageRead, stage: c.dataset.passageStage, words: q('[data-passage-word]').map(e => e.innerText.trim()), miss: q('[data-passage-word=missed]').map(e => e.innerText.trim()), choices: q('[data-passage-choice]').map(e => e.dataset.passageChoice), mic: q('[data-passage-mic]')[0]?.dataset.passageMic || null,
    lit: q('[data-passage-sentence]').findIndex(e => e.dataset.passageSentence === 'lit'), done: q('[data-passage-ask]').length, gain: q('[data-passage-gain]')[0]?.innerText || '', pace: q('[data-passage-pace]')[0]?.dataset.passagePace || '', text: c.innerText, marks: q('[data-passage-mark]').map(e => e.dataset.passageMark),
    wide: r.left >= a.left && r.right <= a.right + 1 && c.scrollWidth <= c.clientWidth + 1 && q('button').every(b => b.scrollWidth <= b.clientWidth + 2), bottom: Math.round(Math.max(...q('[data-passage-mic],[data-passage-ask],[data-passage-forge],[data-passage-next]').map(e => e.getBoundingClientRect().bottom), 0)), h: innerHeight }; }"""
FB = "() => document.querySelector('aside[data-tut=forge]').innerText"
FULL = "() => { window.__eng.crystals = 100; }"  # the Forge rests when the crystals are full
async def go(b, extra, bg=None):
  pg = await W.open_level(b, Wd, Ht, world=8, level=4, diff='Normal', extra_settings=extra, before_goto=bg); pg.set_default_timeout(6000); await pg.wait_for_timeout(700)
  await pg.evaluate("() => { const e = window.__eng; e.paused = true; e.wordsUntilWave = 90; }"); return pg
async def shot(pg, name): await pg.screenshot(path=f"{OUT}/w8l4_{name}_{Wd}x{Ht}.png")
async def begin(pg):
  """S-521: reads 2 and 3 open on "Read it again"; start the read. Then wait out the 0.9 second guard for the key presses."""
  if await pg.locator('[data-passage-go]').count(): await pg.locator('[data-passage-go]').click()
  await pg.wait_for_timeout(1000)
async def to_passage(pg, start=True):
  for k in range(9):
    if await pg.locator('[data-passage-card]').count():
      if start: await begin(pg)
      return k
    await pg.evaluate(FULL); await pg.wait_for_timeout(150); await right(pg, await pg.evaluate(WORD))
  return -1
async def say_to_passage(pg, st, start=True):
  """The same with the mic: each word is read right (choices are hidden while the mic comes first)."""
  for k in range(9):
    if await pg.locator('[data-passage-card]').count():
      if start: await begin(pg)
      return k
    await pg.evaluate(FULL); w = await pg.evaluate(WORD); entry = await pg.evaluate("(w) => { const L = window.__eng.level; return !!L.runes.find(e => e.w === w); }", w)
    if entry: await swap(pg, 'expand'); w = 'expand'
    st['one'] = (w, [(p, 92) for p in sounds(LS.ipa_of(w))], True); await pg.get_by_role('button', name=re.compile('SAY IT')).first.click()
    for _ in range(40):
      await pg.wait_for_timeout(200)
      if await pg.locator('[data-passage-card]').count() or await pg.evaluate(WORD) != w: break
    await pg.wait_for_timeout(300)
  return -1
async def cards(b): await cards_of(b, WORDS[:5])
async def cards2(b): await cards_of(b, WORDS[5:])
async def cards_of(b, words):
  pg = await go(b, {'tapOnlyMode': True})
  i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
  ck("World 8 Level 4 opens as Blackout Hollow, 76 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w8-l4', 'Blackout Hollow', 76, ['con_com', 'in_im', 'ex_sub', 'inter_trans']), [i['id'], i['n'], i['locks']])
  ck("the lock bar shows the four locks", all(k in i['t'] for k in ('con-, tele-', 'in-, photo-', 'ex-, bio-', 'inter-, -meter'))); ck("no sideways scroll", not i['x']); await shot(pg, 'open')
  for w, says in words:
    await pg.evaluate(FULL); ok = await swap(pg, w); t = await wrong(pg, w); ck(f"a miss on {w} opens its rule card", ok and len(t) > 40 and (not says or says in t), t[:160].replace('\n', ' '))
    if t:
      fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]')?.getBoundingClientRect(); return d && d.top >= 0 && d.bottom <= innerHeight; }"); ck(f"the {w} card fits the screen", fit); await close(pg)
    tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())"); want = await pg.evaluate("(w) => window.__eng.level.realWords.find(e => e.w === w).tiles", w); ck(f"tiles of {w}: {' | '.join(want)}", tiles == want, tiles); await right(pg, w)
    if await pg.locator('[data-passage-card]').count(): await tap_read(pg)
  if os.environ.get('CLIPS'):
    miss = await pg.evaluate("""async () => { const L = window.__eng.level, m = {}; for (const n of ['words', 'words2']) Object.assign(m, (await (await fetch(`assets/audio/${n}/manifest.json`)).json()).en); return L.realWords.concat(L.runes).flatMap(w => [w.w, ...w.options]).filter(k => !m[k]); }"""); ck("every word and choice has a clip", not miss, miss[:8])
  ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def pick(pg, good):
  c = await pg.evaluate(CARD); q = PASS[c['id']][2][c['read'] - 1]; w = q[2] if good else [x for x in c['choices'] if x != q[2] and not await pg.locator(f'[data-passage-choice="{x}"]').is_disabled()][0]
  await pg.locator(f'[data-passage-choice="{w}"]').click(); await pg.wait_for_timeout(150); await pg.locator('[data-passage-forge]').click(); await pg.wait_for_timeout(400); return w
async def tap_read(pg): await begin(pg); await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(200); await pick(pg, True)
PAY = 3 * round(12 * 1.15 ** 5)
async def tap(b):
  pg = await go(b, {'tapOnlyMode': True, 'spanishRules': True, 'textSize': 'xlarge'}); k = await to_passage(pg); c = await pg.evaluate(CARD); sents = PASS[c['id']][1]
  ck("a passage shows after 2 to 4 words, read 1", 2 <= k <= 4 and c['read'] == 1, [k, c['read']]); ck("every word with its capital letters and marks; Done and no mic in Tap only mode", ' '.join(c['words']) == ' '.join(sents) and c['done'] == 1 and not c['mic'], c)
  ck("the read's line shows in English and Spanish, with a chip for each kind of mark and no 'again' chip on read 1", 'First read. Get each word.' in c['text'] and 'Primera lectura' in c['text'] and set(c['marks']) == set().union(*map(O.kinds, sents)), c['marks']); ck("largest text: the card is as wide as the Forge and no wider", c['wide'], c['bottom']); print('   bottom of the last button', c['bottom'], 'of', c['h']); await shot(pg, 'tap_read1')
  await pg.locator(f'[data-passage-mark="{c["marks"][0]}"]').click(); await pg.wait_for_timeout(150); ck("a mark chip opens its line", await pg.locator('[data-passage-more^="rule.mark_"]').count() == 1); await pg.locator('[data-passage-more]').click()
  await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(250); q = await pg.evaluate(CARD); si = PASS[c['id']][2][0][1]; ck("Done hides the passage and brings one sentence back with a blank", q['stage'] == 'question' and len(q['words']) == len(O.low(sents[si - 1])) - 1 and '_____' in q['text'] and len(q['choices']) == 3, q); ck("the question fits", q['wide'], q); await shot(pg, 'tap_question')
  await pg.locator('[data-passage-back]').click(); await pg.wait_for_timeout(150); ck("Look back shows the passage again", (await pg.evaluate(CARD))['stage'] == 'read'); c0 = await crystals(pg); await tap_read(pg); c1 = await crystals(pg)
  ck(f"a right answer, first try, pays three tap words ({PAY} in World 8) and the next word comes at once", c1 - c0 == PAY and not await pg.locator('[data-passage-card]').count(), [c0, c1]); t = await pg.evaluate(FB); ck("the feedback counts three words, and the passage is in the recent list", 'counts as three words' in t and ' '.join(sents[0].split(' ')[:4]) in t)
  k = await to_passage(pg); d = await pg.evaluate(CARD); ck("the same passage comes back after 2 to 4 words, read 2, with the 'why again' card", 2 <= k <= 4 and d['id'] == c['id'] and d['read'] == 2 and 'Second read.' in d['text'] and 'again' in d['marks'], [k, d['id'], d['read']])
  await pg.locator('[data-passage-mark="again"]').click(); await pg.wait_for_timeout(150); a = await pg.evaluate(CARD); ck("the Read it again card opens on the card", 'Good readers go back.' in a['text'] and a['wide']); await shot(pg, 'tap_read2')
  await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(200); await pick(pg, False); e = await pg.evaluate(CARD); ck("a wrong pick sends the student back to the passage", e['stage'] == 'read' and 'Read the passage again' in await pg.evaluate(FB), e['stage'])
  await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(200); await pick(pg, False); e = await pg.evaluate(CARD); ans = PASS[c['id']][2][1][2]; ck("after two wrong picks the word is given", e['stage'] == 'question' and ans in e['text'].lower() and '_____' not in e['text'], e['text'][:200]); await shot(pg, 'tap_shown')
  c0 = await crystals(pg); await pg.locator('[data-passage-forge]').click(); await pg.wait_for_timeout(400); c1 = await crystals(pg); ck("a given answer still pays a little", 0 < c1 - c0 < PAY, c1 - c0)
  await to_passage(pg); f = await pg.evaluate(CARD); ck("read 3 of the same passage", f['id'] == c['id'] and f['read'] == 3 and 'Third read.' in f['text']); await tap_read(pg); ck("a tap reader gets no number and no pace", not await pg.locator('[data-passage-gain],[data-passage-pace]').count())
  seal = await pg.evaluate("() => localStorage.getItem('rift_runners_gemini_w1l1_v1_seal_reads_v1')"); ck("tap reads save no fluency number", not seal, seal); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def tap2(b):
  pg = await go(b, {'tapOnlyMode': True, 'spanishRules': True, 'textSize': 'xlarge'}); seen = []; low = 0
  for _ in range(9):  # three passages in a row: each fits at the largest text
    if await to_passage(pg) < 0: break
    c = await pg.evaluate(CARD)
    if c['id'] not in seen: seen.append(c['id'])
    low = max(low, c['bottom'])
    if not c['wide']: ck(f"{c['id']} fits", False, c)
    await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(200); q = await pg.evaluate(CARD)
    if not q['wide']: ck(f"{c['id']} question {c['read']} fits", False, q); await shot(pg, f"wide_{c['id']}_{c['read']}")
    await pick(pg, True)
  ck("nine reads are three different passages, all inside the Forge", len(seen) == 3, seen); print('   lowest button', low, 'of', Ht)
  n = 0
  for _ in range(6):
    if await pg.locator('[data-passage-card]').count(): await tap_read(pg)
    await pg.evaluate("() => { const e = window.__eng; e.crystals = 100; e.wordsUntilWave = 3; e.phase = 'build'; }"); await pg.wait_for_timeout(200); await right(pg, await pg.evaluate(WORD)); n += await pg.locator('[data-passage-card]').count()
  ck("no passage with two words left before a wave, so the last-word warning always shows", n == 0, n); await pg.evaluate("() => { window.__eng.wordsUntilWave = 90; }")
  await to_passage(pg); await pg.locator('[data-passage-word]').first.click(); await pg.keyboard.press('h'); await pg.keyboard.press('d'); await pg.wait_for_timeout(250); ck("words and the passage can be heard, and the keys work", (await pg.evaluate(CARD))['stage'] == 'question')
  # a Battle Order waits for a passage that is being read
  await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(2500); ck("no Battle Order opens over the question", not await pg.locator('[data-testid="battle-order-card"]').count()); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
def server(st):
  async def route(r):
    u = r.request.url
    if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
    elif '/passage' in u:
      ref = urllib.parse.unquote(u.split('ref=')[1]); st['refs'].append(ref); ws = re.findall('[a-z]+', ref.lower()); bad = st['bad'].get(len(st['refs']) - st['base'] - 1, set()); gone = bad == 'gone'
      await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'words': [dict(w=w, accuracy=0 if gone else 20 if i in bad else 95, error='Omission' if gone else 'Mispronunciation' if i in bad else 'None', phonemes=[]) for i, w in enumerate(ws)]}))
    elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(reply(*st['one'])))
    else: await r.continue_()
  async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
  return bg
async def aloud(pg, st, bad=None, snap=None):
  st['bad'] = bad or {}; st['base'] = len(st['refs']); lits = []; await pg.locator('[data-passage-mic]').click()
  for s in range(3):
    for _ in range(40):
      await pg.wait_for_timeout(100); c = await pg.evaluate(CARD)
      if c and c['mic'] == 'reading' and c['lit'] == s: break
    lits.append(c and c['lit']); await pg.wait_for_timeout(1100)
    if snap and s == 1: await shot(pg, snap)
    await pg.locator('[data-passage-mic]').click()
  for _ in range(30):
    await pg.wait_for_timeout(150); c = await pg.evaluate(CARD)
    if not c or c['mic'] in (None, 'idle'): break
  return lits
async def mic(b):
  st = dict(refs=[], bad={}, base=0); pg = await go(b, {'speakFirst': 2, 'spanishRules': False}, server(st)); await say_to_passage(pg, st); c = await pg.evaluate(CARD); sents = PASS[c['id']][1]; ck("with the mic on: Read it aloud shows and Done waits", c['mic'] == 'idle' and c['done'] == 0, c); await shot(pg, 'mic_read1')
  lits = await aloud(pg, st, {0: {1, 3}, 1: {1}, 2: {2}}, 'mic_reading'); ck("each sentence lights in turn and goes to the checker by itself", lits == [0, 1, 2] and st['refs'] == sents, [lits, st['refs']]); s = await pg.evaluate(CARD); n = len(O.low(' '.join(sents)))
  ck("under 9 in 10: the missed words turn amber and the passage stays", s and len(s['miss']) >= 3 and s['stage'] == 'read', s and s['miss']); a1 = n - len(s['miss']); await shot(pg, 'mic_amber')
  c0 = await crystals(pg); await aloud(pg, st, {0: {1}}); c1 = await crystals(pg); ck("one word off in a passage is a right read; read 1 goes straight to the next word", c1 > c0 and not await pg.locator('[data-passage-card]').count(), [c0, c1])
  await say_to_passage(pg, st); c0 = await crystals(pg); await aloud(pg, st); c1 = await crystals(pg); s = await pg.evaluate(CARD); ck("read 2 pays at once: three spoken words", c1 - c0 in (3 * round(18 * 1.15 ** 5), 3 * round(18 * 1.15 ** 5) + 115), [c0, c1]); ck("read 2 shows the student's own gain", s and s['stage'] == 'done' and s['gain'] == f"First read: {a1} of {n} words. This read: {n} of {n}.", s and s['gain']); ck("no pace yet", s and not s['pace']); await shot(pg, 'mic_gain')
  await pg.locator('[data-passage-next]').click(); await pg.wait_for_timeout(300); ck("Next word goes on", not await pg.locator('[data-passage-card]').count()); await say_to_passage(pg, st); await aloud(pg, st); s = await pg.evaluate(CARD); ck("read 3 shows the gain and a closed See my pace", s and s['read'] == 3 and s['gain'] and s['pace'] == 'closed' and 'minute' not in s['text'], s)
  await pg.locator('[data-passage-pace]').click(); await pg.wait_for_timeout(200); s = await pg.evaluate(CARD); ck("See my pace shows three numbers side by side", s['pace'] == 'open' and all(x in s['text'] for x in ('First read', 'Second read', 'Third read', 'words right in a minute')) and s['wide'], s['text']); await shot(pg, 'mic_pace')
  rec = json.loads(await pg.evaluate("() => localStorage.getItem('rift_runners_gemini_w1l1_v1_seal_reads_v1')")); r = rec.get(c['id'] + '|passage'); ck("the three reads are kept on the device like a Seal read; the first read keeps its first try", r and r['reads'] == 3 and r['baseline']['wordsRight'] == a1 and r['last']['wordsRight'] == n, rec)
  await pg.wait_for_timeout(900); await pg.keyboard.press('f'); await pg.wait_for_timeout(300); k = await say_to_passage(pg, st); s = await pg.evaluate(CARD); ck("after three reads a new passage starts at read 1", s and s['id'] != c['id'] and s['read'] == 1, s and [s['id'], s['read']]); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def mic2(b):
  st = dict(refs=[], bad={}, base=0); pg = await go(b, {'speakFirst': 2}, server(st)); await say_to_passage(pg, st); c = await pg.evaluate(CARD); await aloud(pg, st, {1: 'gone'}); s = await pg.evaluate(CARD); ck("a whole sentence not heard is no miss: the card says what to do", s['stage'] == 'read' and not s['miss'] and 'One sentence was not heard' in await pg.evaluate(FB), s['miss'])
  bad = {0: set(range(30))}; await aloud(pg, st, bad); s = await pg.evaluate(CARD); ck("first miss: no Done yet", s['miss'] and s['done'] == 0, s); await aloud(pg, st, bad); s = await pg.evaluate(CARD); ck("second miss: Done opens the tap path, and nothing plays by itself", s['done'] == 1 and 'Tap the speaker' in await pg.evaluate(FB), s); await shot(pg, 'mic_two_misses')
  await pg.locator('[data-passage-ask]').click(); await pg.wait_for_timeout(200); s = await pg.evaluate(CARD); ck("the question does not give the answer away", '_____' in s['text'], s['text']); c0 = await crystals(pg); await pick(pg, True); c1 = await crystals(pg); ck("it pays the shown rate", 0 < c1 - c0 < PAY, c1 - c0)
  await say_to_passage(pg, st); await aloud(pg, st); s = await pg.evaluate(CARD); ck("with a tapped first read there is no gain line, and the next word comes at once", s is None, s)
  await say_to_passage(pg, st); await pg.locator('[data-passage-word]').nth(0).click(); await pg.locator('[data-passage-word]').nth(1).click(); await pg.wait_for_timeout(150); m = await pg.locator('[data-passage-mic]').inner_text(); await pg.locator('[data-passage-word]').nth(3).click(); await pg.wait_for_timeout(150); m2 = await pg.locator('[data-passage-mic]').inner_text(); ck("two words can be heard with full pay; a third counts as help", m != m2, [m, m2])
  await pg.locator('[data-passage-mic]').click(); await pg.wait_for_timeout(1200); await pg.evaluate("() => window.dispatchEvent(new Event('blur'))"); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
# S-521: a leftover tap or key when the passage comes back must not skip the read
BIG = "() => { const b = [...document.querySelectorAll('[data-passage-go],[data-passage-mic],[data-passage-ask],[data-passage-next]')][0]; if (b) b.click(); return !!b; }"
# armed before the card shows: from the first frame it is there, 0.7 seconds of quick taps and keys; again after a tap on Start
ARM = """() => { window.__quick = { taps: 0, keys: 0, stages: [] }; const seen = {}; clearInterval(window.__arm); window.__arm = setInterval(() => { const c = document.querySelector('[data-passage-card]'); if (!c) return; const s = c.dataset.passageStage, q = window.__quick; if (s === 'question') { q.stages.push(s); return; } seen[s] ??= performance.now(); if (performance.now() - seen[s] > 700) return; q.stages.push(s);
  const b = document.querySelector('[data-passage-go],[data-passage-mic],[data-passage-ask],[data-passage-next]'); if (b) { b.click(); q.taps++; } for (const k of ['f', 'm', 'd']) { window.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true })); q.keys++; } }, 40); }"""
OFF = "() => { clearInterval(window.__arm); const q = window.__quick; return [q.taps, q.keys, [...new Set(q.stages)]]; }"
async def fit(pg, name):
  c = await pg.evaluate(CARD); f = await pg.evaluate("() => { const a = document.querySelector('aside[data-tut=forge]'), b = [...document.querySelectorAll('[data-passage-go],[data-passage-mic],[data-passage-ask],[data-passage-next]')].at(-1); const r = b.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom), innerHeight, a.scrollHeight - a.clientHeight]; }")
  ck(f"{name}: fits the Forge from side to side, and the button is on the screen", c['wide'] and f[0] >= 0 and f[1] <= f[2], [c['wide'], f]); await shot(pg, name)
async def again(b):
  for calm, size in ((False, 'large'), (False, 'xlarge')):
    pg = await go(b, {'tapOnlyMode': True, 'spanishRules': size == 'xlarge', 'textSize': size}); t = f" ({size})"
    await to_passage(pg); c = await pg.evaluate(CARD); ck("read 1 opens on the passage, with Done" + t, c['stage'] == 'read' and c['read'] == 1 and (await pg.locator('[data-passage-ask]').inner_text()) == 'Done'); await fit(pg, f'again_{size}_1'); await tap_read(pg)
    ck("after read 1 the Forge says it comes back" + t, 'You will read it again soon.' in await pg.evaluate(FB), await pg.evaluate(FB))
    for n in (2, 3):
      await pg.evaluate(ARM); await to_passage(pg, False); await pg.wait_for_timeout(900); hit = await pg.evaluate(OFF); c = await pg.evaluate(CARD)
      ck(f"read {n}: quick taps and keys as the card shows do nothing" + t, hit[0] > 5 and hit[2] == ['start'] and c['stage'] == 'start' and c['read'] == n, [hit, c['stage']]); ck(f"read {n} says Read it again, and the passage is put away" + t, 'Read it again' in c['text'] and 'Same passage' in c['text'] and f'Read {n} of 3' in c['text'] and not c['words'], c['text']); await fit(pg, f'again_{size}_{n}_start')
      await pg.wait_for_timeout(950); await pg.locator('[data-passage-go]').click(); hit = [await pg.evaluate(BIG) for _ in range(4)]; await pg.keyboard.press('d'); c = await pg.evaluate(CARD); ck(f"read {n}: a double tap on Start does not skip the passage" + t, c['stage'] == 'read' and len(c['words']) > 15, c['stage'])
      ck(f"read {n}: the button says I read it again" + t, (await pg.locator('[data-passage-ask]').inner_text()) == 'I read it again'); await fit(pg, f'again_{size}_{n}_read'); await tap_read(pg)
    fb = await pg.evaluate(FB); ck("after read 3 it does not say it comes back" + t, 'again soon' not in fb, fb); ck("console clean" + t, not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def again2(b):
  st = dict(refs=[], bad={}, base=0); pg = await go(b, {'speakFirst': 2, 'spanishRules': True, 'textSize': 'xlarge'}, server(st)); await say_to_passage(pg, st); await aloud(pg, st)
  for n in (2, 3):
    await pg.evaluate(ARM); await say_to_passage(pg, st, False); await pg.wait_for_timeout(900); hit = await pg.evaluate(OFF); c = await pg.evaluate(CARD); ck(f"mic, read {n}: quick taps and keys do not start or skip the read", hit[0] > 5 and hit[2] == ['start'] and c['stage'] == 'start' and c['read'] == n, [hit, c['stage']]); await begin(pg)
    m = await pg.locator('[data-passage-mic]').inner_text(); ck(f"mic, read {n}: the button says Read it aloud again", 'READ IT ALOUD AGAIN' in m, m); await fit(pg, f'again_mic_{n}'); await pg.evaluate(ARM.replace('seen = {}', 'seen = { start: 1, read: 1 }')); await aloud(pg, st); await pg.wait_for_timeout(900); hit = await pg.evaluate(OFF); c = await pg.evaluate(CARD)
    ck(f"mic, read {n}: extra taps after the last sentence do not skip the result", c and c['stage'] == 'done' and f'Read {n} of 3 is done' in c['text'] and ('one more time soon' if n == 2 else 'You did all 3 reads') in c['text'], c and c['text']); await fit(pg, f'again_mic_{n}_done'); await pg.wait_for_timeout(950); await pg.locator('[data-passage-next]').click(); await pg.wait_for_timeout(300); ck(f"mic, read {n}: Next word goes on", not await pg.locator('[data-passage-card]').count())
  ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for n, f in (('cards', cards), ('cards2', cards2), ('tap', tap), ('tap2', tap2), ('mic', mic), ('mic2', mic2), ('again', again), ('again2', again2)):
      if not PART or PART == n: await f(b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
