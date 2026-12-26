"""S-464 in headless Chrome: Hear on a Rift Edge scout report while clip downloads fail. Usage: python3 s464_hear.py W H EVERY
EVERY: fail one clip download in this many (4: one in four; 2: every other; 1: all of them, to hear the backup voice). The failing starts before the page loads, so the preload is hit too.
PYTHONPATH=tools/studio-tests/pyshim"""
import asyncio, sys, json, os
sys.path.insert(0, '/home/user/rift-runners/tools/studio-tests')
from playwright.async_api import async_playwright
import w3l2_open as W
INIT = """
window.__a = []; const t0 = performance.now(); const T = () => Math.round(performance.now() - t0);
const st = AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start = function (w, o, d) { window.__a.push(['src', T(), +(d || 0).toFixed(2), +(this.buffer ? this.buffer.duration : 0).toFixed(2)]); return st.apply(this, arguments); };
if (window.speechSynthesis) { const sp = speechSynthesis.speak.bind(speechSynthesis); speechSynthesis.speak = (u) => { window.__a.push(['tts', T(), u.text]); return sp(u); }; }
const f = window.fetch; window.fetch = function (u, o) { const s = String(u && u.url || u); if (/audio|tts|speak/.test(s)) { const r = o && o.headers && (o.headers.Range || ''); const t = T(); return f.apply(this, arguments).then(x => { window.__a.push(['fetch', t, T(), s.split('/').slice(-3).join('/'), r, x.status]); return x; }); } return f.apply(this, arguments); };
window.__T = T;
"""
async def main():
    Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        n = {'i': 0, 'ab': 0}; EVERY = int(sys.argv[3])
        async def h(route):
            r = route.request.headers.get('range', '')
            if r and not r.startswith('bytes=0-'):
                n['i'] += 1
                if n['i'] % EVERY == 0:
                    n['ab'] += 1; await route.abort(); return
            await route.continue_()
        async def bg(ctx): await ctx.route('**/sprite.mp3', h)
        pg = await W.open_level(b, Wd, Ht, world=8, level=1, diff='Normal', init_script=INIT, before_goto=bg); await pg.wait_for_timeout(600)
        await pg.evaluate("(w) => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = w; e.phase = 'between'; }", 1); await pg.wait_for_timeout(900)
        card = pg.locator('[data-testid="scout-report-card"]'); print('card', await card.count())
        await pg.evaluate("() => { window.__a.length = 0; window.__mark = window.__T(); }")
        await pg.wait_for_timeout(2500)
        words = await card.evaluate("c => [...c.querySelectorAll('button')].filter(b => b.className.includes('font-reading') || b.closest('.font-reading')).length")
        await card.get_by_role('button', name='Hear report').click()
        for _ in range(80):
            await pg.wait_for_timeout(1000)
            if await card.get_by_role('button', name='Hear report').count(): break
        a = await pg.evaluate("() => window.__a.filter(x => x[0] === 'src').length")
        print('word buttons', words, 'clip fetches', n['i'], 'failed on purpose', n['ab'], 'clips played', a, 'tts', await pg.evaluate("() => window.__a.filter(x => x[0] === 'tts').length"))
        heard = a + await pg.evaluate("() => window.__a.filter(x => x[0] === 'tts').length")
        print('PASS every word was heard' if heard >= 38 else f'FAIL {heard} of 38 heard')
        print('errs', [e for e in pg._errs if 'Failed to load' not in e][:4])
        await b.close()
asyncio.run(main())
