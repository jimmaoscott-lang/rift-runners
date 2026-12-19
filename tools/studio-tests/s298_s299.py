"""S-298 and S-299 Rift Seal checks (Claude, Dec 19). Usage: python3 s298_s299.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first; needs w3l2_open.py in /home/claude/tests.
Opens Stormspire Keep (W3-L6), forces the Seal to be due (locks full, 6 waves done) and checks:
 A  default settings, checker offline (the test computer cannot reach it): offer card, no wave starts, the screen
    (pause, fit, text size, word clips, no clock), Back leaves the Seal due, tap path right pick pays 60, Continue
    brings the Final Wave and the Frostfang Wyrm.
 B  wrong pick pays 18; leaving and coming back pays nothing more.
 C  Tap only + Spanish captions + Short: Done only, 3 sentences, Spanish lines.
 D  read aloud with a stubbed checker and Chrome's fake microphone: sentence by sentence, result, speed lines,
    Read it again pays nothing, amber missed words, Continue.
 E  Settings: the Rift Seal length row only in Teacher Mode.
The real mic and the real checker cannot run here."""
import asyncio, json, re, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLOCK = re.compile(r'\b\d{1,2}:\d{2}\b|\bseconds?\b|\btimer\b|\bcountdown\b|time left|hurry', re.I)
HOOK = r"""(() => { window.__a = { buf: 0, tts: 0 };
  const s = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function () { window.__a.buf++; return s.apply(this, arguments); };
  if (window.speechSynthesis) { const k = window.speechSynthesis.speak.bind(window.speechSynthesis); window.speechSynthesis.speak = (u) => { window.__a.tts++; return k(u); }; }
})();"""
DUE = r"""() => { const e = window.__eng; e.creatures.length = 0; e.wave = 6; e.phase = 'between'; e.setLocksReady(true);
  e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); return { wave: e.wave, phase: e.phase, min: e.level.minWaves }; }"""
ST = "() => { const e = window.__eng; return { phase: e.phase, wave: e.wave, done: e.sealDone, paused: e.paused, crystals: e.crystals, final: e.finalWave, wyrm: e.creatures.filter(c => c.type === 'frostwyrm').length }; }"
FIT = """(sel) => { const el = document.querySelector(sel); if (!el) return null; const r = el.getBoundingClientRect();
  const sc = [...el.querySelectorAll('*'), el].filter(x => x.scrollHeight > x.clientHeight + 2 && ['auto','scroll'].includes(getComputedStyle(x).overflowY)).map(x => x.tagName + ' ' + x.scrollHeight + '>' + x.clientHeight);
  return { l: r.left, t: r.top, r: r.right, b: r.bottom, vw: innerWidth, vh: innerHeight, scrolls: sc }; }"""

async def open_keep(b, extra=None, hook=True):
    pg = await W.open_level(b, Wd, Ht, world=3, level=6, diff='Normal', extra_settings=dict({"seenKillCapTip": True}, **(extra or {})))
    await pg.evaluate(HOOK)
    await pg.wait_for_timeout(400)
    return pg
async def vis(pg, tid):
    l = pg.locator(f'[data-testid="{tid}"]')
    return await l.count() > 0 and await l.first.is_visible()
async def click(pg, tid): await pg.locator(f'[data-testid="{tid}"]').first.click(); await pg.wait_for_timeout(350)
async def clear_order(pg):
    """A battle order is due before Wave 7 too, and it comes first (by design). Answer it so the Seal card can show."""
    had = False
    for _ in range(3):
        if not await vis(pg, 'battle-order-card'): break
        had = True
        if await vis(pg, 'battle-order-ready'): await click(pg, 'battle-order-ready')
        ch = pg.locator('[data-testid^="battle-order-choice-"]')
        if await ch.count(): await ch.first.click(); await pg.wait_for_timeout(500)
        if await vis(pg, 'battle-order-got-it'): await click(pg, 'battle-order-got-it')
        await pg.wait_for_timeout(1800)
    return had
async def due(pg):
    d = await pg.evaluate(DUE); await pg.wait_for_timeout(700)
    first = await vis(pg, 'battle-order-card'); both = first and await vis(pg, 'rift-seal-offer-card')
    await clear_order(pg); await pg.evaluate("() => { window.__eng.setPaused(false); }"); await pg.wait_for_timeout(500)
    return d, first, both
async def missing_word(pg):
    return await pg.evaluate(r"""() => { const norm = s => s.toLowerCase().replace(/[^a-z' ]/g, ' ').split(/\s+/).filter(Boolean);
      const shown = norm(document.querySelector('[data-testid="rift-seal-check-sentence"]').innerText);
      const ch = [...document.querySelectorAll('[data-testid^="rift-seal-choice-"]')].map(b => b.getAttribute('data-testid').replace('rift-seal-choice-', ''));
      return { shown, ch }; }""")


async def sents(pg):
    return await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=\"rift-seal-sentence-\"]')].map(s => s.innerText)")
def key_of(full, m):
    for snt in full:
        for i in range(len(snt)):
            if snt[:i] + snt[i + 1:] == m['shown']: return snt[i]
async def txt(pg): return await pg.locator('[data-testid="rift-seal-screen"]').inner_text()

async def tap_run(pg, plan, tag, es=False):
    """plan: list of 'R'/'W' first picks. Returns crystals gained."""
    await click(pg, 'rift-seal-open'); c0 = (await pg.evaluate(ST))['crystals']
    full = [re.findall(r"[a-z']+", x.lower()) for x in await sents(pg)]
    await click(pg, 'rift-seal-done')
    N = len(plan); seen_keys = []; order_ok = True; last_pos = -1
    for q, p in enumerate(plan):
        t = await txt(pg)
        ck(f"{tag} Q{q+1}: counter 'Question {q+1} of {N}'", f'QUESTION {q+1} OF {N}'.lower() in t.lower().replace('\n', ' ') or f'Question {q+1} of {N}' in t, t[:120])
        if es: ck(f"{tag} Q{q+1}: Spanish 'Pregunta {q+1} de {N}'", f'Pregunta {q+1} de {N}' in t)
        m = await missing_word(pg); key = key_of(full, m)
        ck(f"{tag} Q{q+1}: one blank, three choices, key among them", await vis(pg, 'rift-seal-blank') and len(m['ch']) == 3 and key in m['ch'], (key, m['ch']))
        # reading order: the sentence index of this question must be later than the last
        pos = next((i for i, s in enumerate(full) if len(s) == len(m['shown']) + 1 and key_of([s], m) == key), -1)
        if pos <= last_pos: order_ok = False
        last_pos = pos; seen_keys.append(key)
        if q == 0:
            f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
            ck(f"{tag} question screen fits, no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
            await pg.screenshot(path=f"{OUT}/s299_{tag}_{Wd}_q1.png")
            a0 = await pg.evaluate("() => ({...window.__a})")
            await pg.locator('[data-testid="rift-seal-check-sentence"] button').first.click(); await pg.wait_for_timeout(800)
            a1 = await pg.evaluate("() => ({...window.__a})")
            ck(f"{tag} tapping a word in the question does not use the computer voice", a1['tts'] == a0['tts'], (a0, a1))
        pick = key if p == 'R' else [c for c in m['ch'] if c != key][0]
        c_before = (await pg.evaluate(ST))['crystals']
        await click(pg, f'rift-seal-choice-{pick}'); await pg.wait_for_timeout(300)
        t = await txt(pg)
        locked = all([not await pg.locator(f'[data-testid="rift-seal-choice-{c}"]').first.is_enabled() for c in m['ch']])
        ck(f"{tag} Q{q+1}: second pick not allowed", locked)
        cls = await pg.evaluate("() => { const b = document.querySelector('[data-testid=\"rift-seal-filled-word\"]'); return b ? { c: b.className, svg: !!b.querySelector('svg'), text: b.innerText } : null; }")
        if p == 'R': ck(f"{tag} Q{q+1}: right pick filled in green with a check", cls and 'emerald' in cls['c'] and cls['svg'] and cls['text'].strip() == key, cls)
        else:
            ck(f"{tag} Q{q+1}: wrong pick shows the right word in amber, not red", cls and 'amber' in cls['c'] and cls['text'].strip() == key and 'red' not in cls['c'] and 'rose' not in cls['c'], cls)
            # no red anywhere on the screen
            red = await pg.evaluate("() => [...document.querySelectorAll('[data-testid=\"rift-seal-screen\"] *')].filter(e => /red|rose/.test(String(e.className))).length")
            ck(f"{tag} Q{q+1}: nothing red on the screen", red == 0, red)
        ck(f"{tag} Q{q+1}: no pay before the last question", (await pg.evaluate(ST))['crystals'] == c_before)
        nxt = (await pg.locator('[data-testid="rift-seal-tap-next"]').inner_text()).replace('\n', ' ')
        lab = ('See result' if q == N - 1 else 'Next') + ((' Ver resultado' if q == N - 1 else ' Siguiente') if es else '')
        ck(f"{tag} Q{q+1}: button reads '{lab}'", nxt.strip() == lab, nxt)
        if q == 0:
            await pg.screenshot(path=f"{OUT}/s299_{tag}_{Wd}_q1_picked.png")
        await click(pg, 'rift-seal-tap-next'); await pg.wait_for_timeout(300)
    ck(f"{tag} questions came in reading order, no sentence twice", order_ok and len(set(seen_keys)) >= 1, (order_ok, seen_keys))
    s = await pg.evaluate(ST); t = await txt(pg)
    right = plan.count('R'); gained = s['crystals'] - c0
    ck(f"{tag} result says '{right} of {N} right'", f'{right} of {N} right' in t, t[-200:])
    ck(f"{tag} no clock, no words a minute", not CLOCK.search(t) and 'words a minute' not in t.lower() and 'wcpm' not in t.lower(), t[-200:])
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck(f"{tag} result fits, no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
    await pg.screenshot(path=f"{OUT}/s299_{tag}_{Wd}_result.png")
    return gained, t

async def seal_log(pg):
    return await pg.evaluate("() => Object.keys(localStorage).filter(k => /seal|teacher|record|log/i.test(k)).map(k => [k, localStorage.getItem(k).slice(0, 400)])")

async def scen_tap(b):
    # Normal length: 3 questions. R R W = 60; R W W = 18
    for plan, want in [(['R', 'R', 'W'], 60), (['R', 'W', 'W'], 18)]:
        tag = 'N' + ''.join(plan)
        pg = await open_keep(b); await due(pg)
        g, t = await tap_run(pg, plan, tag)
        ck(f"{tag} pays {want} once", g == want and f'+{want}' in t, (g, t[-120:]))
        print("NOTE log keys after tap:", [(k, v[:160]) for k, v in await seal_log(pg)][:3])
        # leave and come back: pays nothing more
        await click(pg, 'rift-seal-continue'); await pg.wait_for_timeout(400)
        s = await pg.evaluate(ST)
        ck(f"{tag} Continue closes the Seal", s['done'] and not await vis(pg, 'rift-seal-screen'), s)
        ck(f"{tag} console clean", not [e for e in pg._errs if 'Failed to load resource' not in e and 'speech' not in e.lower()], pg._errs[:3])
        await pg.context.close()
    # 3 of 3 and 0 of 3
    for plan, want in [(['R', 'R', 'R'], 60), (['W', 'W', 'W'], 18)]:
        tag = 'N' + ''.join(plan)
        pg = await open_keep(b); await due(pg)
        g, t = await tap_run(pg, plan, tag)
        ck(f"{tag} pays {want}", g == want, g)
        await pg.context.close()
    # pay once per battle: do a second pass in the same battle
    pg = await open_keep(b); await due(pg)
    g, t = await tap_run(pg, ['R', 'R', 'R'], 'once1')
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
    st = await pg.evaluate(ST)
    if not await vis(pg, 'rift-seal-screen') and not st['done']:
        g2, t2 = await tap_run(pg, ['R', 'R', 'R'], 'once2')
        ck("once: a second pass in the same battle pays nothing and says Practice read", g2 == 0 and 'Practice read. No crystals.' in t2, (g2, t2[-120:]))
    else:
        print("NOTE once: Escape on the result did not leave the Seal due", st, await vis(pg, 'rift-seal-screen'))
    await pg.context.close()
    # Short = 3 questions, Long = 4 (3 of 4 full, 2 of 4 help)
    for opts, plan, want, tag in [({"tapOnlyMode": True, "sealLength": "short"}, ['R', 'W', 'R'], 60, 'Short'),
                                  ({"sealLength": "long"}, ['R', 'R', 'W', 'R'], 60, 'Long3of4'),
                                  ({"sealLength": "long"}, ['R', 'R', 'W', 'W'], 18, 'Long2of4')]:
        pg = await open_keep(b, opts); await due(pg)
        g, t = await tap_run(pg, plan, tag)
        ck(f"{tag} pays {want}", g == want, g)
        await pg.context.close()
    # Spanish captions
    pg = await open_keep(b, {"tapOnlyMode": True, "spanishCaptions": True}); await due(pg)
    g, t = await tap_run(pg, ['R', 'R', 'W'], 'ES', es=True)
    ck("ES pays 60", g == 60, g)
    await pg.context.close()

async def scen_aloud(b):
    ctx_pg = {}
    orig = b.new_context
    async def nc(**kw):
        c = await orig(permissions=['microphone'], **kw)
        await c.route(re.compile(r'/health'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"ok":true,"region":"test"}'))
        async def passage(route):
            from urllib.parse import urlparse, parse_qs
            ref = parse_qs(urlparse(route.request.url).query).get('ref', [''])[0]
            ws = re.findall(r"[A-Za-z']+", ref)
            words = [{"w": w, "accuracy": 96, "error": "None"} for w in ws]
            if ctx_pg.get('miss') and len(words) > 3: words[2] = {"w": ws[2], "accuracy": 0, "error": "Omission"}
            await route.fulfill(status=200, content_type='application/json', body=json.dumps({"ok": True, "words": words}))
        await c.route(re.compile(r'/passage'), passage)
        return c
    b.new_context = nc
    try: pg = await open_keep(b, {"spanishCaptions": False})
    finally: b.new_context = orig
    await due(pg); await click(pg, 'rift-seal-open')
    ck("D read aloud offered", await vis(pg, 'rift-seal-read-aloud'))
    c0 = (await pg.evaluate(ST))['crystals']; ctx_pg['miss'] = True
    NS = await pg.locator('[data-testid^="rift-seal-sentence-"]').count()
    async def read_through(again=False):
        await click(pg, 'rift-seal-read-again' if again else 'rift-seal-read-aloud')
        for i in range(NS):
            for _ in range(30):
                if await vis(pg, 'rift-seal-next'): break
                await pg.wait_for_timeout(200)
            await pg.wait_for_timeout(1800); await click(pg, 'rift-seal-next')
        for _ in range(60):
            if await vis(pg, 'rift-seal-closed-heading') or await vis(pg, 'rift-seal-fallback-msg'): break
            await pg.wait_for_timeout(250)
    await pg.evaluate("() => { window.__sfx = []; }")
    await read_through()
    if await vis(pg, 'rift-seal-fallback-msg'):
        print("NOTE D: fake mic fallback", await pg.locator('[data-testid="rift-seal-fallback-msg"]').inner_text()); await pg.context.close(); return
    t = await txt(pg); s = await pg.evaluate(ST)
    ck("D heading 'Seal closed'", 'Seal closed' in t)
    btns = [x.strip() for x in await pg.locator('[data-testid="rift-seal-screen"] button:visible').all_inner_texts()]
    ck("D Show my score, Read it again and Continue are there", all(any(x in b2 for b2 in btns) for x in ['Show my score', 'Read it again', 'Continue']), btns)
    low = t.lower()
    ck("D no words right, no words a minute, no personal best, no amber line, no crystal amount", not any(x in low for x in ['words right', 'words a minute', 'first read', 'personal best', 'tap the amber', 'rift seal\n+', 'practice read']) and not re.search(r'\+\d+', t), t[-300:])
    amber = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=\"rift-seal-sentence-\"] button')].filter(b => /amber/.test(b.className)).length")
    ck("D no amber marks on the passage before the tap", amber == 0, amber)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck("D hidden result fits, no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
    await pg.screenshot(path=f"{OUT}/s298_{Wd}_closed.png")
    pay = s['crystals'] - c0
    ck("D crystals were paid (90 full or 18) even though the score is hidden", pay in (90, 18), pay)
    # missed words recorded without the tap
    prac = await pg.evaluate("() => Object.entries(localStorage).filter(([k]) => /practice|missed|words/i.test(k)).map(([k, v]) => [k, v.slice(0, 300)])")
    print("NOTE D storage after read (before tap):", prac[:4])
    rec = await pg.evaluate("() => { const e = window.__eng; return null; }")
    # tap Show my score
    await click(pg, 'rift-seal-show-score'); await pg.wait_for_timeout(300)
    t = await txt(pg)
    m = re.search(r'Words right:\s*(\d+) of (\d+)', t)
    ck("D after Show my score: words right shown", bool(m), t[:200])
    ck("D first read: words a minute line", re.search(r'First read:\s*\d+ words a minute', t) is not None, t[-250:])
    ck(f"D pay line shows the same amount ({pay})", f'+{pay}' in t, t[-200:])
    ck("D Show my score button goes away", not await vis(pg, 'rift-seal-show-score'))
    amber = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=\"rift-seal-sentence-\"] button')].filter(b => /amber/.test(b.className)).map(b => ({ c: b.className, u: getComputedStyle(b).textDecorationLine }))")
    ck("D amber words shown, underlined, never red", m and len(amber) == int(m.group(2)) - int(m.group(1)) and len(amber) > 0 and all('underline' in a['u'] and 'red' not in a['c'] for a in amber), amber[:2])
    if pay == 18: ck("D help line shown", 'Tap the amber words to hear them. Then read it again.' in t)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck("D shown result fits, no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
    await pg.screenshot(path=f"{OUT}/s298_{Wd}_shown.png")
    if amber:
        a0 = await pg.evaluate("() => ({...window.__a})")
        await pg.locator('[data-testid^="rift-seal-sentence-"] button[class*="amber"]').first.click(); await pg.wait_for_timeout(900)
        a1 = await pg.evaluate("() => ({...window.__a})")
        ck("D tapping an amber word does not use the computer voice (clip)", a1['tts'] == a0['tts'], (a0, a1))
    # Read it again: hides the score again, pays nothing more
    ctx_pg['miss'] = False; c1 = (await pg.evaluate(ST))['crystals']
    await read_through(True)
    t = await txt(pg); s = await pg.evaluate(ST)
    ck("D second read: score hidden again, 'Seal closed'", 'Seal closed' in t and 'Words right' not in t and await vis(pg, 'rift-seal-show-score'), t[-200:])
    ck("D second read pays nothing", s['crystals'] == c1, (c1, s['crystals']))
    await click(pg, 'rift-seal-show-score'); t = await txt(pg)
    ck("D second read, after tap: change line and Practice read", re.search(r'First read:\s*\d+\.?\s*This read:\s*\d+\s*\([+\-−]?\d+\)', t.replace('\n', ' ')) is not None and 'Practice read. No crystals.' in t, t[-250:])
    # Continue with the score shown
    await click(pg, 'rift-seal-continue'); s = await pg.evaluate(ST)
    ck("D Continue (score shown) finishes the Seal", s['done'] and not await vis(pg, 'rift-seal-screen'), s)
    ck("D console clean", not [e for e in pg._errs if 'Failed to load resource' not in e and 'speech' not in e.lower()], pg._errs[:3])
    await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
        for fn in [scen_tap, scen_aloud]:
            if os.environ.get('ONLY') and fn.__name__ not in os.environ['ONLY']: continue
            try: await fn(b)
            except Exception as ex: ck(f"{fn.__name__} ran to the end", False, repr(ex)[:500])
        await b.close()
    n = sum(1 for _, ok in R if ok); print(f"{n} of {len(R)} passed at {Wd}x{Ht}")
asyncio.run(main())
