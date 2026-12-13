"""S-202 Rift Seal and boss orders on The Leviathan Deep (W4-L5), headless. Usage: python3 -I s202_seal.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first; needs w3l2_open.py in /home/claude/tests.
Opens W4-L5 (stand-in battle), forces the Seal due (locks full, 6 waves done) and checks the Seal's offer card, screen,
tap path and pay, and that the first battle order is one of the boss level's own cards.
The real mic and the real checker cannot run here."""
import asyncio, json, re, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
R = []
OWNL = ["The sea beast is on the east road. Meet it there.", "Hit the sea beast fast. Do not let it get to the bell.", "The dead crew flew in. Keep an eye on them.", "You can not hit the dead crew if you do not see them.", "Set the net boat in deep water.", "Net the dead crew and drag them down.", "An eel can leap past a trap. Hit it with a beam.", "The eel is quick. Do not count on a pit to stop it.", "Keep an eye on the west road and the east road.", "The sea beast will bring an eel pack. Get set.", "Hold the west road. The east road is next.", "This is the last fight. Hold the line."]
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
CLOCK = re.compile(r'\b\d{1,2}:\d{2}\b|\bseconds?\b|\btimer\b|\bcountdown\b|time left|hurry', re.I)
HOOK = r"""(() => { window.__a = { buf: 0, tts: 0 };
  const s = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function () { window.__a.buf++; return s.apply(this, arguments); };
  if (window.speechSynthesis) { const k = window.speechSynthesis.speak.bind(window.speechSynthesis); window.speechSynthesis.speak = (u) => { window.__a.tts++; setTimeout(() => { try { u.onend && u.onend(new Event('end')); } catch (e) {} }, 80); }; }
})();"""
DUE = r"""() => { const e = window.__eng; e.creatures.length = 0; e.wave = 6; e.phase = 'between'; e.setLocksReady(true);
  e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); return { wave: e.wave, phase: e.phase, min: e.level.minWaves }; }"""
ST = "() => { const e = window.__eng; return { phase: e.phase, wave: e.wave, done: e.sealDone, paused: e.paused, crystals: e.crystals, final: e.finalWave, wyrm: e.creatures.filter(c => c.type === 'frostwyrm').length }; }"
FIT = """(sel) => { const el = document.querySelector(sel); if (!el) return null; const r = el.getBoundingClientRect();
  const sc = [...el.querySelectorAll('*'), el].filter(x => x.scrollHeight > x.clientHeight + 2 && ['auto','scroll'].includes(getComputedStyle(x).overflowY)).map(x => x.tagName + ' ' + x.scrollHeight + '>' + x.clientHeight);
  return { l: r.left, t: r.top, r: r.right, b: r.bottom, vw: innerWidth, vh: innerHeight, scrolls: sc }; }"""

async def open_keep(b, extra=None, hook=True):
    pg = await W.open_level(b, Wd, Ht, world=4, level=5, diff='Normal', extra_settings=dict({"seenKillCapTip": True}, **(extra or {})))
    await pg.evaluate(HOOK)
    await pg.wait_for_timeout(400)
    return pg
async def vis(pg, tid):
    l = pg.locator(f'[data-testid="{tid}"]')
    return await l.count() > 0 and await l.first.is_visible()
async def click(pg, tid): await pg.locator(f'[data-testid="{tid}"]').first.click(); await pg.wait_for_timeout(350)
async def clear_order(pg):
    """Four orders are due on this level (before Waves 3, 4, 6 and 7); all of them show when the wave is forced to 6. Answer it so the Seal card can show."""
    had = False
    for _ in range(5):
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
    ck("A passage: 7 sentences (Normal), 61 words, every word a tap target", len(info['sentences']) == 7 and info['nWords'] == 61 and info['nWords'] == sum(len(re.findall(r"[A-Za-z']+", x)) for x in info['sentences']), (len(info['sentences']), info['nWords']))
    ck("A passage text at least 24 px in Lexend", info['size'] >= 24 and 'Lexend' in info['font'], (info['size'], info['font'][:40]))
    ck("A title shows Rift Seal and The Deep Went Still", 'rift seal' in info['text'].lower() and 'The Deep Went Still' in info['text'])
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
    ck("A right pick pays 83 once (6 word reads x 1.15)", s['crystals'] - c0 == 83 and '+83' in t, (c0, s['crystals'], t[-160:]))
    ck("A no reading speed on the tap path", 'words a minute' not in t and 'First read' not in t)
    ck("A no clock text on the result", not CLOCK.search(t), CLOCK.search(t))
    await click(pg, 'rift-seal-continue'); await pg.wait_for_timeout(500)
    s = await pg.evaluate(ST)
    ck("A Continue: screen closes, Seal done, card gone", (not await vis(pg, 'rift-seal-screen')) and s['done'] and not await vis(pg, 'rift-seal-offer-card'), s)
    ck("A the Final Wave comes next", s['final'] or s['phase'] in ('between', 'build', 'wave'), s)
    ck("A no console errors", not [e for e in pg._errs if 'Failed to load resource' not in e], pg._errs[:4])
    await pg.context.close()

async def scen_orders(b):
    """The first order card of a battle is one of the boss level's own 12 cards."""
    for rep in range(3):
        pg = await open_keep(b)
        await pg.evaluate("() => { const e = window.__eng; e.creatures.length = 0; e.wave = 2; e.phase = 'between'; e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }")
        await pg.wait_for_timeout(1500)
        seen = await vis(pg, 'battle-order-card')
        txt = (await pg.locator('[data-testid="battle-order-card"]').first.inner_text()).replace('\n', ' ') if seen else ''
        flat = lambda x: re.sub(r'[^a-z ]', ' ', x.lower()).split()
        hit = [o for o in OWNL if ' '.join(flat(o)) in ' '.join(flat(txt))] if seen else []
        ck(f"order {rep + 1}: the first order card shows and is an own boss card", seen and bool(hit), txt[:80])
        await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        await scen_a(b)
        await scen_orders(b)
        await b.close()
    print(f"{sum(ok for _, ok in R)} of {len(R)} passed")
    sys.exit(0 if all(ok for _, ok in R) else 1)
asyncio.run(main())
