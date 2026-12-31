"""S-599 in headless Chrome: on every reading card the mic stays shut until the student's tap, Get ready shows while it opens, and nothing said
once the card says to read is lost. The mic is a stand-in that takes 0.8 seconds to open and then plays a tone that climbs 400 Hz a second, so the
pitch at the start of a sent recording tells how long after the opening it begins. A stand-in answers for the speech checker (no Azure).
Usage: python3 s599_ready.py WIDTH HEIGHT PORT KIND   (KIND: phrase, story, passage, seal, scan; PYTHONPATH=tools/studio-tests/pyshim)"""
import asyncio, json, os, re, struct, sys, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), os.path.join(os.path.dirname(H), 'w7l5')]
from playwright.async_api import async_playwright
import w3l2_open as W
F75 = os.path.join(os.path.dirname(H), 'w7l5/w7l5_words_play.py'); Q = {'__file__': F75, '__name__': 'w75'}
Wd, Ht, PORT, KIND = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; W.URL = f'http://localhost:{PORT}/rift-runners-studio/'; R = []; OUT = os.environ.get('SHOTS', '')
exec(compile(open(F75, encoding='utf8').read().replace('asyncio.run(main())', ''), F75, 'exec'), Q); right, WORD = Q['right'], Q['WORD']; W.URL = f'http://localhost:{PORT}/rift-runners-studio/'
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + f'{KIND} {Wd}: {n}' + (f'  {str(d)[:260]}' if d != '' else ''))
HOOK = """(() => { window.__asks = 0; window.__open = 0; navigator.mediaDevices.getUserMedia = async () => { window.__asks++; await new Promise(r => setTimeout(r, 800));
  const c = new AudioContext(); const d = c.createMediaStreamDestination(), o = c.createOscillator(), g = c.createGain(); g.gain.value = 0.3; const t = c.currentTime; o.frequency.setValueAtTime(400, t); o.frequency.linearRampToValueAtTime(400 + 400 * 12, t + 12); o.connect(g); g.connect(d); o.start(); window.__open = performance.now(); return d.stream; };
  window.__see = []; let last = ''; setInterval(() => { const q = (s) => document.querySelector(s); const b = q('[data-phrase-mic],[data-story-mic],[data-passage-mic]'); const s = b ? (b.dataset.phraseMic || b.dataset.storyMic || b.dataset.passageMic) : q('[data-testid=rift-seal-get-ready],[data-testid=scan-story-get-ready]') ? 'opening' : (q('[data-testid=rift-seal-next]') || (q('[data-testid=scan-story-next]') && !q('[data-testid=scan-story-next]').disabled)) ? 'reading' : 'idle';
    if (s !== last) { last = s; window.__see.push([s, Math.round(performance.now()), document.body.innerText.match(/get ready[^\\n]*/i)?.[0] || '']); } }, 10); })()"""
def start_hz(wav):
  n = 1600; x = struct.unpack('<%dh' % n, wav[44:44 + 2 * n]); z = [i for i in range(1, n) if x[i - 1] < 0 <= x[i]]; return (len(z) - 1) * 16000 / (z[-1] - z[0])
async def main():
  sent = []
  async def worker(r):
    u = r.request.url
    if '/passage' in u:
      ref = urllib.parse.unquote(u.split('ref=')[1]); sent.append(r.request.post_data_buffer); b = {'ok': True, 'words': [dict(w=w, accuracy=95, error='None', phonemes=[]) for w in re.findall(r"[a-z']+", ref.lower())]}
    else: b = {'ok': True, 'region': 'test'}
    await r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body=json.dumps(b))
  async def bg(ctx): await ctx.route(re.compile('.*rift-runners-speech.*'), worker); await ctx.route('https://script.google.com/**', lambda r: r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, body=json.dumps({'ok': True, 'mic': 'on', 'code': 'RR-BCRH', 'got': []})))
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); ALLOW = "localStorage.setItem('rift_runners_mic_v1', JSON.stringify({ none: { on: true, by: 'teacher', at: 1 }, 'RR-BCRH': { on: true, by: 'sheet', at: 1 } }));"
    if KIND == 'scan':
      ctx = await b.new_context(viewport={'width': Wd, 'height': Ht}); await ctx.add_init_script(ALLOW + HOOK); await bg(ctx); pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
      await pg.goto(W.URL, wait_until='networkidle'); await pg.get_by_role('button', name=re.compile(r'^No(\s|$|,)')).first.click(); await pg.wait_for_timeout(700); await pg.locator('[role=dialog] input').fill('RR-BCRH'); await pg.get_by_role('button', name=re.compile('Save code')).first.click(); await pg.wait_for_timeout(1800)
      await pg.evaluate("""() => { const K='rift_runners_gemini_w1l1_v1', P=JSON.parse(localStorage.getItem(K)); P.levelDifficultyStars={'w1-l1':{normal:3},'w1-l2':{normal:3}}; P.wins=2; localStorage.setItem(K, JSON.stringify(P));
        const st={bossesDone:[],teacherAsked:false,doneCodes:[],skippedCodes:[],parts:{'RR-BCRH':{firstStart:1,activeMs:1,wordIndex:0,weakRun:0,stoppedAfter:'stop',groups:[],missed:[],passageIndex:1,passagesStopped:false,passages:[],checker:{azure:0,chrome:0,tap:0},pieces:[{battles:0}]}}}; localStorage.setItem('rift_runners_scan_v1', JSON.stringify(st)); }""")
      await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500); await pg.locator('[data-testid=rift-scan-screen]').get_by_role('button', name='Start', exact=True).click(); mic = '[data-testid=scan-story-start]'; nxt = '[data-testid=scan-story-next]'
    else:
      lv = {'phrase': (8, 1), 'story': (8, 5), 'passage': (8, 4), 'seal': (8, 5)}[KIND]; pg = await W.open_level(b, Wd, Ht, world=lv[0], level=lv[1], diff='Normal', extra_settings={'seenKillCapTip': True, 'spanishCaptions': True}, before_goto=bg, init_script=ALLOW + HOOK); errs = None; pg.set_default_timeout(6000); await pg.wait_for_timeout(700)
      if KIND == 'seal':
        await pg.evaluate("() => { const e = window.__eng; e.creatures.length = 0; e.spawnQueue = []; e.wave = 6; e.phase = 'between'; e.setLocksReady(true); e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }"); await pg.wait_for_timeout(800); o = pg.locator('[data-testid="rift-seal-open"]')
        for _ in range(20):
          if await o.count(): break
          await pg.wait_for_timeout(700)
          for s in ('battle-order-ready', 'scout-report-ready', 'scout-report-hide', 'battle-order-got-it', 'scout-report-got-it', 'battle-order-choice-', 'scout-report-choice-'):
            x = pg.locator(f'[data-testid^="{s}"]')
            if await x.count() and await x.first.is_enabled(): await x.first.click(); await pg.wait_for_timeout(200)
        await o.click(); mic = '[data-testid="rift-seal-read-aloud"]'; nxt = '[data-testid="rift-seal-next"]'
      else:
        await pg.evaluate("() => { const e = window.__eng; e.paused = true; e.wordsUntilWave = 90; }"); mic = nxt = f'[data-{KIND}-mic]'
        for _ in range(12):
          if await pg.locator(f'[data-{KIND}-card]').count(): break
          await pg.evaluate("() => { window.__eng.crystals = 100; }"); await right(pg, await pg.evaluate(WORD))
        g = pg.locator(f'[data-{KIND}-go]')
        await pg.wait_for_timeout(1200)
        if await g.count(): await g.first.click()
    await pg.wait_for_timeout(1800); ck('the card shows with its mic button', await pg.locator(mic).count())
    a = await pg.evaluate('window.__asks'); ck('the mic is shut until the tap', a == 0, a)
    await pg.evaluate('window.__see.length = 0'); t = await pg.evaluate('performance.now()'); await pg.locator(mic).first.click(); await pg.wait_for_timeout(450)
    if OUT: await pg.screenshot(path=f'{OUT}/ready_{KIND}_{Wd}.png')
    await pg.wait_for_timeout(1500)
    if OUT: await pg.screenshot(path=f'{OUT}/read_{KIND}_{Wd}.png')
    see = await pg.evaluate('window.__see'); op = await pg.evaluate('window.__open'); ck('one mic was asked for, at the tap', await pg.evaluate('window.__asks') == 1)
    st = [s[0] for s in see]; ck('Get ready shows, then the read starts', st[:2] == ['opening', 'reading'] and 'ready' in see[0][2].lower(), see)
    lit = see[1][1] if len(see) > 1 else 0; ck('it says to read only after the mic is on', lit >= op, f'{round(op - t)} ms to open, then {round(lit - op)} ms')
    await pg.locator(nxt).first.click(); await pg.wait_for_timeout(1500); hz = start_hz(sent[0]) if sent else 0; begin = (hz - 400) / 400 * 1000
    ck('the recording begins no later than the moment the card says to read', sent and begin <= lit - op + 90, f'recording begins {round(begin)} ms after the opening, the card says to read at {round(lit - op)} ms')
    errs = Q['errs_of'](pg) if errs is None else errs; ck('no console errors', not errs, errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close()
asyncio.run(main())
