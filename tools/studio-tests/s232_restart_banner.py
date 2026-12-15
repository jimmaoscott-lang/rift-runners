"""S-232 check (Dec 15): restarting a level must not flash the last attempt's wave banner.
Usage: python3 -I s232_restart_banner.py WIDTH HEIGHT [WORLD LEVEL]   (default World 3, Level 2). Serve dist on port 8765 first.
Reaches the Final Wave (locks ready, wave = minWaves, Send), ends the battle by a loss or a win, presses Play again, and
polls the page text every 40 ms. PASS needs: no 'FINAL WAVE' banner after the restart; the level-name banner shows;
'WAVE 1' shows when wave 1 is sent; normal banners (wave 1, wave 2, Final Wave) still show in a fresh battle.
Before S-232 the run flashed 'FINAL WAVE' for about 3 s after Play again and sent no 'WAVE 1' banner."""
import asyncio, sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from w3l2_open import open_level, btns, FIND
from playwright.async_api import async_playwright
W, H = int(sys.argv[1]), int(sys.argv[2])
WORLD = int(sys.argv[3]) if len(sys.argv) > 3 else 3
LEVEL = int(sys.argv[4]) if len(sys.argv) > 4 else 2
GET = "()=>[...document.body.innerText.matchAll(/\\b(WAVE \\d+|FINAL WAVE|LEVEL \\d+: [A-Z' ]+)\\b/g)].map(m=>m[0])"
POLL = """()=>{window.__seen=[];window.__poll=setInterval(()=>{const m=document.body.innerText.match(/\\b(WAVE \\d+|FINAL WAVE|LEVEL \\d+: [A-Z' ]+)\\b/g)||[];window.__seen.push(m.join('|'))},40)}"""
res = []
def chk(name, ok, extra=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name, extra)
async def refind(pg):
    await pg.evaluate("()=>{window.__eng=null}")
    for _ in range(30):
        if await pg.evaluate(FIND): return
        await pg.wait_for_timeout(300)
async def one(b, end):
    pg = await open_level(b, W, H, WORLD, LEVEL, 'Normal')
    lvl = await pg.evaluate("()=>window.__eng.level.name.toUpperCase()")
    await pg.evaluate("()=>{const e=window.__eng;e.setLocksReady(true);e.wave=e.level.minWaves-1;}")
    await pg.wait_for_timeout(400)
    await pg.evaluate("()=>window.__eng.callWave()")
    await pg.wait_for_timeout(1200)
    chk(f'{end}: Final Wave is running', await pg.evaluate("()=>window.__eng.finalWave"))
    if end == 'loss': await pg.evaluate("()=>{const e=window.__eng;e.anchor=1;e.creatures.forEach(c=>{c.s=0.999})}")
    else: await pg.evaluate("()=>{const e=window.__eng;e.creatures.forEach(c=>{c.hp=0})}")
    for _ in range(60):
        await pg.wait_for_timeout(500)
        if any('Play again' in x for x in await btns(pg)): break
    await pg.evaluate(POLL)
    await pg.get_by_role('button', name=re.compile('Play again')).first.click()
    await pg.wait_for_timeout(3600)
    seen = await pg.evaluate("()=>window.__seen")
    chk(f'{end}: no FINAL WAVE banner after Play again', not any('FINAL WAVE' in s for s in seen))
    chk(f'{end}: level-name banner shows after Play again', any(lvl in s for s in seen), f'({lvl})')
    for _ in range(12):
        for name in ["Yes, skip", "Skip tutorial", "Skip", "Start Battle", "Start", "Begin", "Ready", "Deploy", "Let's Go"]:
            l = pg.get_by_role("button", name=name, exact=True)
            if await l.count() and await l.first.is_visible(): await l.first.click()
        await pg.wait_for_timeout(200)
    await refind(pg)
    st = await pg.evaluate("()=>{const e=window.__eng;return [e.wave,e.finalWave,e.locksReady]}")
    chk(f'{end}: restarted at wave 0, not final, locks off', st == [0, False, False], str(st))
    await pg.evaluate("()=>window.__eng.callWave()")
    await pg.wait_for_timeout(900)
    chk(f'{end}: WAVE 1 banner shows when wave 1 is sent', 'WAVE 1' in await pg.evaluate(GET))
    chk(f'{end}: no console errors', not [e for e in pg._errs if '404' not in e and 'TUNNEL' not in e and '403' not in e], str(pg._errs[:2]))
async def normal(b):
    pg = await open_level(b, W, H, WORLD, LEVEL, 'Normal')
    for w, fin, want in [(1, False, 'WAVE 1'), (2, False, 'WAVE 2'), (None, True, 'FINAL WAVE')]:
        mw = await pg.evaluate("()=>window.__eng.level.minWaves")
        w = w or mw
        await pg.evaluate("([w,fin])=>{const e=window.__eng;e.setLocksReady(fin);e.wave=w-1;e.phase='build';e.creatures.length=0;}", [w, fin])
        await pg.wait_for_timeout(600)
        await pg.evaluate("()=>window.__eng.callWave()")
        await pg.wait_for_timeout(1000)
        chk(f'fresh battle: {want} banner shows', want in await pg.evaluate(GET))
        await pg.wait_for_timeout(3500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        await one(b, 'loss'); await one(b, 'win'); await normal(b)
        await b.close()
    print(f'{sum(res)} of {len(res)}')
asyncio.run(main())
