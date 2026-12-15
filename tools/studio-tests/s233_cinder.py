"""S-233 on Cinder Gate (W5-L1), headless. Usage: python3 -I s233_cinder.py WIDTH HEIGHT.
Serve the built dist under /rift-runners-studio/ on port 8765. Opens the level from the World 5 tab, checks the ar and
or locks and that a level word is shown with its three choices. Plays nothing: the new words have no clips until S-234."""
import asyncio, sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'playtest_level.py')).read()
def _js(name): a = _src.index(name + ' = r"""') + len(name + ' = r"""'); return _src[a:_src.index('"""', a)]
WORD = _js('WORD'); CHOICES = _js('GET_CHOICES')
R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:400] if d else ""))
async def close(pg):
  for t in ("Got it", "Continue", "Close", "OK", "Back to battle"):
    l = pg.get_by_role("button", name=t, exact=True)
    if await l.count() and await l.first.is_visible(): await l.first.click(); await pg.wait_for_timeout(250)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg = await W.open_level(b, Wd, Ht, world=5, level=1, diff='Normal')
    await pg.wait_for_timeout(1500)
    info = await pg.evaluate("()=>{const l=window.__eng.level;return{id:l.id,name:l.name,start:window.__eng.crystals,waves:(l.waves||[]).length}}")
    ck("Cinder Gate is World 5 Level 1; start 580, 7 waves (stand-in)", info == {'id': 'w5-l1', 'name': 'Cinder Gate', 'start': 580, 'waves': 7}, info)
    body = await pg.inner_text('body')
    ck("the World 5 tab opened it and the top bar names it", 'Cinder Gate' in (pg._picked or '') or 'Cinder Gate' in body or 'CINDER GATE' in body.upper(), pg._picked)
    ck("locks ar, or", all(f"\n{t}\n" in body for t in ['ar', 'or']))
    # Until the clips are recorded the new words have no clips, and the computer voice cannot finish in headless Chrome (it locks the
    # choices), so this check reads the word on screen and its choices without playing them.
    w = await pg.evaluate(WORD); ch = await pg.evaluate(CHOICES)
    import json as _j
    lw = _j.loads(await pg.evaluate("()=>JSON.stringify(window.__eng.level.realWords.concat(window.__eng.level.runes).map(e=>e.w))"))
    ck("the word on screen is a Cinder Gate word with 3 choices", bool(w) and len(ch or []) == 3 and w in ch and w in lw, (w, ch))
    shot = os.environ.get('SHOTS')
    if shot: await pg.screenshot(path=os.path.join(shot, f's233_{Wd}x{Ht}.png'))
    ck("no console errors", not [e for e in pg._errs if 'Failed to load resource' not in e], pg._errs[:5])
    ov = await pg.evaluate("()=>document.documentElement.scrollWidth<=window.innerWidth+1")
    ck("no sideways scroll", ov)
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
