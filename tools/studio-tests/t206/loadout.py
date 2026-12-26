import asyncio, sys, json
sys.path.insert(0, '/home/user/rift-runners/tools/studio-tests')
from playwright.async_api import async_playwright
import w3l2_open as W
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for Wd, Ht in ((1366, 768), (1093, 614), (1366, 650), (1093, 500)):
            pg = await W.open_level(b, Wd, Ht, world=8, level=1, diff='Normal'); await pg.wait_for_timeout(700)
            await pg.locator('button', has_text='Loadout').first.click(); await pg.wait_for_timeout(500)
            r = await pg.evaluate("""() => { const m = [...document.querySelectorAll('div')].find(d => /Pick a Defender to Place/.test(d.innerText) && d.className.includes('overflow-y-auto')); if (!m) return null; const q = m.getBoundingClientRect();
              const heads = [...m.querySelectorAll('h3,h4,[data-testid^="loadout-group"]')].map(h => [h.innerText.replace(/\\s+/g, ' ').slice(0, 40), parseFloat(getComputedStyle(h).fontSize), getComputedStyle(h).fontFamily.split(',')[0]]);
              return { box: [Math.round(q.left), Math.round(q.top), Math.round(q.right), Math.round(q.bottom)], vw: innerWidth, vh: innerHeight, scrolls: m.scrollHeight > m.clientHeight, heads, cards: m.querySelectorAll('button').length, title: (m.innerText.match(/Loadout \\(\\d+ Ready\\)/i) || [''])[0], sx: document.documentElement.scrollWidth > innerWidth }; }""")
            print(Wd, Ht, json.dumps(r)[:700]); await pg.screenshot(path=f'/home/claude/tests/t206/loadout_{Wd}x{Ht}.png')
            if (Wd, Ht) == (1366, 768):
                before = await pg.evaluate("() => window.__eng.buildSel")
                await pg.evaluate("() => { const m = [...document.querySelectorAll('div')].find(d => d.className.includes && d.className.includes('overflow-y-auto') && /Pick a Defender/.test(d.innerText)); [...m.querySelectorAll('button')].find(x => /Tesla Spire/.test(x.innerText)).click(); }"); await pg.wait_for_timeout(400)
                print('picked:', before, '->', await pg.evaluate("() => window.__eng.buildSel"), 'window closed:', await pg.locator('text=Pick a Defender to Place').count() == 0, 'on bar:', await pg.locator('button', has_text='Tesla Spire').count())
            print('errs', [e for e in pg._errs if 'Failed to load' not in e][:3]); await pg.context.close()
        pg = await W.open_level(b, 1366, 768, world=1, level=1, diff='Normal'); await pg.wait_for_timeout(500); print('W1-L1 Loadout buttons:', await pg.locator('button', has_text='Loadout').count())
        await b.close()
asyncio.run(main())
