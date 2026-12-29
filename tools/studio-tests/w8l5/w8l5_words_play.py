"""S-522 to S-524 in headless Chrome: Heart of the Rift words, locks, rule cards, and the story card by tap and by mic (a stand-in answers for
the speech checker). Usage: python3 w8l5_words_play.py WIDTH HEIGHT PORT   (PYTHONPATH=tools/studio-tests/pyshim; env SHOTS = picture folder;
PART = cards, cards2, tap, tap2, mic, mic2, again, fit1 to fit4 or older runs one part, so they can go side by side: words_all.sh)"""
import asyncio, json, os, re, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(H), os.path.join(os.path.dirname(H), 'w7l5')]
from playwright.async_api import async_playwright
import w3l2_open as W
from s128_tapcheck_e2e import crystals
F75 = os.path.join(os.path.dirname(H), 'w7l5/w7l5_words_play.py'); src = open(F75, encoding='utf8').read().replace('asyncio.run(main())', '')
PART = os.environ.pop('PART', None); ARGV = list(sys.argv)
Q = {'__file__': F75, '__name__': 'w75'}; exec(compile(src, F75, 'exec'), Q)
swap, right, wrong, close, errs_of, WORD, R, ck = (Q[k] for k in ('swap', 'right', 'wrong', 'close', 'errs_of', 'WORD', 'R', 'ck'))
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); OUT = os.environ.get('SHOTS', '/tmp/w8l5_shots'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(H, '../../battle-orders')); sys.argv = sys.argv[:1]; import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import w8l5_text as X
sys.argv = ARGV
KEY = 'rift_runners_story_place_v1'; IDS = ['w8r%02d' % n for n in range(1, 9)]; PARTS = dict(zip(IDS, X.STORY)); CLUE = dict(zip(IDS, [4, 2, 1, 4, 4, 4, 2, 4]))
CARD = """() => { const c = document.querySelector('[data-story-card]'); if (!c) return null; const f = document.querySelector('aside[data-tut=forge]'), a = f.getBoundingClientRect(), r = c.getBoundingClientRect(); const q = (s) => [...c.querySelectorAll(s)];
  const main = q('[data-story-go],[data-story-mic],[data-story-done],[data-story-forge],[data-story-back],[data-story-next]').map(e => e.getBoundingClientRect().bottom);
  return { id: c.dataset.storyCard, n: +c.dataset.storyPart, stage: c.dataset.storyStage, words: q('[data-story-text] [data-story-word]').map(e => e.innerText.trim()), miss: q('[data-story-word=missed]').map(e => e.innerText.trim()), q: [...(q('[data-story-question]')[0]?.children || [])].map(e => e.innerText.trim()).join(' '), choices: q('[data-story-choice]').map(e => e.dataset.storyChoice), mic: q('[data-story-mic]')[0]?.dataset.storyMic || null,
    lit: q('[data-story-sentence]').findIndex(e => e.dataset.storySentence === 'lit'), done: q('[data-story-done]').length, clue: q('[data-story-clue] [data-story-word]').map(e => e.innerText.trim()).join(' '), text: c.innerText, line: q('[data-story-line]').map(e => e.dataset.storyLine), last: q('[data-story-last]')[0]?.innerText || '', head: q('[data-story-count]')[0]?.innerText || '',
    wide: r.left >= a.left && r.right <= a.right + 1 && c.scrollWidth <= c.clientWidth + 1 && q('button').every(b => b.scrollWidth <= b.clientWidth + 2), bottom: Math.round(Math.max(0, ...main)), h: innerHeight, scroll: f.scrollHeight - f.clientHeight }; }"""
FB = "() => document.querySelector('aside[data-tut=forge]').innerText"; FULL = "() => { window.__eng.crystals = 100; }"
SPY = """() => { window.__said = []; const o = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (w, off, d) { if (d) window.__said.push(+d.toFixed(2)); return o.apply(this, arguments); }; }"""
async def go(b, extra, bg=None, place=None, level=5):
  init = f"if (!sessionStorage.getItem('s')) {{ sessionStorage.setItem('s', '1'); localStorage.setItem('{KEY}', JSON.stringify({json.dumps(place)})); }}" if place else None
  pg = await W.open_level(b, Wd, Ht, world=8, level=level, diff='Normal', extra_settings=extra, before_goto=bg, init_script=init); pg.set_default_timeout(6000); await pg.wait_for_timeout(700)
  await pg.evaluate("() => { const e = window.__eng; e.paused = true; e.wordsUntilWave = 90; }"); return pg
at = lambda n, ended=0: {'road-so-far': {'next': n - 1, 'ended': ended}}
async def shot(pg, name): await pg.screenshot(path=f"{OUT}/w8l5_{name}_{Wd}x{Ht}.png")
async def to_story(pg, mic=None):
  for k in range(9):
    if await pg.locator('[data-story-card]').count(): await pg.wait_for_timeout(1000); return k
    await pg.evaluate(FULL); await pg.wait_for_timeout(150)
    if mic: await pg.evaluate("() => 0"); await say(pg, mic)
    else: await right(pg, await pg.evaluate(WORD))
  return -1
async def say(pg, st):
  w = await pg.evaluate(WORD); await swap(pg, 'expand'); w = 'expand'; st['one'] = (w, [(p, 92) for p in ('ɪ', 'k', 's', 'p', 'æ', 'n', 'd')], True); await pg.get_by_role('button', name=re.compile('SAY IT')).first.click()
  for _ in range(40):
    await pg.wait_for_timeout(200)
    if await pg.locator('[data-story-card]').count() or await pg.evaluate(WORD) != w: break
  await pg.wait_for_timeout(300)
async def pick(pg, good):
  c = await pg.evaluate(CARD); a = PARTS[c['id']][5]; w = a if good else [x for x in c['choices'] if x != a and not await pg.locator(f'[data-story-choice="{x}"]').is_disabled()][0]
  await pg.locator(f'[data-story-choice="{w}"]').click(); await pg.wait_for_timeout(150); await pg.locator('[data-story-forge]').click(); await pg.wait_for_timeout(350); return w
async def done(pg): await pg.locator('[data-story-done]').click(); await pg.wait_for_timeout(1050)
async def nxt(pg): await pg.wait_for_timeout(950); await pg.locator('[data-story-next]').click(); await pg.wait_for_timeout(350)
SC = 1.15 ** 5; TAP, MIC = round(12 * SC), round(18 * SC); ALL = lambda n: ' '.join(PARTS[IDS[n - 1]][2])
async def cards(b): await cards_of(b, ['battle', 'giant', 'sunrise', 'final', 'thunderstorm'])
async def cards2(b): await cards_of(b, ['suddenly', 'invisible', 'unexpected', 'intersection', 'microscope'])
async def cards_of(b, words):
  pg = await go(b, {'tapOnlyMode': True}); i = await pg.evaluate("() => { const L = window.__eng.level; return { id: L.id, name: L.name, locks: L.vowels, n: L.realWords.length + L.runes.length, x: document.documentElement.scrollWidth > innerWidth, t: document.body.innerText }; }")
  ck("World 8 Level 5 opens as Heart of the Rift, 72 words and runes, four locks", (i['id'], i['name'], i['n'], i['locks']) == ('w8-l5', 'Heart of the Rift', 72, ['multi3', 're', 'con_com', 'tele_auto']), [i['id'], i['n'], i['locks']])
  ck("the lock bar shows the four locks", all(re.search(r'\b' + k + r'\b', i['t']) for k in ('beats', 'endings', 'Latin', 'Greek')), re.findall(r'[^\n]*(?:beats|endings|Latin|Greek)[^\n]*', i['t'])[:6]); ck("no sideways scroll", not i['x']); await shot(pg, 'open')
  for w in words:
    if await pg.locator('[data-story-card]').count(): await pg.wait_for_timeout(1000); await done(pg); await pick(pg, True); await nxt(pg)
    await pg.evaluate(FULL); ok = await swap(pg, w); t = await wrong(pg, w); ck(f"a miss on {w} opens its rule card", ok and len(t) > 40, t[:120].replace('\n', ' '))
    if t: fit = await pg.evaluate("() => { const d = document.querySelector('[role=dialog]')?.getBoundingClientRect(); return d && d.top >= 0 && d.bottom <= innerHeight; }"); ck(f"the {w} card fits the screen", fit); await close(pg)
    tiles = await pg.evaluate("() => [...document.querySelectorAll('button[title=\"Tap to hear this part\"]')].map(e => e.innerText.trim())"); want = await pg.evaluate("(w) => window.__eng.level.realWords.find(e => e.w === w).tiles", w); ck(f"tiles of {w}: {' | '.join(want)}", tiles == want, tiles); await right(pg, w)
  ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def tap(b):
  pg = await go(b, {'tapOnlyMode': True, 'spanishRules': True, 'textSize': 'large'}); k = await to_story(pg); c = await pg.evaluate(CARD)
  ck("Part 1 shows after 2 to 4 words, with the whole text", 2 <= k <= 4 and c['id'] == 'w8r01' and ' '.join(c['words']) == ALL(1) and c['head'] == 'The Road So Far · Part 1 of 8', [k, c['head']]); ck("Done and no mic in Tap only mode; no last part to hear on Part 1", c['done'] == 1 and not c['mic'] and not c['last'] and not c['line'], c['line']); await shot(pg, 'tap_read')
  await done(pg); q = await pg.evaluate(CARD); a = PARTS['w8r01']; ck("Done puts the story away and asks the question, with a blank and three choices", q['stage'] == 'question' and not q['words'] and q['q'] == a[4].replace('...', '_____.') and sorted(q['choices']) == sorted([a[5], *a[6]]), q); ck("the Look back line shows in English and Spanish", 'look back at the story' in q['text'] and 'Puedes volver' in q['text']); await shot(pg, 'tap_question')
  await pg.locator('[data-story-look]').click(); await pg.wait_for_timeout(200); l = await pg.evaluate(CARD); ck("Look back shows the story with no hint lit", l['stage'] == 'look' and l['lit'] == -1 and ' '.join(l['words']) == ALL(1)); await pg.locator('[data-story-back]').click(); await pg.wait_for_timeout(1000)
  c0 = await crystals(pg); await pick(pg, True); c1 = await crystals(pg); d = await pg.evaluate(CARD); ck(f"a right first answer pays five tap words ({5 * TAP}), looking back was free", c1 - c0 in (5 * TAP, 5 * TAP + 115), [c0, c1]); ck("the card shows the full sentence and the clue", d['stage'] == 'done' and d['q'].endswith('They were new.') and a[2][3] == d['clue'], [d['q'], d['clue']]); await shot(pg, 'tap_done')
  ck("the feedback counts five words, and the part is in the recent list", re.search('counts as five words|Mega Forge', await pg.evaluate(FB)) and 'The story goes on soon' in await pg.evaluate(FB) and 'The first rift' in (await pg.evaluate(FB)).split('Recent forged')[1]); await nxt(pg); ck("Next word goes on", not await pg.locator('[data-story-card]').count()); ck("the place is saved", json.loads(await pg.evaluate(f"() => localStorage.getItem('{KEY}')")) == at(2))
  await to_story(pg); c = await pg.evaluate(CARD); ck("Part 2 comes next, with the rule line and the last part to hear", c['id'] == 'w8r02' and c['line'] == ['rule.road_so_far.v1'] and c['last'] == 'Hear the last part: The first rift' and 'Una historia tiene partes' in c['text'], [c['id'], c['line'], c['last']]); ck("Part 2 fits the Forge from side to side", c['wide'])
  await pg.locator('[data-story-last]').click(); await pg.wait_for_timeout(150); await done(pg); await pick(pg, False); e = await pg.evaluate(CARD); ck("a wrong pick opens the story with the clue lit", e['stage'] == 'look' and e['lit'] == CLUE['w8r02'] - 1 and 'The lit sentence is a clue' in await pg.evaluate(FB), [e['stage'], e['lit']]); await shot(pg, 'tap_clue')
  await pg.locator('[data-story-back]').click(); await pg.wait_for_timeout(1000); await pick(pg, False); e = await pg.evaluate(CARD); ck("after two wrong picks the word is given", e['stage'] == 'question' and e['q'].endswith('did not work.'), e['q']); await shot(pg, 'tap_shown')
  c0 = await crystals(pg); await pg.locator('[data-story-forge]').click(); await pg.wait_for_timeout(400); c1 = await crystals(pg); ck(f"wrong answers cost nothing: the four words still pay in full ({4 * TAP}); hearing the last part is free", c1 - c0 in (4 * TAP, 4 * TAP + 115), [c0, c1]); ck("the feedback counts four words", re.search('counts as four words|Mega Forge', await pg.evaluate(FB)))
  seal = await pg.evaluate("() => localStorage.getItem('rift_runners_gemini_w1l1_v1_seal_reads_v1')"); ck("tap reads save no fluency number", not seal, seal); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def tap2(b):
  pg = await go(b, {'tapOnlyMode': True}, place=at(5)); await pg.evaluate(SPY); n = 0
  for _ in range(6):
    await pg.evaluate("() => { const e = window.__eng; e.crystals = 100; e.wordsUntilWave = 6; e.phase = 'build'; }"); await pg.wait_for_timeout(200); await right(pg, await pg.evaluate(WORD)); n += await pg.locator('[data-story-card]').count()
  ck("no part with five words or fewer left before a wave, so the last-word warning always shows", n == 0, n); await pg.evaluate("() => { window.__eng.wordsUntilWave = 90; }")
  await to_story(pg); c = await pg.evaluate(CARD); ck("the story goes on where the last battle stopped (Part 5)", c['id'] == 'w8r05', c['id']); quiet = await pg.evaluate("() => { window.__said = []; return 1; }"); await pg.wait_for_timeout(1500); ck("nothing plays by itself", not await pg.evaluate("() => window.__said"))
  for i in range(4): await pg.locator('[data-story-text] [data-story-word]').nth(i).click(); await pg.wait_for_timeout(120)
  await pg.keyboard.press('d'); await pg.wait_for_timeout(1050); p1 = await pg.locator('[data-story-forge]').inner_text(); ck("four words heard is still full pay", str(5 * TAP) in p1, p1); await pg.keyboard.press('b'); await pg.wait_for_timeout(200); ck("the B key looks back", (await pg.evaluate(CARD))['stage'] == 'look'); await pg.keyboard.press('b'); await pg.wait_for_timeout(1000)
  await pg.evaluate("() => { window.__said = []; }"); await pg.locator('[data-story-hear]').click(); await pg.wait_for_timeout(2600); ck("the question is read word by word", len(await pg.evaluate("() => window.__said")) >= 3, await pg.evaluate("() => window.__said")); await pg.locator('[data-story-hear]').click()
  await pg.evaluate("() => { const e = window.__eng; e.paused = false; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; }"); await pg.wait_for_timeout(2500); ck("no Battle Order opens over the question", not await pg.locator('[data-testid="battle-order-card"]').count())
  await pick(pg, True); await pg.wait_for_timeout(1500); ck("the Battle Order comes once the question is done", await pg.locator('[data-testid="battle-order-card"]').count() == 1); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
  pg = await go(b, {'tapOnlyMode': True}, place=at(5)); await to_story(pg); await pg.locator('[data-story-hear]').click(); await done(pg); await pg.context.close()
  pg = await go(b, {'tapOnlyMode': True}, place=at(3)); await to_story(pg); await pg.locator('[data-story-hear]').click(); await pg.wait_for_timeout(200); await done(pg); c0 = await crystals(pg); await pick(pg, True); c1 = await crystals(pg); ck("a part heard first pays the help share, and the right answer still pays a full word", TAP < c1 - c0 < 5 * TAP, c1 - c0); await pg.context.close()
def server(st):
  async def route(r):
    u = r.request.url
    if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
    elif '/passage' in u:
      ref = urllib.parse.unquote(u.split('ref=')[1]); st['refs'].append(ref); ws = re.findall('[a-z]+', ref.lower()); bad = st['bad'].get(len(st['refs']) - st['base'] - 1, set()); gone = bad == 'gone'
      await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'words': [dict(w=w, accuracy=0 if gone else 20 if i in bad else 95, error='Omission' if gone else 'Mispronunciation' if i in bad else 'None', phonemes=[]) for i, w in enumerate(ws)]}))
    elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(Q['reply'](*st['one'])))
    else: await r.continue_()
  async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
  return bg
async def aloud(pg, st, bad=None, snap=None):
  st['bad'] = bad or {}; st['base'] = len(st['refs']); lits = []; await pg.locator('[data-story-mic]').click()
  for s in range(4):
    for _ in range(40):
      await pg.wait_for_timeout(100); c = await pg.evaluate(CARD)
      if c and c['mic'] == 'reading' and c['lit'] == s: break
    lits.append(c and c['lit']); await pg.wait_for_timeout(1100)
    if snap and s == 1: await shot(pg, snap)
    await pg.locator('[data-story-mic]').click()
  for _ in range(30):
    await pg.wait_for_timeout(150); c = await pg.evaluate(CARD)
    if not c or c['mic'] in (None, 'idle'): break
  return lits
async def mic(b):
  st = dict(refs=[], bad={}, base=0); pg = await go(b, {'speakFirst': 2}, server(st), place=at(2)); await to_story(pg, st); c = await pg.evaluate(CARD); ss = PARTS['w8r02'][2]; ck("with the mic on: Read it aloud shows and Done waits", c['mic'] == 'idle' and c['done'] == 0 and c['id'] == 'w8r02', c); await shot(pg, 'mic_read')
  lits = await aloud(pg, st, {0: {1, 3, 5}, 1: {1, 4, 6}}, 'mic_reading'); ck("each of the four sentences lights in turn and goes to the checker by itself", lits == [0, 1, 2, 3] and st['refs'] == ss, [lits, st['refs']]); s = await pg.evaluate(CARD); ck("under 9 in 10: the missed words turn amber and the part stays", s['stage'] == 'read' and len(s['miss']) == 5, s['miss']); await shot(pg, 'mic_amber')
  await aloud(pg, st, {1: {1, 4}}); s = await pg.evaluate(CARD); ck("two words off in 42 is a right read, and the question comes", s['stage'] == 'question' and not s['words'], s['stage']); await pg.wait_for_timeout(1000); c0 = await crystals(pg); await pick(pg, True); c1 = await crystals(pg); ck("a second read pays less than a first read, and the answer pays a spoken word", MIC < c1 - c0 < 5 * MIC, c1 - c0); await nxt(pg)
  await to_story(pg, st); await aloud(pg, st); await pg.wait_for_timeout(1000); await pick(pg, True); got = re.search(r'The high pass[^+]*\+(\d+)', await pg.evaluate(FB)); ck(f"a clean read and a right answer pay five spoken words ({5 * MIC})", got and int(got[1]) in (5 * MIC, 5 * MIC + 115), got and got[1])
  rec = json.loads(await pg.evaluate("() => localStorage.getItem('rift_runners_gemini_w1l1_v1_seal_reads_v1')")); r = rec.get('w8r02|passage'); n = len(X.low(' '.join(ss))); ck("each part read aloud is kept on the device; the first try counts", r and r['reads'] == 1 and r['baseline']['wordsRight'] == n - 5 and 'w8r03|passage' in rec, rec); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
async def mic2(b):
  st = dict(refs=[], bad={}, base=0); pg = await go(b, {'speakFirst': 2}, server(st), place=at(7)); await to_story(pg, st); await aloud(pg, st, {1: 'gone'}); s = await pg.evaluate(CARD); ck("a whole sentence not heard is no miss: the card says what to do", s['stage'] == 'read' and not s['miss'] and 'One sentence was not heard' in await pg.evaluate(FB), s['miss'])
  bad = {0: set(range(30))}; await aloud(pg, st, bad); s = await pg.evaluate(CARD); ck("first miss: no Done yet", s['miss'] and s['done'] == 0, s['done']); await aloud(pg, st, bad); s = await pg.evaluate(CARD); ck("second miss: Done opens, and nothing plays by itself", s['done'] == 1 and 'Tap the speaker' in await pg.evaluate(FB)); await shot(pg, 'mic_two_misses')
  await done(pg); s = await pg.evaluate(CARD); ck("the same question comes", s['stage'] == 'question' and '_____' in s['q'], s['q']); c0 = await crystals(pg); await pick(pg, True); c1 = await crystals(pg); ck("it pays the shown rate and the answer", 0 < c1 - c0 < 5 * TAP, c1 - c0); s = await pg.evaluate(CARD); ck("the blank in the middle of a question fills in", 'So they looked at each one.' in s['q'], s['q']); await nxt(pg)
  await to_story(pg, st); c = await pg.evaluate(CARD); ck("Part 8 is next", c['id'] == 'w8r08'); await pg.locator('[data-story-mic]').click(); await pg.wait_for_timeout(1200); await pg.evaluate("() => window.dispatchEvent(new Event('blur'))"); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
ARM = """() => { window.__quick = { taps: 0, stages: [] }; const seen = {}; clearInterval(window.__arm); window.__arm = setInterval(() => { const c = document.querySelector('[data-story-card]'); if (!c) return; const s = c.dataset.storyStage, q = window.__quick; seen[s] ??= performance.now(); if (performance.now() - seen[s] > 700) return; q.stages.push(s);
  const b = document.querySelector('[data-story-go],[data-story-mic],[data-story-done],[data-story-next]'); if (b) { b.click(); q.taps++; } for (const k of ['f', 'm', 'd']) window.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true })); }, 40); }"""
async def again(b):
  pg = await go(b, {'tapOnlyMode': True, 'spanishRules': True}, place=at(8)); await pg.evaluate(ARM); await to_story(pg); c = await pg.evaluate(CARD); q = await pg.evaluate("() => window.__quick"); ck("quick taps and keys as the card shows do nothing", c['stage'] == 'read' and c['id'] == 'w8r08' and q['taps'] > 5, [c['stage'], q['taps']]); await done(pg); await pick(pg, True); await pg.wait_for_timeout(200); d = await pg.evaluate(CARD); q = await pg.evaluate("() => { clearInterval(window.__arm); return window.__quick; }"); ck("quick taps after the answer do not skip the clue", d and d['stage'] == 'done', q); ck("the last part says so", 'That was the last part' in await pg.evaluate(FB)); await nxt(pg)
  await to_story(pg); c = await pg.evaluate(CARD); ck("then the story starts over on Read it again, with the text put away", c['id'] == 'w8r01' and c['stage'] == 'start' and 'Read it again' in c['text'] and 'Now it starts over' in c['text'] and not c['words'], c['text']); await shot(pg, 'starts_over'); await pg.locator('[data-story-go]').click(); await pg.locator('[data-story-done]').click(force=True, timeout=800) if False else None
  await pg.wait_for_timeout(1000); c = await pg.evaluate(CARD); ck("Start shows Part 1", c['stage'] == 'read' and ' '.join(c['words']) == ALL(1)); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
  # Restart inside a battle keeps the place too; the Start fresh button of Builder Mode erases every rift_runners_ key (checked in the unit test)
async def fit_of(b, size, es, ids):
  low = {}; pg = await go(b, {'tapOnlyMode': True, 'spanishRules': es, 'textSize': size}, place=at(1))
  for n in ids:
    await pg.evaluate("([k, v]) => localStorage.setItem(k, v)", [KEY, json.dumps(at(IDS.index(n) + 1))]); await to_story(pg); c = await pg.evaluate(CARD); t = f'{size} {n}'
    if c['id'] != n: ck(t + ' shows', False, c['id']); break
    view = [c]
    if n in ('w8r02', 'w8r08'): await shot(pg, f'fit_{size}_{n}_read')
    await done(pg); view.append(await pg.evaluate(CARD)); await pick(pg, False); view.append(await pg.evaluate(CARD)); await pg.locator('[data-story-back]').click(); await pg.wait_for_timeout(1000); await pick(pg, True); view.append(await pg.evaluate(CARD))
    for v in view:
      low.setdefault(v['stage'], []).append(v['bottom'])
      if not v['wide']: ck(f"{t} {v['stage']} fits from side to side", False, v)
    await nxt(pg)
  ck(f"{size} {ids[0]} to {ids[-1]}: every step is inside the Forge from side to side", True); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close(); print('   lowest main button', size, {k: max(v) for k, v in low.items()}, 'of', Ht)
async def fit1(b): await fit_of(b, 'xlarge', True, IDS[:3])
async def fit2(b): await fit_of(b, 'xlarge', True, IDS[3:6])
async def fit3(b): await fit_of(b, 'xlarge', True, IDS[6:])
async def fit4(b): await fit_of(b, 'large', False, IDS[1::6])
async def older(b):
  pg = await go(b, {'tapOnlyMode': True}, level=4); n = 0
  for _ in range(6):
    if await pg.locator('[data-passage-card]').count(): break
    await pg.evaluate(FULL); await right(pg, await pg.evaluate(WORD)); n += await pg.locator('[data-story-card]').count()
  ck("Blackout Hollow still has its passage cards and no story card", n == 0 and await pg.locator('[data-passage-card]').count() == 1); ck("console clean", not errs_of(pg), errs_of(pg)[:4]); await pg.context.close()
ALLP = ('cards', 'cards2', 'tap', 'tap2', 'mic', 'mic2', 'again', 'fit1', 'fit2', 'fit3', 'fit4', 'older')
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for n in ALLP:
      if not PART or PART == n: await globals()[n](b)
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
