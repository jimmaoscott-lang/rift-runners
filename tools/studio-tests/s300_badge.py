import asyncio, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for (Wd, Ht) in [(1366, 768), (1093, 614)]:
            for (w, l, n) in [(6, 1, 'skyport'), (5, 4, 'charger'), (4, 1, 'older')]:
                pg = await W.open_level(b, Wd, Ht, w, l, 'Normal', extra_settings={"seenKillCapTip": True})
                await pg.wait_for_timeout(1500)
                await pg.screenshot(path=f'/home/claude/tests/shots/s300_{n}_{Wd}.png')
                print(n, Wd, 'errors', [e for e in pg._errs if 'Failed to load' not in e][:2])
                await pg.context.close()
        await b.close()
asyncio.run(main())
