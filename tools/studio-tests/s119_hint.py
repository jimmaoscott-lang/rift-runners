"""S-119 test (Test 63): the Forge try-again hint after a wrong tap says "silent e" for every silent e word, and soft c, soft g and
long vowel hints are unchanged. Made from s104_hint.py.
Serve dist under /rift-runners-studio/ on port 8765 and copy w3l2_open.py to /home/claude/tests first.
Usage: python3 -I s119_hint.py"""
import asyncio, sys, re
sys.path.insert(0, '/home/claude/tests')
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from w3l2_open import *
_src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 's102_soundkeys.py')).read()
exec(_src.split('LEVEL = int')[0].split('from playwright')[1].split('\n', 1)[1])  # SETWORD and CHOICES only
from playwright.async_api import async_playwright

CASES = [(6, 'make', 'silent e'), (6, 'rule', 'silent e'), (6, 'rose', 'silent e'), (6, 'fluze', 'silent e'),
         (1, 'make', 'silent e'), (3, 'cube', 'silent e'), (5, 'ice', 'soft c'), (5, 'page', 'soft g'), (5, 'kind', 'long vowel')]
HINT = r"""() => { const m = (document.body.innerText || '').match(/(Look at|Let's check) the [^\n]*/); return m ? m[0] : null; }"""

async def main():
    bad = 0
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for W, H in [(1366, 768), (1093, 614)]:
            print(f"== {W}x{H}")
            for lvl, w, want in (CASES if W == 1366 else CASES[:2] + CASES[-1:]):
                pg = await open_level(b, W, H, 3, lvl)
                await pg.wait_for_timeout(1200)
                r = await pg.evaluate(SETWORD, w); await pg.wait_for_timeout(500)
                ch = await pg.evaluate(CHOICES) or []
                wrong = [i for i, c in enumerate(ch) if c != w]
                hint = None
                if r == 'ok' and wrong:
                    await pg.locator(f'button[aria-label="Sound {wrong[0]+1}"]').click(); await pg.wait_for_timeout(400)
                    await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent&&/^Forge/.test(e.innerText.trim())); b&&b.click()}")
                    await pg.wait_for_timeout(1200)
                    hint = await pg.evaluate(HINT)
                ok = bool(hint) and f'the {want},' in hint
                bad += not ok
                print(f" {'OK ' if ok else 'BAD'} {w:6} want {want:4} -> {hint!r}  (set {r}, choices {ch})")
                if w == 'make': await pg.screenshot(path=f'/home/claude/tests/shots/s119_hint_{w}_{W}.png')
                if pg._errs: print('   console errors:', pg._errs[:3])
                await pg.context.close()
        await b.close()
    print(f"{bad} problem(s)")

asyncio.run(main())
