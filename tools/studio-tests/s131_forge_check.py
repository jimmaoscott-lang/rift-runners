"""S-131 check: the Forge score readout shows only in Teacher Mode, and the Forge button shows +18 while a
first-try tap check is open. Serve the built Studio on port 8765. Run: python3 -I s131_forge_check.py
Uses the same saved ship-said-chip Azure reply as s128 and s130, in W2-L1 with the Spanish voice fit on."""
import asyncio, json, re, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's130_teacher_note.py')).read()
exec(src[src.index('HERE ='):src.index('async def run(')])  # BODY, ck, SWAP, WORD, CHOICES
from playwright.async_api import async_playwright
from w3l2_open import open_level

READOUT = "()=>[...document.querySelectorAll('div')].some(e=>e.offsetParent && /azure:|Heard \"/.test(e.innerText) && e.children.length===0)"
FORGE_AMT = "()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && /^Forge/.test(e.innerText.trim())); return b ? (b.innerText.match(/\\+(\\d+)/)||[])[1] : null}"

async def run(b, W, H, teacher):
    tag = f'{W}x{H} {"teacher" if teacher else "student"}'
    async def route(r):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(BODY))
        else: await r.continue_()
    orig = b.new_context
    async def nc(**kw):
        ctx = await orig(**kw); await ctx.route(re.compile(r'.*rift-runners-speech.*'), route); return ctx
    b.new_context = nc
    try:
        pg = await open_level(b, W, H, 2, 1, 'Normal', extra_settings={'spanishL1Voice': True, 'speakFirst': 1})
    finally:
        b.new_context = orig
    await pg.wait_for_timeout(1500)
    if teacher:
        await pg.get_by_role('button', name='Open Settings', exact=True).first.click(); await pg.wait_for_timeout(600)
        tt = pg.get_by_role('button', name=re.compile('Teacher Tools'))
        if await tt.count(): await tt.first.click()
        inp = pg.locator('input#teacher-code-input'); await inp.fill('rift2026'); await inp.press('Enter'); await pg.wait_for_timeout(600)
        ck(f'{tag} Teacher Mode on', 'Teacher Mode on' in await pg.inner_text('body'))
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        l = pg.get_by_role('button', name='Done', exact=True)
        if await l.count():
            try: await l.first.click(timeout=800)
            except Exception: pass
        await pg.wait_for_timeout(500)
    for _ in range(8):
        await pg.evaluate(SWAP, 'ship'); await pg.wait_for_timeout(600)
        if await pg.evaluate(WORD) == 'ship': break
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click()
    ch = None
    for _ in range(30):
        await pg.wait_for_timeout(300); ch = await pg.evaluate(CHOICES)
        if ch and len(ch) == 2: break
    ck(f'{tag} tap check open', bool(ch) and len(ch) == 2, ch)
    shown = await pg.evaluate(READOUT)
    ck(f'{tag} score readout {"shown" if teacher else "hidden"}', shown == teacher, shown)
    amt = await pg.evaluate(FORGE_AMT)
    ck(f'{tag} Forge button +18 during first-try tap check', amt == '18', amt)
    if not teacher and ch:
        wrong = [i for i, x in enumerate(ch) if x != 'ship'][0]
        await pg.locator(f'button[aria-label="Sound {wrong+1}"]').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(900)
        for name in ['Got it', 'Close', 'Close rule card']:
            l = pg.get_by_role('button', name=name, exact=True)
            if await l.count() and await l.first.is_visible():
                try: await l.first.click(timeout=800)
                except Exception: pass
        await pg.wait_for_timeout(400)
        amt2 = await pg.evaluate(FORGE_AMT)
        ck(f'{tag} after a wrong tap the button shows the help amount (4)', amt2 == '4', amt2)
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f's131_{W}_{int(teacher)}.png'))
    await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for W, H in [(1366, 768), (1093, 614)]:
            for teacher in (False, True): await run(b, W, H, teacher)
        await b.close()
    print(f"{sum(RES.values())} of {len(RES)} checks pass")
asyncio.run(main())
