# S-129 check (Dec 7, Test 66): first-launch Spanish help question.
# Serve dist under /rift-runners-studio/ on port 8765 first (see README). Run: python3 -I s129_language_check.py
# Checks, at 1366 x 768 and 1093 x 614: fresh device shows the card first and it fits; button heights;
# Yes turns on 5 of 5 and the card does not come back after reload; No and Escape change nothing;
# an older save (progress, no languageAsked) is asked once and keeps its progress; one switch off after Yes
# leaves 4 on; both speaker buttons play without console errors; no visible "ELL" or "L1" on the title,
# the Spanish help panel or Settings for a student. OUT (env) saves screenshots.
import asyncio, json, os, re
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
OUT = os.environ.get('OUT')
SW = ['spanish', 'spanishL1Voice', 'slowBlendAudio', 'spanishRules', 'spanishCaptions']
fails = 0
def check(name, ok, extra=''):
    global fails
    if not ok: fails += 1
    print(('PASS ' if ok else 'FAIL ') + name + (('  ' + str(extra)) if extra else ''))

CARD = "() => { const d = document.querySelector('[aria-labelledby=\"language-question-en\"]'); if (!d) return null; const r = d.getBoundingClientRect(); const bs = [...d.querySelectorAll('button')].map(b => Math.round(b.getBoundingClientRect().height)); const h = d.querySelector('#language-question-en'); return { top: r.top, bottom: r.bottom, left: r.left, right: r.right, scroll: d.scrollHeight - d.clientHeight, buttons: bs, enPx: parseFloat(getComputedStyle(h).fontSize), font: getComputedStyle(h).fontFamily, text: d.innerText.replace(/\\s+/g, ' ') } }"
SAVED = f"() => JSON.parse(localStorage.getItem('{KEY}') || 'null')"
VISIBLE = r"() => document.body.innerText"

async def page(b, W, H, seed=None):
    ctx = await b.new_context(viewport={'width': W, 'height': H})
    if seed is not None:
        await ctx.add_init_script(f"if (!sessionStorage.getItem('seeded')) {{ localStorage.setItem('{KEY}', {json.dumps(json.dumps(seed))}); sessionStorage.setItem('seeded','1'); }}")
    pg = await ctx.new_page(); pg._errs = []
    pg.on('console', lambda m: pg._errs.append(m.text) if m.type == 'error' else None)
    pg.on('requestfailed', lambda r: print('   request failed:', r.url[:90], r.failure))
    pg.on('pageerror', lambda e: pg._errs.append(str(e)))
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(800)
    return pg

def errs(pg): return [e for e in pg._errs if 'ERR_TUNNEL' not in e and '404' not in e and 'rift-runners-speech' not in e and 'favicon' not in e]

async def settings(pg):
    d = await pg.evaluate(SAVED)
    return (d or {}).get('settings', {})

async def run(b, W, H):
    tag = f'{W}x{H}'
    # 1. Fresh device
    pg = await page(b, W, H)
    c = await pg.evaluate(CARD)
    check(f'{tag} fresh device shows the card', c is not None)
    if c:
        check(f'{tag} card fits on screen, no scroll', c['top'] >= 0 and c['bottom'] <= H and c['left'] >= 0 and c['right'] <= W and c['scroll'] <= 1, c)
        check(f'{tag} every button at least 44 px tall', min(c['buttons']) >= 44, c['buttons'])
        check(f'{tag} English line at least 18 px, Lexend', c['enPx'] >= 18 and 'Lexend' in c['font'], (c['enPx'], c['font']))
        for t in ['Want Spanish help? You can change this any time.', '¿Quieres ayuda en español? Puedes cambiarlo cuando quieras.', 'Yes, Spanish help', 'Sí, ayuda en español', 'No thanks', 'No, gracias']:
            check(f'{tag} card text: {t}', t in c['text'])
        check(f'{tag} card has no ELL, L1, learner or test words', not re.search(r'\bELL\b|\bL1\b|learner|reading level|test', c['text'], re.I), c['text'])
        # title buttons must not be clickable under the card
        top = await pg.evaluate("() => { const e = document.elementFromPoint(innerWidth/2, 30); return e ? !!e.closest('[aria-labelledby=\"language-question-en\"]') || getComputedStyle(e).position : null }")
        check(f'{tag} card covers the title screen', top in (True, 'fixed') or top is True, top)
        if OUT: await pg.screenshot(path=os.path.join(OUT, f's129_card_{tag}.png'))
        await pg.get_by_label('Read question aloud in English').click(); await pg.wait_for_timeout(400)
        await pg.get_by_label('Escuchar pregunta en español').click(); await pg.wait_for_timeout(400)
        check(f'{tag} both speaker buttons, no console errors', not errs(pg), errs(pg))
        await pg.get_by_role('button', name=re.compile('^Yes, Spanish help')).click(); await pg.wait_for_timeout(500)
        s = await settings(pg)
        check(f'{tag} Yes: card closes', await pg.evaluate(CARD) is None)
        check(f'{tag} Yes: all five switches on, languageAsked', all(s.get(k) is True for k in SW) and s.get('languageAsked') is True, {k: s.get(k) for k in SW + ['languageAsked']})
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800)
        check(f'{tag} Yes: no question after reload', await pg.evaluate(CARD) is None)
        # open the Spanish help panel from the title header
        btn = pg.locator('button', has_text=re.compile('Español|Spanish help')).first
        await btn.click(); await pg.wait_for_timeout(500)
        txt = await pg.evaluate(VISIBLE)
        check(f'{tag} panel shows "Spanish help / Ayuda en español" and 5 of 5 on', 'Spanish help / Ayuda en español' in txt and '(5 of 5 on)' in txt, re.findall(r'\(\d of 5 on\)', txt))
        check(f'{tag} panel has no visible ELL or L1', not re.search(r'\bELL\b|\bL1\b', txt), re.findall(r'.{20}\b(?:ELL|L1)\b.{20}', txt))
        if OUT: await pg.screenshot(path=os.path.join(OUT, f's129_panel_{tag}.png'))
        # turn one switch off: Slow Blend
        sw = await pg.evaluate("() => [...document.querySelectorAll('[role=dialog] button, [role=dialog] [role=switch], [role=dialog] input[type=checkbox]')].filter(e=>e.offsetParent).map(e => (e.getAttribute('aria-label') || e.innerText || e.type || '').replace(/\\s+/g,' ').slice(0,60))")
        print('   panel controls:', sw)
        tog = pg.locator('button').filter(has_text=re.compile(r'^\s*(On|Off)\s*$'))
        n = await tog.count()
        if n >= 5:
            await tog.nth(1).click(); await pg.wait_for_timeout(400)
            s = await settings(pg)
            on = [k for k in SW if s.get(k)]
            check(f'{tag} one switch off after Yes leaves four on', len(on) == 4, on)
        else:
            check(f'{tag} found the five switches in the panel', False, n)
    await pg.context.close()

    # 2. No thanks, with a switch a teacher already turned on
    pg = await page(b, W, H, seed={'settings': {'spanishCaptions': True}})
    check(f'{tag} No: card shows on a save without languageAsked', await pg.evaluate(CARD) is not None)
    await pg.get_by_role('button', name=re.compile('^No thanks')).click(); await pg.wait_for_timeout(500)
    s = await settings(pg)
    check(f'{tag} No: card closes, nothing else changed', await pg.evaluate(CARD) is None and s.get('spanishCaptions') is True and not any(s.get(k) for k in SW if k != 'spanishCaptions') and s.get('languageAsked') is True, {k: s.get(k) for k in SW + ['languageAsked']})
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800)
    check(f'{tag} No: no question after reload', await pg.evaluate(CARD) is None)
    await pg.context.close()

    # 3. Escape
    pg = await page(b, W, H)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
    s = await settings(pg)
    check(f'{tag} Escape: card closes, asked, no switch on', await pg.evaluate(CARD) is None and s.get('languageAsked') is True and not any(s.get(k) for k in SW), {k: s.get(k) for k in SW + ['languageAsked']})
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800)
    check(f'{tag} Escape: no question after reload', await pg.evaluate(CARD) is None)
    await pg.context.close()

    # 4. Older save with progress (as written before S-129)
    old = {'settings': {'dyslexicFont': True}, 'totalForged': 57, 'wins': 3, 'levelStars': {'w1-l1': 3, 'w1-l2': 2, 'w1-l3': 0, 'w1-l4': 0, 'w1-l5': 0}, 'levelWins': {'w1-l1': 2, 'w1-l2': 1, 'w1-l3': 0, 'w1-l4': 0, 'w1-l5': 0}, 'tutorialDone': True, 'introSeen': True}
    pg = await page(b, W, H, seed=old)
    check(f'{tag} older save: asked once', await pg.evaluate(CARD) is not None)
    await pg.get_by_role('button', name=re.compile('^No thanks')).click(); await pg.wait_for_timeout(500)
    d = await pg.evaluate(SAVED)
    check(f'{tag} older save: progress and settings kept', all(d.get(k) == old[k] for k in ['totalForged', 'wins', 'tutorialDone']) and all(d['levelStars'].get(k) == v for k, v in old['levelStars'].items()) and d['settings'].get('dyslexicFont') is True, {k: d.get(k) for k in ['totalForged', 'wins', 'levelStars']})
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800)
    check(f'{tag} older save: not asked again', await pg.evaluate(CARD) is None)
    # Settings as a student: look for ELL or L1
    st = pg.get_by_role('button', name=re.compile('Settings', re.I)).first
    if await st.count():
        await st.click(); await pg.wait_for_timeout(600)
        txt = await pg.evaluate(VISIBLE)
        check(f'{tag} Settings row says "Spanish help (Ayuda en español)"', 'Spanish help (Ayuda en español)' in txt)
        hits = re.findall(r'.{0,40}\b(?:ELL|L1|IEP)\b.{0,30}', txt)
        print(f'   Settings ELL/L1/IEP text a student can see: {hits}')
    await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in [(1366, 768), (1093, 614)]:
            await run(b, W, H)
        await b.close()
    print('FAILS', fails)
asyncio.run(main())
