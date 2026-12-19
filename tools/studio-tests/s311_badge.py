"""S-311 check: Hangar Nine (W6-L2) Rift Anchor badge, plus Skyport Docks, Charger Ridge and an older level, at
1366 x 768 and 1093 x 614. Usage: python3 s311_badge.py PORT TAG. Screenshots to /home/claude/tests/shots/s311_*.
Check by eye: the badge shows in full above the crystal on w5-l4, w6-l1 and w6-l2, and below it on the older level."""
import asyncio, sys, os
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
PORT, TAG = sys.argv[1], sys.argv[2]
W.URL = f"http://localhost:{PORT}/rift-runners-studio/"
os.makedirs('/home/claude/tests/shots', exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for (Wd, Ht) in [(1366, 768), (1093, 614)]:
            for (w, l, n) in [(6, 2, 'hangar'), (6, 1, 'skyport'), (5, 4, 'charger'), (4, 1, 'older')]:
                pg = await W.open_level(b, Wd, Ht, w, l, 'Normal', extra_settings={"seenKillCapTip": True})
                await pg.wait_for_timeout(1500)
                await pg.screenshot(path=f'/home/claude/tests/shots/s311_{TAG}_{n}_{Wd}.png')
                errs = [e for e in pg._errs if 'Failed to load' not in e and 'speech' not in e.lower() and 'worker' not in e.lower()]
                print(TAG, n, Wd, 'errors', errs[:2])
                await pg.context.close()
        await b.close()
asyncio.run(main())
