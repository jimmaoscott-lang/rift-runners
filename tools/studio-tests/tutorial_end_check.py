"""S-54 check: end of the Level 1 tutorial. Usage: python3 -I tutorial_end_check.py WIDTH HEIGHT TAG MODE
MODE: read (Got it, then read until Wave 1) | early (Got it, then tap wave button) | during (read at step 15) | skip (Skip tutorial at step 15) | es (Spanish captions).
Serve dist on 8765 first (see README)."""
import asyncio, re, sys
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
OUT = "/home/claude/tests/shots"
W, H, TAG, MODE = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
# find the 3 sound choices from React hook state
GET_CHOICES = r"""() => {
  const btn = [...document.querySelectorAll('button')].find(b => b.offsetParent && b.innerText.trim() === '1');
  if (!btn) return null;
  const key = Object.keys(btn).find(k => k.startsWith('__reactFiber'));
  let f = btn[key];
  while (f) {
    let h = f.memoizedState, n = 0;
    while (h && n < 200) {
      const v = h.memoizedState;
      if (Array.isArray(v) && v.length >= 2 && v.length <= 4 && v.every(x => typeof x === 'string')) return v;
      h = h.next; n++;
    }
    f = f.return;
  }
  return null;
}"""

WORD_OLD = r"""() => { const els=[...document.querySelectorAll('div,span,p,h1,h2,h3')].filter(e=>e.offsetParent && /^[a-z]{2,8}$/.test((e.innerText||'').trim()) && parseFloat(getComputedStyle(e).fontSize)>=30); return els.length?els[0].innerText.trim():null; }"""
WORD = r"""() => {
  const btn = [...document.querySelectorAll('button')].find(b => b.offsetParent && (b.getAttribute('aria-label')||'') === 'Sound 1');
  if (!btn) return null;
  const key = Object.keys(btn).find(k => k.startsWith('__reactFiber'));
  let f = btn[key];
  while (f) {
    let h = f.memoizedState, n = 0;
    while (h && n < 200) {
      const v = h.memoizedState;
      const cands = [v, Array.isArray(v) ? v[0] : null];
      for (const c of cands) if (c && typeof c === 'object' && !Array.isArray(c) && typeof c.w === 'string' && (c.kind === 'real' || c.kind === 'rune') && Array.isArray(c.options)) return c.w;
      h = h.next; n++;
    }
    const pr = f.memoizedProps || {};
    for (const k in pr) { const c = pr[k]; if (c && typeof c === 'object' && typeof c.w === 'string' && (c.kind === 'real' || c.kind === 'rune') && Array.isArray(c.options)) return c.w; }
    f = f.return;
  }
  return null;
}"""
CRYS = r"""() => { const t=document.body.innerText.trim().split('\n')[0]; return parseInt(t)||0; }"""

SPOTS=[(420,300),(330,420),(560,250),(470,430),(600,400),(300,330),(520,160),(250,480),(380,250),(640,330),(420,500),(330,200),(700,200),(160,460)]

async def vis_buttons(page):
    return await page.eval_on_selector_all("button", "els=>els.filter(e=>e.offsetParent && !e.disabled).map(e=>e.innerText.trim().replace(/\\s+/g,' ')).filter(Boolean)")

async def click_btn(page, text, exact=True):
    loc = page.get_by_role("button", name=text, exact=exact)
    if await loc.count():
        try:
            await loc.first.click(timeout=1500); return True
        except Exception:
            return False
    return False

STEP = r"""() => { const m=document.body.innerText.match(/STEP\s+(\d+)\s+OF/i); return m?parseInt(m[1]):null; }"""
SPOT = r"""() => { const e=document.querySelector('.animate-tutorial-pulse.pointer-events-none'); if(!e) return null; const r=e.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]; }"""
CARD = r"""() => { const d=document.querySelector('[role=dialog][aria-label^="Tutorial step"]'); return d?d.innerText.replace(/\s+/g,' '):null; }"""
WAVEBTN = r"""() => { const e=document.querySelector('[data-tut="wave-button"]'); return e?e.innerText.replace(/\s+/g,' '):null; }"""
OVER = r"""() => { const d=document.querySelector('[role=dialog][aria-label^="Tutorial step"]'), f=document.querySelector('[data-tut="forge"]'); if(!d||!f) return null; const a=d.getBoundingClientRect(), b=f.getBoundingClientRect(); return Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left))*Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)); }"""

async def tap(page, pat):
    loc = page.locator("button").filter(has_text=re.compile(pat))
    for i in range(await loc.count()):
        try:
            if await loc.nth(i).is_visible() and not await loc.nth(i).is_disabled():
                await loc.nth(i).click(timeout=1200); return True
        except Exception: pass
    return False

async def read_word(page):
    ch = await page.evaluate(GET_CHOICES); w = await page.evaluate(WORD)
    if ch and w and w in ch:
        await click_btn(page, f"Sound {ch.index(w)+1}")
        await page.wait_for_timeout(1700)
        ok = await tap(page, r"^\s*Forge")
        await page.wait_for_timeout(2200)
        return ok
    tiles = page.locator("button[aria-label^='Sound']")
    for i in range(await tiles.count()):
        try: await tiles.nth(i).click(timeout=800); await page.wait_for_timeout(600)
        except Exception: pass
    await page.wait_for_timeout(1000)
    ok = await tap(page, r"^\s*Forge")
    await page.wait_for_timeout(2200)
    return ok

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        page = await (await b.new_context(viewport={"width": W, "height": H})).new_page()
        errs=[]; audio=[]
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: m.type=="error" and errs.append(m.text))
        page.on("request", lambda r: "Leda_tut_" in r.url and audio.append(r.url.split("/")[-1]))
        await page.goto(URL, wait_until="networkidle")
        await tap(page, r"Jump Straight to Battle"); await page.wait_for_timeout(2500)
        await tap(page, r"^\s*Skip\s*$"); await page.wait_for_timeout(1500)
        seen=None
        for _ in range(80):
            s = await page.evaluate(STEP)
            if s != seen:
                print("step", s, "| wave btn:", await page.evaluate(WAVEBTN)); seen=s
                if s in (10,15):
                    await page.wait_for_timeout(1200); print("  card:", await page.evaluate(CARD)); await page.screenshot(path=f"{OUT}/s54_{TAG}_step{s}.png")
            if s is None or s==15: break
            sp = await page.evaluate(SPOT)
            if s==6: await read_word(page)
            elif s==7: await tap(page, r"Archer")
            elif s==8:
                bb = await page.locator("canvas").first.bounding_box()
                for fx,fy in [(.3,.4),(.45,.3),(.55,.6),(.35,.65),(.6,.35),(.25,.55),(.5,.45),(.65,.5)]:
                    if await page.evaluate(STEP)!=8: break
                    await page.mouse.click(bb["x"]+bb["width"]*fx, bb["y"]+bb["height"]*fy); await page.wait_for_timeout(600)
            elif s==9:
                await tap(page, r"Spike"); await page.wait_for_timeout(700)
                sp = await page.evaluate(SPOT)
                for fx,fy in [(.5,.5),(.3,.5),(.7,.5),(.5,.3),(.5,.7),(.2,.5),(.8,.5)]:
                    if await page.evaluate(STEP)!=9: break
                    await page.mouse.click(sp[0]+sp[2]*fx, sp[1]+sp[3]*fy); await page.wait_for_timeout(600)
                if await page.evaluate(STEP)==9: print("  spike not placed"); await tap(page, r"^\s*Next")
            elif s==10:
                if not await tap(page, r"^\s*Next"):
                    await page.mouse.click(sp[0]+sp[2]/2, sp[1]+sp[3]/2); await page.wait_for_timeout(900)
                    print("  popup card:", await page.evaluate(CARD)); await page.screenshot(path=f"{OUT}/s54_{TAG}_popup.png")
                    await tap(page, r"^\s*Next")
            else: await tap(page, r"^\s*Next")
            await page.wait_for_timeout(800)
        print("card/forge overlap px2:", await page.evaluate(OVER))
        await page.wait_for_timeout(9000)
        if MODE=="during":
            for i in range(9):
                ok=await read_word(page); print(" read at step15", i+1, ok, "|", await page.evaluate(WAVEBTN), "| step", await page.evaluate(STEP))
            await page.screenshot(path=f"{OUT}/s54_{TAG}_during.png")
        if MODE=="skip":
            await tap(page, r"Skip tutorial"); await page.wait_for_timeout(700); await tap(page, r"Yes, skip")
        else:
            print("Got it tapped:", await tap(page, r"^\s*Got it"))
        await page.wait_for_timeout(4000)
        print("after close: step", await page.evaluate(STEP), "| wave btn:", await page.evaluate(WAVEBTN))
        await page.screenshot(path=f"{OUT}/s54_{TAG}_closed.png")
        if MODE=="early":
            await page.locator('[data-tut="wave-button"]').click(); await page.wait_for_timeout(1500)
            print("after wave button:", await page.evaluate(WAVEBTN))
            await page.screenshot(path=f"{OUT}/s54_{TAG}_wave.png")
        if MODE in ("read","during","skip"):
            for i in range(10):
                if await page.evaluate(WAVEBTN) is None: break
                ok=await read_word(page); print(" word", i+1, ok, "|", await page.evaluate(WAVEBTN))
            await page.screenshot(path=f"{OUT}/s54_{TAG}_wave.png")
        print("audio:", sorted(set(audio))[-3:]); print("errors:", errs[:6])
        await b.close()
asyncio.run(main())
