"""Test 40: S-62 (Loadout and Intel on screen) and S-63 (battlefield labels inside the map)."""
import asyncio, sys
sys.path.insert(0, '/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright

BAR = r"""()=>{const f=document.querySelector('footer');const vw=innerWidth;
 const btns=[...f.querySelectorAll('button')].filter(b=>b.offsetParent);
 const out=[];for(const b of btns){const r=b.getBoundingClientRect();const t=b.innerText.replace(/\s+/g,' ').trim().slice(0,22);
  out.push({t,l:Math.round(r.left),r:Math.round(r.right),vis:r.left>=0&&r.right<=vw})}
 const bar=f.querySelector('[data-tut=defender-bar]');
 return {vw,barScroll:bar?[bar.scrollWidth,bar.clientWidth]:null,btns:out}}"""

PILL = r"""()=>{const e=window.__eng;const a=e.screenToWorld(0,0).x,b=e.screenToWorld(e.viewW,0).x;
 const forge=[...document.querySelectorAll('aside,section,div')].find(d=>/RUNE FORGE/.test(d.innerText||'')&&d.getBoundingClientRect().width<600&&d.getBoundingClientRect().height>200);
 const fr=forge?forge.getBoundingClientRect():null;
 const cv=document.querySelector('canvas').getBoundingClientRect();
 return {worldLeft:a,worldRight:b,canvas:[Math.round(cv.left),Math.round(cv.right)],forgeLeft:fr?Math.round(fr.left):null}}"""

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        print("== S-62 bottom bar")
        for es in [None, {"spanishCaptions": True}]:
            for W, H in [(1093, 614), (1366, 768)]:
                pg = await open_level(b, W, H, 3, 2, extra_settings=es)
                await pg.wait_for_timeout(2500)
                r = await pg.evaluate(BAR)
                off = [x['t'] for x in r['btns'] if not x['vis']]
                names = [x['t'] for x in r['btns']]
                lo = [x for x in r['btns'] if 'Loadout' in x['t'] or 'Intel' in x['t']]
                print(W, 'spanish' if es else 'english', 'bar scroll', r['barScroll'], 'off screen:', off)
                print('   loadout/intel:', lo)
                await pg.screenshot(path=f"/home/claude/tests/shots/t40_bar_{W}_{'es' if es else 'en'}.png")
                if pg._errs: print('   errors', pg._errs[:3])
                await pg.context.close()
        print("== S-63 labels")
        for lv in [(2, 3), (2, 4), (2, 5), (3, 1), (3, 2)]:
            for W, H in [(1093, 614), (1366, 768)]:
                pg = await open_level(b, W, H, lv[0], lv[1])
                await pg.wait_for_timeout(2500)
                r = await pg.evaluate(PILL)
                print(lv, W, r)
                await pg.screenshot(path=f"/home/claude/tests/shots/t40_w{lv[0]}l{lv[1]}_{W}.png")
                if pg._errs: print('   errors', pg._errs[:3])
                await pg.context.close()
        await b.close()

asyncio.run(main())
