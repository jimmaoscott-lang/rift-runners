"""S-601 to S-603 in headless Chrome, with a stand-in mic, speech checker and Sheet (no Azure). Usage: python3 s602_play.py WIDTH HEIGHT PORT PART
PART fits: the sound check screen, three readings, save, the Sheet record, turned off by the teacher, Teacher Mode. PART slow: the checker answers late.
PART forge: three close misses in a battle open the sound check; a saved fit then pays like any right word (needs PYTHONPATH=tools/studio-tests/pyshim)."""
import asyncio, json, os, re, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht, PORT, PART = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; W.URL = f'http://localhost:{PORT}/rift-runners-studio/'; R = []; OUT = os.environ.get('SHOTS', '')
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + f'{PART} {Wd}x{Ht}: {n}' + (f'  {str(d)[:260]}' if d != '' else ''))
CODE = 'RR-BCRH'; st = {'said': None, 'fits': {}, 'late': 0, 'asks': 0}; posted = []; asked = []
HOOK = f"""(() => {{ navigator.mediaDevices.getUserMedia = async () => {{ const c = new AudioContext(), d = c.createMediaStreamDestination(), o = c.createOscillator(), g = c.createGain(); g.gain.value = 0.3; o.frequency.value = 300; o.connect(g); g.connect(d); o.start(); return d.stream; }};
  if (!localStorage.getItem('rift_runners_report_v1')) localStorage.setItem('rift_runners_report_v1', JSON.stringify({{ code: '{CODE}', asked: true, dev: 'ABCDEF' }})); localStorage.setItem('rift_runners_mic_v1', JSON.stringify({{ '{CODE}': {{ on: true, by: 'sheet', at: 1 }} }})); localStorage.setItem('rift_runners_scan_v1', JSON.stringify({{ bossesDone: [], doneCodes: ['{CODE}'], skippedCodes: [], parts: {{}} }})); }})()"""
def answer(word, want, said):
  bad = sum(a != b for a, b in zip(want, said)); acc = round(96 - 88 * bad / len(want))
  return {'ok': True, 'status': 'Success', 'heard': word, 'score': {'accuracy': acc}, 'word': {'w': word, 'accuracy': acc, 'error': 'None', 'phonemes': [{'p': a, 'score': 96, 'best': [{'p': a, 'score': 96}]} if a == b else {'p': a, 'score': 8, 'best': [{'p': b, 'score': 100}, {'p': a, 'score': 8}]} for a, b in zip(want, said)]}}
async def main():
  async def speech(r):
    u = r.request.url; b = {'ok': True, 'region': 'test'}
    if '/check' in u: b = st['said']
    else:
      st['asks'] += 1
      if st['asks'] <= st['late']: await asyncio.sleep(5)
    try: await r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body=json.dumps(b))
    except Exception: pass
  async def sheet(r):
    u = r.request.url
    if '?mic=' in u:
      import urllib.parse; q = urllib.parse.parse_qs(u.split('?')[1]); asked.append(q); b = {'ok': True, 'code': CODE, 'mic': 'on', 'version': 4}
      if 'fits' in q: b['fits'] = {k: st['fits'].get(k, 'on') for k in q['fits'][0].split(',')}
    else: recs = json.loads(r.request.post_data)['records']; posted.extend(recs); b = {'ok': True, 'got': [x['id'] for x in recs]}
    await r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body=json.dumps(b))
  async def bg(ctx): await ctx.route(re.compile('.*rift-runners-speech.*'), speech); await ctx.route('https://script.google.com/**', sheet)
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    if PART == 'slow':
      st['late'] = 2; t = time.time(); pg = await W.open_level(b, Wd, Ht, world=2, level=2, diff='Normal', before_goto=bg, init_script=HOOK); say = pg.get_by_role('button', name=re.compile('SAY IT')); first = await say.count(); got = None
      while time.time() - t < 40:
        if await say.count(): got = round(time.time() - t, 1); break
        await pg.wait_for_timeout(400)
      ck('two late answers: SAY IT is not there at first, then comes by itself', not first and got, f'{st["asks"]} questions, SAY IT after {got} seconds'); await pg.wait_for_timeout(4000); ck('it stops asking once it has an answer', st['asks'] == 3, st['asks'])
      ck('no page errors', not [e for e in pg._errs if 'Failed to load' not in e and 'speech' not in e.lower()], pg._errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close(); return
    if PART == 'forge':
      F75 = os.path.join(os.path.dirname(H), 'w7l5/w7l5_words_play.py'); sys.path.insert(0, os.path.dirname(F75)); Q = {'__file__': F75, '__name__': 'w75'}; exec(compile(open(F75, encoding='utf8').read().replace('asyncio.run(main())', ''), F75, 'exec'), Q); W.URL = f'http://localhost:{PORT}/rift-runners-studio/'
      pg = await W.open_level(b, Wd, Ht, world=2, level=1, diff='Normal', before_goto=bg, init_script=HOOK, extra_settings={'seenKillCapTip': True}); await pg.wait_for_timeout(700); await pg.evaluate("() => { const e = window.__eng; e.paused = true; e.wordsUntilWave = 90; }"); T = pg.locator('#quick-voice-check-title'); n = 0
      async def say():
        await pg.evaluate("() => { window.__eng.crystals = 100; }"); await Q['swap'](pg, 'chip'); st['said'] = answer('chip', ['tʃ', 'ɪ', 'p'], ['ʃ', 'ɪ', 'p']); await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); s = pg.get_by_role('button', name=re.compile('SPEAK NOW'))
        for _ in range(40):
          await pg.wait_for_timeout(100)
          if await s.count(): break
        await pg.wait_for_timeout(500)
        if await s.count(): await s.first.click()
        await pg.wait_for_timeout(1200)
      for _ in range(5):
        await say(); n += 1
        if await T.count(): break
        for nm in ('Close', 'Got it', 'Try again'):
          x = pg.get_by_role('button', name=re.compile('^' + nm))
          if await x.count() and await x.first.is_visible(): await x.first.click(); await pg.wait_for_timeout(300)
      ck('three close misses open the sound check', n == 3 and await T.count(), n); await pg.evaluate("() => localStorage.setItem('x', '1')"); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
      await pg.evaluate("([c]) => localStorage.setItem('rift_runners_voice_fits_v1', JSON.stringify({ [c]: { 'tʃ>ʃ': { state: 'on', word: 'chip', at: 1 } } }))", [CODE]); await pg.close(); pg = await W.open_level(b, Wd, Ht, world=2, level=1, diff='Normal', before_goto=bg, init_script=HOOK + f"; localStorage.setItem('rift_runners_voice_fits_v1', JSON.stringify({{ '{CODE}': {{ 'tʃ>ʃ': {{ state: 'on', word: 'chip', at: 1 }} }} }}));", extra_settings={'seenKillCapTip': True}); await pg.wait_for_timeout(700); await pg.evaluate("() => { const e = window.__eng; e.paused = true; e.wordsUntilWave = 90; }")
      await say(); t = await pg.evaluate("() => document.querySelector('aside[data-tut=forge]').innerText"); ck('with the fit saved, the same reading is a right word on the first try', re.search(r'chip\s*\n?.*first try', t.split('Recent forged')[1], re.S) and 'Voice fit on' in t, t[-160:])
      ck('no page errors', not [e for e in pg._errs if 'Failed to load' not in e], pg._errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close(); return
    pg = await W.open_level(b, Wd, Ht, world=2, level=1, diff='Normal', before_goto=bg, init_script=HOOK, extra_settings={'seenKillCapTip': True}); await pg.wait_for_timeout(700); await pg.evaluate("() => { window.__eng.paused = true; }"); D = pg.locator('[role=dialog]').last
    async def openc():
      await pg.get_by_role('button', name='Open Settings').first.click(); await pg.wait_for_timeout(400); await pg.get_by_role('button', name=re.compile('^Check ')).first.scroll_into_view_if_needed(); names = [await x.inner_text() for x in await pg.get_by_role('button', name=re.compile('^Check ')).all()]; await pg.get_by_role('button', name=re.compile(r'^Check ch\b')).first.click(); await pg.wait_for_timeout(500); return names
    async def read(word, want, said):
      st['said'] = answer(word, want, said); s = pg.locator('[data-testid=voice-check-say]'); await s.click()
      for _ in range(40):
        await pg.wait_for_timeout(100)
        if 'LISTENING FOR' in await s.inner_text(): break
      await pg.wait_for_timeout(500)
      if 'LISTENING' in await s.inner_text(): await s.click()
      for _ in range(40):
        await pg.wait_for_timeout(100)
        if 'LISTENING' not in await s.inner_text() and 'STARTING' not in await s.inner_text(): break
      await pg.wait_for_timeout(200); return await pg.locator('[data-testid=voice-check-coach]').inner_text()
    names = await openc(); ck('the sound check opens from Settings', await D.locator('#quick-voice-check-title').count(), names); w = re.search(r'SAY "(\w+)"', await pg.locator('[data-testid=voice-check-say]').inner_text())[1].lower(); ch = ['tʃ', 'ɪ', 'p'] if w == 'chip' else None; ck('the word is chip', w == 'chip', w)
    save = pg.locator('[data-testid=voice-fit-save]'); t = await D.inner_text(); ck('Count, Adapt all and Ease are gone', not re.search('Count "|Adapt all|Ease mic', t))
    c = await read(w, ch, ['d', 'ɑ', 'g']); ck('a wrong word: says which part was off, never what it heard', 'did not match' in c and 'heard' not in c and not await save.count(), c)
    if OUT: await pg.screenshot(path=f'{OUT}/fit_far_{Wd}.png')
    SH = ['ʃ', 'ɪ', 'p']; c1 = await read(w, ch, SH); c2 = await read(w, ch, SH); ck('ship for chip twice: counts down, no save yet', 'sh for ch' in c1 and '2 more times' in c1 and '1 more time ' in c2 and not await save.count(), [c1, c2])
    await read(w, ch, ['ʃ', 'ɪ', 't']); c = await read(w, ch, SH); ck('a wrong word in between starts the count again', '2 more times' in c and not await save.count(), c)
    await read(w, ch, SH); c = await read(w, ch, SH); ck('the third in a row offers to save, by name', 'same way 3 times' in c and 'sh for ch' in await save.inner_text(), c)
    if OUT: await pg.screenshot(path=f'{OUT}/fit_save_{Wd}.png')
    await save.scroll_into_view_if_needed(); await save.click(); await pg.wait_for_timeout(300); t = await D.inner_text(); ck('saved, listed, and it says the teacher can see it', 'Saved: sh for ch' in t and 'Your teacher can see this' in t and 'My voice fits' in t)
    c = await read(w, ch, SH); ck('now ship passes for chip', 'passed with your voice fit' in c, c); c = await read(w, ch, ['ʃ', 'ɑ', 'p']); ck('shop still does not', 'did not match' in c or 'Close' in c, c)
    if OUT: await pg.screenshot(path=f'{OUT}/fit_saved_{Wd}.png')
    fit = await D.evaluate("e => e.scrollWidth <= e.clientWidth + 1"); ck('no sideways scroll', fit); await pg.wait_for_timeout(1800); f = [x for x in posted if x['kind'] == 'fit']; ck('the Sheet gets one record with the name, and no recording', len(f) == 1 and f[0]['label'] == 'sh for ch' and f[0]['fit'] == 'tʃ>ʃ' and f[0]['word'] == w and f[0]['by'] == 'student' and set(f[0]) == {'v', 'id', 'code', 'dev', 'kind', 'at', 'tz', 'fit', 'label', 'word', 'act', 'by'}, f)
    await pg.get_by_role('button', name='Done', exact=True).last.click(); await pg.wait_for_timeout(300); await pg.get_by_role('button', name='Close settings').click(); st['fits'] = {'tʃ>ʃ': 'off'}
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500); ck('the next start asks about that fit', asked[-1].get('fits') == ['tʃ>ʃ'], asked[-1]); await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(400)
    got = await pg.evaluate("JSON.parse(localStorage.getItem('rift_runners_voice_fits_v1'))"); ck('Turn off in the Sheet reaches the game', got[CODE]['tʃ>ʃ']['state'] == 'off', got)
    await pg.get_by_role('button', name=re.compile('Teacher')).last.click(); await pg.wait_for_timeout(300); box = pg.locator('[role=dialog] input[type=password], [role=dialog] input[type=text]').last; await box.fill('rift2026'); await box.press('Enter'); await pg.wait_for_timeout(500)
    row = pg.locator('[data-testid=teacher-voice-fits]'); t = await row.inner_text(); ck('Teacher Mode lists it: the code, the name, the word, turned off', CODE in t and 'sh for ch' in t and 'saved on "chip"' in t and 'Turned off' in t, t); await row.scroll_into_view_if_needed()
    if OUT: await pg.screenshot(path=f'{OUT}/fit_teacher_{Wd}.png')
    errs = [e for e in pg._errs if 'Failed to load' not in e]; ck('no page errors', not errs, errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close()
asyncio.run(main())
