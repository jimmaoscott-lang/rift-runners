"""S-132 check: neutral miss wording and the Spanish line under the Forge feedback.
Serve the built Studio on port 8765. Run: python3 -I s132_forge_spanish.py
Uses the saved ship-said-chip Azure reply (s130) in W2-L1, at 1366 x 768 and 1093 x 614.
A: Spanish captions on, voice fit off: first spoken miss and second spoken miss each show their Spanish line.
B: Spanish captions off: same miss, English only.
C: Spanish captions on, voice fit on: the sound check line shows its Spanish line.
Also checks that SAY IT and Forge stay on screen with the Spanish line showing."""
import asyncio, json, re, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's130_teacher_note.py')).read()
exec(src[src.index('HERE ='):src.index('async def run(')])  # BODY, ck, SWAP, WORD, CHOICES, RES
from playwright.async_api import async_playwright
from w3l2_open import open_level

FEED = """()=>{const es=[...document.querySelectorAll('div[lang="es"]')].filter(e=>e.offsetParent);
 const box=es.length?es[0].parentElement:null;
 const all=[...document.querySelectorAll('div')].filter(e=>e.offsetParent && e.children.length===0 && /^(The mic|Listen to|Here it is|Look at|Let's|Read the word)/.test(e.innerText.trim()));
 return {en: all.length?all[0].innerText.trim():null, es: es.map(e=>e.innerText.trim()), esPx: es.length?parseFloat(getComputedStyle(es[0]).fontSize):0};}"""
ONSCREEN = """()=>{const vh=innerHeight; const f=(re)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && re.test(e.innerText.trim())); if(!b) return null; const r=b.getBoundingClientRect(); return r.top>=0 && r.bottom<=vh+1;}; return {say:f(/SAY IT/), forge:f(/^Forge/)};}"""
ES1 = 'El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla.'
ES2 = 'Escucha la palabra. Luego dila o toca Forge.'
ESTC = 'El micrófono no pudo distinguir esos sonidos. Toca el sonido que va con la palabra y luego toca Forge.'

OVERLAY = "()=>[...document.querySelectorAll('div.fixed.inset-0.z-50')].length>0"
async def close_cards(pg):
    for _ in range(40):
        for name in ['Got it', 'Close', 'Close rule card']:
            l = pg.get_by_role('button', name=name, exact=True)
            if await l.count() and await l.first.is_visible() and await l.first.is_enabled():
                try: await l.first.click(timeout=800)
                except Exception: pass
        await pg.wait_for_timeout(500)
        if not await pg.evaluate(OVERLAY): break

LISTENING = "()=>[...document.querySelectorAll('button')].some(e=>e.offsetParent && /SPEAK NOW|OPENING|Opening/.test(e.innerText))"
async def say(pg):
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click()
    await pg.wait_for_timeout(800)
    for _ in range(60):
        if not await pg.evaluate(LISTENING): break
        await pg.wait_for_timeout(300)
    await pg.wait_for_timeout(1200)

async def run(b, W, H, case):
    tag = f'{W}x{H} {case}'
    async def route(r):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(BODY))
        else: await r.continue_()
    orig = b.new_context
    async def nc(**kw):
        ctx = await orig(**kw); await ctx.route(re.compile(r'.*rift-runners-speech.*'), route); return ctx
    b.new_context = nc
    extra = {'speakFirst': 1, 'spanishCaptions': case != 'B', 'spanishL1Voice': case == 'C'}
    try:
        pg = await open_level(b, W, H, 2, 1, 'Normal', extra_settings=extra)
    finally:
        b.new_context = orig
    await pg.wait_for_timeout(1500)
    for _ in range(8):
        await pg.evaluate(SWAP, 'ship'); await pg.wait_for_timeout(600)
        if await pg.evaluate(WORD) == 'ship': break
    await say(pg)
    if case == 'C':
        f = await pg.evaluate(FEED)
        ck(f'{tag} sound check line has its Spanish line', f['es'] == [ESTC], f)
    else:
        await close_cards(pg)
        f = await pg.evaluate(FEED)
        ck(f'{tag} first miss: neutral English line', bool(f['en']) and f['en'].startswith('The mic heard something different. Check the "sh" sound, then read it again.'), f['en'])
        if case == 'A':
            ck(f'{tag} first miss: Spanish line', f['es'] == [ES1], f['es'])
            ck(f'{tag} Spanish line at least 11 px', f['esPx'] >= 11, f['esPx'])
            o = await pg.evaluate(ONSCREEN)
            ck(f'{tag} SAY IT and Forge on screen with the Spanish line', o['say'] and o['forge'], o)
            await close_cards(pg)
            await say(pg)
            await close_cards(pg)
            f = await pg.evaluate(FEED)
            ck(f'{tag} second miss: English then Spanish', f['en'] == 'Listen to the word, then say it or tap Forge.' and f['es'] == [ES2], f)
        else:
            ck(f'{tag} captions off: no Spanish line', f['es'] == [], f['es'])
    errs = [e for e in pg._errs if '404' not in e and 'speech' not in e.lower()]
    ck(f'{tag} no new console errors', not errs, errs)
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f's132_{W}_{case}.png'))
    await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for W, H in [(1366, 768), (1093, 614)]:
            for case in ('A', 'B', 'C'): await run(b, W, H, case)
        await b.close()
    print(f"{sum(RES.values())} of {len(RES)} checks pass")
asyncio.run(main())
