"""S-39 check: tapped intel card words play a recorded clip, never the computer voice.
Usage: python3 -I intel_word_voice_check.py WIDTH HEIGHT. Serve dist on 8765 first."""
import asyncio, re, sys
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
W, H = int(sys.argv[1]), int(sys.argv[2])
HOOK = ("window.__robot=[]; window.__clips=[]; const st=AudioBufferSourceNode.prototype.start;"
        "AudioBufferSourceNode.prototype.start=function(w,o,d){ if(o!==undefined) window.__clips.push([+o.toFixed(2),+(d||0).toFixed(2)]); return st.apply(this,arguments); };"
        "speechSynthesis.speak = u => { window.__robot.push(u.text); u.onend && u.onend(); };")
async def click(page, pat):
    loc = page.locator("button").filter(has_text=re.compile(pat))
    for i in range(await loc.count()):
        if await loc.nth(i).is_visible():
            await loc.nth(i).click(timeout=1500); return True
    return False
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        pg = await (await b.new_context(viewport={"width": W, "height": H})).new_page()
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.add_init_script(HOOK)
        await pg.goto(URL, wait_until="networkidle")
        await click(pg, "Jump Straight to Battle"); await pg.wait_for_timeout(2500)
        await click(pg, r"^\s*Skip\s*$"); await pg.wait_for_timeout(1500)
        await click(pg, r"Skip tutorial"); await pg.wait_for_timeout(600)
        await click(pg, r"^\s*Yes"); await pg.wait_for_timeout(800)
        await click(pg, r"^\s*Intel\s*$"); await pg.wait_for_timeout(800)
        cards = pg.locator("[aria-label='Rift Intel'] button")
        names = [ (await cards.nth(i).inner_text()).strip().split("\n")[0] for i in range(await cards.count()) ]
        print("intel list buttons:", names)
        total = robot = 0; robots = []
        for name in [n for n in names if n and not re.search(r"close|back|done", n, re.I)]:
            await pg.locator("[aria-label='Rift Intel'] button", has_text=name).first.click(); await pg.wait_for_timeout(500)
            words = pg.locator("[aria-label='Rift Intel'] p button")
            n = await words.count()
            for i in range(n):
                t = (await words.nth(i).inner_text()).strip()
                await pg.evaluate("window.__robot.splice(0); window.__clips.splice(0)")
                await words.nth(i).click(); await pg.wait_for_timeout(1300)
                r = await pg.evaluate("window.__robot.splice(0)"); c = await pg.evaluate("window.__clips.splice(0)")
                total += 1
                if r or not c: robot += 1; robots.append((name, t, r, c))
            await click(pg, r"^\s*Back"); await pg.wait_for_timeout(400)
        print(f"words tapped {total}, computer voice or no clip {robot}", robots[:10])
        print("errors", errs[:3])
        await b.close()
asyncio.run(main())
