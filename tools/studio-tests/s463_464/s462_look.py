"""S-462 in headless Chrome: the hear hint on the scout report and the Hear button on the question, at one window size.
Usage: python3 s462_look.py W H   (PYTHONPATH=tools/studio-tests/pyshim)"""
import asyncio, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from playwright.async_api import async_playwright
import w3l2_open as W
INIT = "window.__s = []; const st = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function () { window.__s.push(performance.now()); return st.apply(this, arguments); };"
async def main():
    Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); n = [0, 0]
    def ck(name, ok, extra=''): n[0] += 1; n[1] += bool(ok); print(('PASS ' if ok else 'FAIL ') + name, extra)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        pg = await W.open_level(b, Wd, Ht, world=8, level=1, diff='Normal', init_script=INIT); await pg.wait_for_timeout(600)
        await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(1200)
        card = pg.locator('[data-testid="scout-report-card"]'); hint = pg.locator('[data-testid="scout-report-tap-hint"]')
        st = await hint.evaluate("e => { const c = getComputedStyle(e), r = e.getBoundingClientRect(); return [parseFloat(c.fontSize), +c.fontWeight, r.bottom <= innerHeight && r.top >= 0, !!e.querySelector('svg'), e.innerText]; }")
        ck('report hint: 14 px or more, bold, icon, on screen', st[0] >= 14 and st[1] >= 700 and st[2] and st[3] and 'Tap any word to hear it.' in st[4], st)
        await pg.screenshot(path=f'/home/claude/tests/s463/shots/s462_report_{Wd}x{Ht}.png')
        await pg.locator('[data-testid="scout-report-ready"]').click(); await pg.wait_for_timeout(700)
        keep = pg.locator('[data-testid="scout-report-%s"]' % os.environ.get('PICK', 'keep'))
        if await keep.count(): await keep.click(); await pg.wait_for_timeout(700)
        q = pg.locator('[data-testid="scout-report-question"]'); ck('the question shows', await q.count() == 1)
        hb = card.get_by_role('button', name='Hear the question'); ck('a Hear the question button', await hb.count() == 1)
        txt = await card.inner_text(); ck('hint under the question', 'Tap any word to hear it.' in txt)
        fit = await pg.evaluate("() => { const c = document.querySelector('[data-testid=scout-report-card]').getBoundingClientRect(); return [document.documentElement.scrollHeight <= innerHeight + 1, document.documentElement.scrollWidth <= innerWidth + 1, c.bottom <= innerHeight + 1, c.top >= -1]; }"); ck('no page scroll, card on screen', all(fit), fit)
        await pg.evaluate("() => { window.__s.length = 0; }"); await hb.click(); await pg.wait_for_timeout(2500); k = await pg.evaluate("() => window.__s.length"); ck('Hear reads the question', k >= 2, k)
        stop = card.get_by_role('button', name=__import__('re').compile('Stop|Hear the question')); await stop.first.click(); await pg.wait_for_timeout(1200); k1 = await pg.evaluate("() => window.__s.length"); await pg.wait_for_timeout(1500); k2 = await pg.evaluate("() => window.__s.length"); ck('a second press stops it', k2 == k1, [k1, k2])
        await pg.screenshot(path=f'/home/claude/tests/s463/shots/s462_question_{Wd}x{Ht}.png')
        ck('console clean', not pg._errs, pg._errs[:3]); print(f'{n[1]} of {n[0]} pass'); await b.close()
asyncio.run(main())
