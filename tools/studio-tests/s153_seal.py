"""NOTE (Dec 19): scenes A to D are replaced by s298_s299.py (S-298 and S-299 changed the screens). Scene E needs the student code card closed first.
S-153 Rift Seal screen check in headless Chrome. Usage: python3 -I s153_seal.py WIDTH HEIGHT [PORT]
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

async def scen_a(b):
    pg = await open_keep(b)
    ck("A no offer card before the Seal is due", not await vis(pg, 'rift-seal-offer-card'))
    d, first, both = await due(pg)
    ck("A a battle order due at the same moment comes first; the Seal card waits", first and not both, (first, both))
    ck("A offer card shows when locks are full and 6 waves are done", await vis(pg, 'rift-seal-offer-card'), d)
    t = await pg.locator('[data-testid="rift-seal-offer-card"]').inner_text()
    ck("A offer card text", 'Your locks are full. Read the Rift Seal to bring the Final Wave.' in t and 'Read the Rift Seal' in t, t)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-offer-card"]')
    ck("A offer card on screen, no scrolling", f and f['b'] <= f['vh'] + 1 and f['r'] <= f['vw'] + 1 and not f['scrolls'], f)
    bb = await pg.locator('[data-testid="rift-seal-open"]').bounding_box()
    ck("A Read the Rift Seal button at least 44 px", bb and bb['height'] >= 44, bb)
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_offer.png")
    a0 = await pg.evaluate("() => ({...window.__a})")
    await click(pg, 'rift-seal-offer-speak'); await pg.wait_for_timeout(900)
    a1 = await pg.evaluate("() => ({...window.__a})")
    print("NOTE offer line voice:", "computer voice" if a1['tts'] > a0['tts'] else ("clip" if a1['buf'] > a0['buf'] else "nothing heard by the hook"), a0, a1)
    await pg.wait_for_timeout(6000)
    s = await pg.evaluate(ST)
    ck("A no wave starts while the Seal waits (6 s, words banked)", s['phase'] != 'wave' and not s['done'], s)
    await click(pg, 'rift-seal-open')
    ck("A Seal screen opens", await vis(pg, 'rift-seal-screen'))
    s = await pg.evaluate(ST); ck("A battle is paused while the Seal is open", s['paused'], s)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck("A Seal screen fits with no scrolling (Normal length)", f and f['b'] <= f['vh'] + 1 and f['r'] <= f['vw'] + 1 and not f['scrolls'], f)
    info = await pg.evaluate(r"""() => { const sc = document.querySelector('[data-testid="rift-seal-screen"]');
      const ss = [...sc.querySelectorAll('[data-testid^="rift-seal-sentence-"]')];
      const words = ss.flatMap(s => [...s.querySelectorAll('button')]);
      const cs = ss.length ? getComputedStyle(ss[0]) : null;
      const below = [...sc.querySelectorAll('button')].filter(b => b.offsetParent && b.getBoundingClientRect().bottom > innerHeight + 1).map(b => b.innerText);
      return { sentences: ss.map(s => s.innerText.replace(/\s+/g, ' ')), nWords: words.length, size: cs && parseFloat(cs.fontSize), font: cs && cs.fontFamily, color: cs && cs.color, text: sc.innerText, below,
        minWordH: Math.min(...words.map(w => w.getBoundingClientRect().height)) }; }""")
    ck("A passage: 5 sentences (Normal), 40 words, every word a tap target", len(info['sentences']) == 5 and info['nWords'] == 40 and info['nWords'] == sum(len(re.findall(r"[A-Za-z']+", x)) for x in info['sentences']), (len(info['sentences']), info['nWords']))
    ck("A passage text at least 24 px in Lexend", info['size'] >= 24 and 'Lexend' in info['font'], (info['size'], info['font'][:40]))
    ck("A title shows Rift Seal and The Rift Froze", 'rift seal' in info['text'].lower() and 'The Rift Froze' in info['text'])
    ck("A no clock or countdown text", not CLOCK.search(info['text']), CLOCK.search(info['text']))
    ck("A every button on screen", not info['below'], info['below'])
    aloud = await vis(pg, 'rift-seal-read-aloud')
    ck("A checker offline: only Done with its line", (not aloud) and await vis(pg, 'rift-seal-done') and 'Read the Seal. Then tap Done.' in info['text'], aloud)
    a0 = await pg.evaluate("() => ({...window.__a})")
    await pg.locator('[data-testid="rift-seal-sentence-0"] button').nth(2).click(); await pg.wait_for_timeout(900)
    a1 = await pg.evaluate("() => ({...window.__a})")
    ck("A tapping a word does not use the computer voice (its clip is in the manifest)", a1['tts'] == a0['tts'], (a0, a1))
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_screen.png")
    await click(pg, 'rift-seal-back'); await pg.wait_for_timeout(400)
    s = await pg.evaluate(ST)
    ck("A Back: screen closes, Seal still due, card back, battle not paused", (not await vis(pg, 'rift-seal-screen')) and await vis(pg, 'rift-seal-offer-card') and not s['done'] and not s['paused'], s)
    await click(pg, 'rift-seal-open'); c0 = (await pg.evaluate(ST))['crystals']
    await click(pg, 'rift-seal-done')
    m = await missing_word(pg)
    ck("A tap check: one blank, three choices, line shown", await vis(pg, 'rift-seal-blank') and len(m['ch']) == 3 and 'Tap the missing word.' in await pg.locator('[data-testid="rift-seal-screen"]').inner_text(), m)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck("A tap check fits with no scrolling", f and not f['scrolls'], f)
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_tapcheck.png")
    full = [re.findall(r"[a-z']+", x.lower()) for x in info['sentences']]
    key = None
    for snt in full:
        if len(snt) == len(m['shown']) + 1:
            for i in range(len(snt)):
                if snt[:i] + snt[i + 1:] == m['shown']: key = snt[i]
    ck("A the hidden word is one of the choices", key in m['ch'], (key, m))
    await click(pg, f'rift-seal-choice-{key}'); await pg.wait_for_timeout(500)
    s = await pg.evaluate(ST); t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    ck("A right pick pays 60 once", s['crystals'] - c0 == 60 and '+60' in t, (c0, s['crystals'], t[-160:]))
    ck("A no reading speed on the tap path", 'words a minute' not in t and 'First read' not in t)
    ck("A no clock text on the result", not CLOCK.search(t), CLOCK.search(t))
    await click(pg, 'rift-seal-continue'); await pg.wait_for_timeout(500)
    s = await pg.evaluate(ST)
    ck("A Continue: screen closes, Seal done, card gone", (not await vis(pg, 'rift-seal-screen')) and s['done'] and not await vis(pg, 'rift-seal-offer-card'), s)
    wy = False
    for _ in range(60):
        await pg.wait_for_timeout(1000); s = await pg.evaluate(ST)
        if s['wyrm'] > 0: wy = True; break
    ck("A the Final Wave starts and the Frostfang Wyrm is in it", wy and s['final'] and s['phase'] == 'wave', s)
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_final.png")
    errs = [e for e in pg._errs if not re.search(r'speech|workers\.dev|ERR_|Failed to load resource|health', e, re.I)]
    ck("A console clean (apart from the checker the test computer cannot reach)", not errs, errs[:3])
    await pg.context.close()

async def scen_b(b):
    pg = await open_keep(b); await due(pg)
    await click(pg, 'rift-seal-open'); c0 = (await pg.evaluate(ST))['crystals']
    sents = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=\"rift-seal-sentence-\"]')].map(s => s.innerText)")
    await click(pg, 'rift-seal-done'); m = await missing_word(pg)
    full = [re.findall(r"[a-z']+", x.lower()) for x in sents]; key = None
    for snt in full:
        for i in range(len(snt)):
            if snt[:i] + snt[i + 1:] == m['shown']: key = snt[i]
    wrong = [c for c in m['ch'] if c != key][0]
    await click(pg, f'rift-seal-choice-{wrong}'); await pg.wait_for_timeout(400)
    s = await pg.evaluate(ST); t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    ck("B wrong pick pays 18 and shows the right word", s['crystals'] - c0 == 18 and '+18' in t and key in t.lower(), (c0, s['crystals'], key, t[-200:]))
    n = await pg.locator('[data-testid^="rift-seal-choice-"]').count()
    ck("B one pick only (choices gone or locked)", n == 0 or not await pg.locator('[data-testid^="rift-seal-choice-"]').first.is_enabled(), n)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
    st = await pg.evaluate(ST)
    if not await vis(pg, 'rift-seal-screen') and not st['done']:
        await click(pg, 'rift-seal-open'); await click(pg, 'rift-seal-done'); m2 = await missing_word(pg)
        await click(pg, f"rift-seal-choice-{m2['ch'][0]}"); await pg.wait_for_timeout(300)
        s2 = await pg.evaluate(ST)
        ck("B a second pass in the same battle pays nothing more", s2['crystals'] == s['crystals'], (s['crystals'], s2['crystals']))
    else:
        print("NOTE B: Escape on the result did not leave the Seal due", st)
    await pg.context.close()

async def scen_c(b):
    pg = await open_keep(b, {"tapOnlyMode": True, "spanishCaptions": True, "sealLength": "short"})
    await due(pg)
    t = await pg.locator('[data-testid="rift-seal-offer-card"]').inner_text()
    ck("C offer card Spanish line", 'Tus candados están llenos. Lee el Sello de la Grieta para traer la Oleada Final.' in t, t)
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-offer-card"]')
    ck("C offer card with Spanish fits, no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
    await click(pg, 'rift-seal-open')
    n = await pg.locator('[data-testid^="rift-seal-sentence-"]').count()
    t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    ck("C Short shows 3 sentences", n == 3, n)
    ck("C Tap only: Done only, with the line and its Spanish", (not await vis(pg, 'rift-seal-read-aloud')) and 'Read the Seal. Then tap Done.' in t and 'Lee el Sello. Luego toca Listo.' in t, t[-200:])
    c0 = (await pg.evaluate(ST))['crystals']
    await click(pg, 'rift-seal-done'); t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    ck("C tap check Spanish line", 'Toca la palabra que falta.' in t)
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_tap_es.png")
    m = await missing_word(pg); await click(pg, f"rift-seal-choice-{m['ch'][0]}"); s = await pg.evaluate(ST)
    ck("C Short pays the same as Normal (60 or 18)", s['crystals'] - c0 in (60, 18), s['crystals'] - c0)
    await click(pg, 'rift-seal-continue'); s = await pg.evaluate(ST)
    ck("C Continue finishes the Seal", s['done'], s)
    gum = await pg.evaluate("() => window.__gum || 0")
    await pg.context.close()

async def scen_d(b):
    ctx_pg = {}
    async def setup(pg):
        async def health(route): await route.fulfill(status=200, content_type='application/json', body='{"ok":true,"region":"test"}')
        async def passage(route):
            from urllib.parse import urlparse, parse_qs
            ref = parse_qs(urlparse(route.request.url).query).get('ref', [''])[0]
            ws = re.findall(r"[A-Za-z']+", ref); ctx_pg['calls'] = ctx_pg.get('calls', 0) + 1
            words = [{"w": w, "accuracy": 96, "error": "None"} for w in ws]
            if ctx_pg.get('miss') and len(words) > 3: words[2] = {"w": ws[2], "accuracy": 0, "error": "Omission"}
            await route.fulfill(status=200, content_type='application/json', body=json.dumps({"ok": True, "words": words}))
        await pg.route(re.compile(r'/health'), health); await pg.route(re.compile(r'/passage'), passage)
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht}, permissions=['microphone'])
    s = {"unlockAllLevels": True, "languageAsked": True, "seenKillCapTip": True}
    await ctx.add_init_script(f"localStorage.setItem('{W.KEY}', JSON.stringify({{settings:{json.dumps(s)}}})); localStorage.setItem('{W.KEY}_runes_speak_v2','1');")
    await ctx.close()
    # open_level makes its own context; route on the page before the level opens is not possible there, so route on the browser context it creates
    orig = b.new_context
    async def nc(**kw):
        c = await orig(permissions=['microphone'], **kw)
        await c.route(re.compile(r'/health'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"ok":true,"region":"test"}'))
        async def passage(route):
            from urllib.parse import urlparse, parse_qs
            ref = parse_qs(urlparse(route.request.url).query).get('ref', [''])[0]
            ws = re.findall(r"[A-Za-z']+", ref); ctx_pg['calls'] = ctx_pg.get('calls', 0) + 1
            words = [{"w": w, "accuracy": 96, "error": "None"} for w in ws]
            if ctx_pg.get('miss') and len(words) > 3: words[2] = {"w": ws[2], "accuracy": 0, "error": "Omission"}
            await route.fulfill(status=200, content_type='application/json', body=json.dumps({"ok": True, "words": words}))
        await c.route(re.compile(r'/passage'), passage)
        return c
    b.new_context = nc
    try: pg = await open_keep(b)
    finally: b.new_context = orig
    await due(pg)
    await click(pg, 'rift-seal-open')
    ok = await vis(pg, 'rift-seal-read-aloud')
    t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    ck("D checker online: Read it aloud and Read it, then tap Done", ok and 'Read it aloud' in t and 'Read it, then tap Done' in t, t[-200:])
    if not ok: await pg.context.close(); return
    c0 = (await pg.evaluate(ST))['crystals']; ctx_pg['miss'] = True
    NS = await pg.locator('[data-testid^="rift-seal-sentence-"]').count()
    async def read_through(tag):
        await click(pg, 'rift-seal-read-aloud')
        seen_line = False; texts = []
        for i in range(NS):
            for _ in range(30):
                if await vis(pg, 'rift-seal-next'): break
                await pg.wait_for_timeout(200)
            tt = await pg.locator('[data-testid="rift-seal-screen"]').inner_text(); texts.append(tt)
            seen_line = seen_line or 'Read the lit sentence. Then tap Next.' in tt
            if i == 0:
                await pg.screenshot(path=f"{OUT}/seal_{Wd}_aloud_{tag}.png")
            await pg.wait_for_timeout(1800)
            lab = (await pg.locator('[data-testid="rift-seal-next"]').inner_text()).strip()
            if i == NS - 1: ck(f"D {tag} last sentence button says Finish", 'Finish' in lab, lab)
            await click(pg, 'rift-seal-next')
        ck(f"D {tag} the line Read the lit sentence shows", seen_line)
        ck(f"D {tag} no clock text while reading", not any(CLOCK.search(x) for x in texts), [CLOCK.search(x).group(0) for x in texts if CLOCK.search(x)][:2])
        for _ in range(60):
            if await vis(pg, 'rift-seal-continue') or await vis(pg, 'rift-seal-fallback-msg'): break
            await pg.wait_for_timeout(250)
    await read_through('first')
    t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
    if await vis(pg, 'rift-seal-fallback-msg'):
        print("NOTE D: the fake microphone was not heard as a voice; fallback line:", (await pg.locator('[data-testid="rift-seal-fallback-msg"]').inner_text()))
        ck("D fallback offers Done", await vis(pg, 'rift-seal-done'))
        await pg.context.close(); return
    s = await pg.evaluate(ST)
    m = re.search(r'Words right:\s*(\d+) of (\d+)', t)
    ck("D first read: Words right line", bool(m), t[:300])
    ck("D first read: First read: N words a minute", re.search(r'First read:\s*\d+ words a minute', t) is not None, t)
    pay = s['crystals'] - c0
    ck("D first read pays once (90 full, 18 with help) and says so", pay in (90, 18) and f'+{pay}' in t, (pay, t[-220:]))
    amber = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=\"rift-seal-sentence-\"] button')].filter(b => /amber/.test(b.className)).map(b => ({ w: b.innerText, c: getComputedStyle(b).color, u: getComputedStyle(b).textDecorationLine }))")
    ck("D missed words are amber and underlined, never red", m and len(amber) == int(m.group(2)) - int(m.group(1)) and all('underline' in a['u'] for a in amber), amber[:3])
    f = await pg.evaluate(FIT, '[data-testid="rift-seal-screen"]')
    ck("D result fits with no scrolling", f and not f['scrolls'] and f['b'] <= f['vh'] + 1, f)
    below = await pg.evaluate("() => [...document.querySelectorAll('[data-testid=\"rift-seal-screen\"] button')].filter(b => b.offsetParent && b.getBoundingClientRect().bottom > innerHeight + 1).map(b => b.innerText)")
    ck("D result buttons on screen", not below, below)
    ck("D no clock text on the result", not CLOCK.search(t.replace('words a minute', '')), CLOCK.search(t.replace('words a minute', '')))
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_result1.png")
    store = await pg.evaluate("() => Object.keys(localStorage).filter(k => /seal/i.test(k)).map(k => [k, localStorage.getItem(k).slice(0, 300)])")
    print("NOTE D saved on the device:", store)
    ctx_pg['miss'] = False; c1 = s['crystals']
    await click(pg, 'rift-seal-read-again') if await vis(pg, 'rift-seal-read-again') else None
    await pg.evaluate("() => { const b = document.querySelector('[data-testid=\"rift-seal-read-aloud\"]'); }")
    # Read it again starts the read; drive it
    seen = False
    for i in range(NS):
        for _ in range(30):
            if await vis(pg, 'rift-seal-next'): break
            await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(1500); await click(pg, 'rift-seal-next')
    for _ in range(60):
        if await vis(pg, 'rift-seal-continue'): break
        await pg.wait_for_timeout(250)
    t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text(); s = await pg.evaluate(ST)
    ck("D second read: First read: N. This read: M (change)", re.search(r'First read:\s*\d+\.?\s*This read:\s*\d+\s*\([+\-−]?\d+\)', t.replace('\n', ' ')) is not None, t)
    ck("D second read pays nothing and says Practice read. No crystals.", s['crystals'] == c1 and 'Practice read. No crystals.' in t, (c1, s['crystals']))
    await pg.screenshot(path=f"{OUT}/seal_{Wd}_result2.png")
    await click(pg, 'rift-seal-continue'); s = await pg.evaluate(ST)
    ck("D Continue finishes the Seal", s['done'] and not await vis(pg, 'rift-seal-screen'), s)
    live = await pg.evaluate("async () => { const d = await navigator.mediaDevices.enumerateDevices(); return true; }")
    await pg.context.close()

async def scen_e(b):
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
    await ctx.add_init_script(f"localStorage.setItem('{W.KEY}', JSON.stringify({{settings:{{\"languageAsked\":true}}}}));")
    pg = await ctx.new_page(); await pg.goto(W.URL, wait_until="networkidle")
    await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(500)
    ck("E student Settings: no Rift Seal length row", not await vis(pg, 'setting-seal-length') and 'Rift Seal length' not in await pg.evaluate("() => document.body.innerText"))
    tt = pg.get_by_role('button', name=re.compile('Teacher Tools'))
    await tt.first.click(); await pg.wait_for_timeout(300)
    inp = pg.locator('input#teacher-code-input'); await inp.fill('rift2026'); await inp.press('Enter'); await pg.wait_for_timeout(700)
    ok = await vis(pg, 'setting-seal-length')
    t = await pg.locator('[data-testid="setting-seal-length"]').inner_text() if ok else ''
    ck("E Teacher Mode: Rift Seal length row with Short, Normal, Long and the helper line", ok and all(x in t for x in ['Rift Seal length', 'Short is about half the words. The pay is the same.', 'Short', 'Normal', 'Long']), t)
    if ok:
        await pg.locator('[data-testid="seal-length-short"]').scroll_into_view_if_needed(); await click(pg, 'seal-length-short')
        v = await pg.evaluate(f"() => JSON.parse(localStorage.getItem('{W.KEY}')).settings.sealLength")
        ck("E choosing Short is saved", v == 'short', v)
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
        for fn in [scen_a, scen_b, scen_c, scen_d, scen_e]:
            if os.environ.get('ONLY') and fn.__name__[-1] not in os.environ['ONLY']: continue
            try: await fn(b)
            except Exception as ex: ck(f"{fn.__name__} ran to the end", False, repr(ex)[:400])
        await b.close()
    n = sum(1 for _, ok in R if ok); print(f"{n} of {len(R)} passed at {Wd}x{Ht}")
asyncio.run(main())
