# S-196 browser check: Easy lock counters. Mistveil Gorge (9 of 10) reads x/8 on Easy and x/9 on Normal;
# The Furnace Core (6 of 7) reads x/6 on Easy and Normal. 1366x768 and 1093x614, Tap only, no console errors.
# Serve the built Studio on port 8765. Run: python3 -I s196_play.py
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from w3l2_open import open_level
R = []
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('  ' + str(d)[:200] if d else ''))
LOCKS = "()=>[...document.body.innerText.matchAll(/(\\d+)\\/(\\d+)/g)].map(m=>m[0]).filter(x=>!/\\/(15|20|25|40)$/.test(x))"
CASES = [(3, 4, 'Easy', 8), (3, 4, 'Normal', 9), (2, 5, 'Easy', 6), (2, 5, 'Normal', 6)]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in [(1366, 768), (1093, 614)]:
            for wo, lv, diff, need in CASES:
                pg = await open_level(b, W, H, wo, lv, diff, extra_settings={'tapOnlyMode': True})
                await pg.wait_for_timeout(1200)
                locks = await pg.evaluate(LOCKS); lid = await pg.evaluate("()=>window.__eng.level.id")
                ck(f'{W}x{H} {lid} {diff} counters x/{need}', locks and all(x.endswith('/' + str(need)) for x in locks), locks)
                errs = [e for e in pg._errs if 'workers.dev' not in e and 'ERR_' not in e and '403' not in e and '404' not in e]
                ck(f'{W}x{H} {lid} {diff} no console errors', not errs, errs[:3])
                await pg.context.close()
        await b.close()
    print(f'{sum(R)} of {len(R)} checks pass')
asyncio.run(main())
