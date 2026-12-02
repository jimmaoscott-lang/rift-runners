"""S-38 check: Level 1 tutorial step 8 cancel returns to step 7.
Usage: python3 -I tutorial_cancel_check.py WIDTH HEIGHT TAG
Serve dist on 8765 first (see README)."""
import asyncio, re, sys
from playwright.async_api import async_playwright

URL = "http://localhost:8765/rift-runners-studio/"
OUT = "/home/claude/tests/shots"
W, H, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]

STEP = r"""() => { const m = document.body.innerText.match(/STEP\s+(\d+)/i); return m ? parseInt(m[1]) : null; }"""
SPOT = r"""() => { const e=document.querySelector('.animate-tutorial-pulse'); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2,r.width,r.height]; }"""
CRYS = r"""() => { const t=document.body.innerText.trim().split('\n')[0]; return parseInt(t)||0; }"""

async def click_text(page, pat, timeout=1500):
    loc = page.locator("button").filter(has_text=re.compile(pat))
    n = await loc.count()
    for i in range(n):
        el = loc.nth(i)
        if await el.is_visible():
            try:
                await el.click(timeout=timeout); return True
            except Exception:
                pass
    return False

async def visible_buttons(page):
    return await page.eval_on_selector_all("button", "els=>els.filter(e=>e.offsetParent).map(e=>(e.getAttribute('aria-label')||'')+'|'+e.innerText.trim().replace(/\\s+/g,' ')).filter(s=>s!=='|')")

async def forge_one(page):
    # Tap mode: tap each sound tile, then Forge. Falls back to choice buttons.
    for _ in range(12):
        if await page.evaluate(STEP) != 6: return True
        tiles = page.locator("button[aria-label^='Sound']")
        n = await tiles.count()
        for i in range(n):
            try: await tiles.nth(i).click(timeout=800); await page.wait_for_timeout(500)
            except Exception: pass
        await page.wait_for_timeout(600)
        await click_text(page, r"^\s*Forge")
        await page.wait_for_timeout(1200)
        for t in (r"^\s*Got it", r"^\s*Continue"):
            await click_text(page, t)
    return await page.evaluate(STEP) != 6

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        page = await (await b.new_context(viewport={"width": W, "height": H})).new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: m.type == "error" and errs.append(m.text))
        await page.goto(URL, wait_until="networkidle")
        await click_text(page, r"Jump Straight to Battle")
        await page.wait_for_timeout(2500)
        for t in (r"^\s*Skip\s*$", r"Skip intro", r"Skip Intro"):
            await click_text(page, t)
        await page.wait_for_timeout(1500)
        log = []
        for _ in range(8):
            s = await page.evaluate(STEP)
            if s is None or s >= 6: break
            await click_text(page, r"^\s*Next")
            await page.wait_for_timeout(700)
        log.append(("before forge", await page.evaluate(STEP)))
        ok = await forge_one(page)
        log.append(("after forge", await page.evaluate(STEP), ok))
        if not ok:
            print("could not forge; buttons:", await visible_buttons(page)); await page.screenshot(path=f"{OUT}/s38_{TAG}_stuck.png")
        # Step 7 -> tap Archer
        await click_text(page, r"Archer")
        await page.wait_for_timeout(700)
        log.append(("after archer", await page.evaluate(STEP)))
        # Right-click battlefield to cancel
        canvas = page.locator("canvas").first
        bb = await canvas.bounding_box()
        # right-click inside the spotlight (outside clicks are blocked by the overlay)
        spot = await page.evaluate(SPOT)
        log.append(("spotlight box", spot))
        await page.mouse.click(spot[0], spot[1], button="right")
        await page.wait_for_timeout(900)
        log.append(("placing text shown", "Placing Archer" in await page.inner_text("body")))
        s_cancel = await page.evaluate(STEP)
        log.append(("after right-click", s_cancel))
        await page.screenshot(path=f"{OUT}/s38_{TAG}_after_cancel.png")
        # Archer again
        await click_text(page, r"Archer")
        await page.wait_for_timeout(700)
        log.append(("archer again", await page.evaluate(STEP)))
        # Escape key at step 8 (keyboard user)
        await page.keyboard.press("Escape"); await page.wait_for_timeout(700)
        log.append(("after Escape", await page.evaluate(STEP)))
        if await page.evaluate(STEP) == 7:
            await click_text(page, r"Archer"); await page.wait_for_timeout(700)
        # Place: try spots across the canvas until crystals drop
        c0 = await page.evaluate(CRYS)
        placed = None
        for fx, fy in [(0.3, 0.4), (0.45, 0.3), (0.55, 0.6), (0.35, 0.65), (0.6, 0.35), (0.25, 0.55), (0.5, 0.45), (0.4, 0.5), (0.65, 0.5), (0.2, 0.3)]:
            if await page.evaluate(STEP) != 8: break
            await page.mouse.click(bb["x"] + bb["width"] * fx, bb["y"] + bb["height"] * fy)
            await page.wait_for_timeout(600)
            if await page.evaluate(CRYS) < c0:
                placed = (fx, fy); break
            if await page.evaluate(STEP) == 7:
                log.append(("left click went back to 7 at", fx, fy))
                await click_text(page, r"Archer"); await page.wait_for_timeout(500)
        log.append(("placed at", placed, "step", await page.evaluate(STEP), "crystals", c0, "->", await page.evaluate(CRYS)))
        await page.screenshot(path=f"{OUT}/s38_{TAG}_after_place.png")
        for l in log: print("  ", *l)
        print("   errors:", errs[:5])
        await b.close()

asyncio.run(main())
