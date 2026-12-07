"""S-119 and S-120 title screen and boss level check (Test 63). Usage: python3 -I s119_120_title.py [SHOTDIR]
Serve dist under /rift-runners-studio/ on port 8765 and copy w3l2_open.py to /home/claude/tests first.
At 1366 x 768 and 1093 x 614: opens each world's level grid with all levels unlocked, lists the cards, which carry
"Boss", and any card text cut off (scrollWidth > clientWidth or card outside the screen). Then opens W3-L6 on Normal,
reads the lock bar, checks the lock bar for overlap, waits 20 s of battle and lists console errors and 404 addresses."""
import asyncio, sys, os, json
sys.path.insert(0, '/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
SHOTS = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/tests/shots'
CARDS = r"""() => [...document.querySelectorAll('button')].filter(e => e.offsetParent && /^[1-6](\s|$)/.test(e.innerText.trim()))
  .map(e => { const r = e.getBoundingClientRect(); const clipped = [...e.querySelectorAll('*')].filter(c => c.scrollWidth > c.clientWidth + 1 && getComputedStyle(c).overflow !== 'visible').map(c => c.innerText.trim()).filter(Boolean);
    return { text: e.innerText.replace(/\s+/g, ' ').trim(), boss: /\bBoss\b/.test(e.innerText), off: r.right > innerWidth || r.bottom > innerHeight || r.left < 0, clipped }; })"""
LOCKS = r"""() => { const els = [...document.querySelectorAll('*')].filter(e => e.offsetParent && /^(Long [aeiou]) \([a-z]_e\)/.test((e.getAttribute('aria-label')||e.title||e.innerText||'').trim()) && e.children.length < 6);
  const rs = els.map(e => e.getBoundingClientRect()).filter(r => r.width > 0);
  let overlap = 0; for (let i = 0; i < rs.length; i++) for (let j = i + 1; j < rs.length; j++) { const a = rs[i], b = rs[j];
    const ix = Math.min(a.right, b.right) - Math.max(a.left, b.left), iy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (ix > 1 && iy > 1 && !(a.left <= b.left && a.right >= b.right && a.top <= b.top && a.bottom >= b.bottom) && !(b.left <= a.left && b.right >= a.right && b.top <= a.top && b.bottom >= a.bottom)) overlap++; }
  return { n: els.length, overlap, off: rs.filter(r => r.right > innerWidth || r.left < 0).length }; }"""

async def main():
    bad = 0
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for W, H in [(1366, 768), (1093, 614)]:
            print(f"== {W}x{H}")
            ctx = await b.new_context(viewport={"width": W, "height": H})
            await ctx.add_init_script(f"localStorage.setItem('{KEY}', JSON.stringify({{settings:{{unlockAllLevels:true}}}}));")
            pg = await ctx.new_page(); errs = []; f404 = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("response", lambda r: f404.append(r.url) if r.status == 404 else None)
            await pg.goto(URL, wait_until="networkidle")
            for wn in (1, 2, 3):
                await pg.get_by_role("button", name=f"World {wn}:", exact=False).first.click(); await pg.wait_for_timeout(400)
                cards = await pg.evaluate(CARDS)
                bosses = [c['text'][:40] for c in cards if c['boss']]
                print(f" World {wn}: {len(cards)} cards; Boss on: {bosses}")
                for c in cards:
                    if c['off'] or c['clipped']: print("   CUT:", c); bad += 1
                want = {1: 5, 2: 5, 3: 6}[wn]
                if len(cards) != want: print(f"   BAD: want {want} cards"); bad += 1
                if len(bosses) != 1 or not bosses[0].startswith(str(want)): print("   BAD: Boss should be on card", want); bad += 1
                await pg.screenshot(path=f"{SHOTS}/title_w{wn}_{W}.png")
            print(" 404s on title:", sorted(set(f404)))
            await ctx.close()
            pg = await open_level(b, W, H, 3, 6)
            lid = await pg.evaluate("()=>window.__eng && window.__eng.level.id")
            lk = await pg.evaluate(LOCKS)
            print(f" opened {lid} ({pg._picked}); lock items {lk}")
            if lid != 'w3-l6' or lk['overlap'] or lk['off']: bad += 1; print("   BAD level or lock bar")
            await pg.wait_for_timeout(20000)
            await pg.screenshot(path=f"{SHOTS}/w3l6_battle_{W}.png")
            print(" console errors:", sorted(set(pg._errs)))
            await pg.context.close()
        await b.close()
    print(f"{bad} problem(s)")

asyncio.run(main())
