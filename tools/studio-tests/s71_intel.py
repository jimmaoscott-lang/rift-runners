"""S-71: Intel cards for Rime Hound and Spire Wyvern on W3-L3: text, and every tapped word plays a clip (not the computer voice).
Usage: python3 -I s71_intel.py W H"""
import asyncio, re, sys
sys.path.insert(0, '/home/claude/rift-runners/tools/studio-tests')
from w3l2_open import *
from playwright.async_api import async_playwright
W, H = int(sys.argv[1]), int(sys.argv[2])
HOOK = ("window.__robot=[]; window.__starts=0; const st=AudioBufferSourceNode.prototype.start;"
        "AudioBufferSourceNode.prototype.start=function(){ window.__starts++; return st.apply(this,arguments); };"
        "const ae=HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play=function(){ window.__starts++; return ae.apply(this,arguments); };"
        "speechSynthesis.speak = u => { window.__robot.push(u.text); u.onend && u.onend(); };")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
        orig = b.new_context
        async def nc(**kw):
            c = await orig(**kw); await c.add_init_script(HOOK); return c
        b.new_context = nc
        pg = await open_level(b, W, H, world=3, level=3)
        reqs = []; pg.on("request", lambda r: reqs.append(r.url) if 'tts-cache' in r.url or 'sprite' in r.url else None)
        await pg.evaluate("()=>window.__eng.setPaused(true)")
        await pg.get_by_role("button", name=re.compile(r"^\s*Intel")).first.click(); await pg.wait_for_timeout(800)
        cards = pg.locator("[aria-label='Rift Intel'] button")
        names = [(await cards.nth(i).inner_text()).strip().split("\n")[0] for i in range(await cards.count())]
        print("intel list:", names)
        for nm in ["Rime Hound", "Spire Wyvern"]:
            btn = pg.locator("[aria-label='Rift Intel'] button", has_text=nm)
            if not await btn.count(): print("MISSING card", nm); continue
            await btn.first.click(); await pg.wait_for_timeout(500)
            txt = await pg.locator("[aria-label='Rift Intel']").inner_text()
            print("==", nm, "|", re.sub(r"\s+", " ", txt)[:600])
            words = pg.locator("[aria-label='Rift Intel'] p button"); n = await words.count(); bad = []
            for i in range(n):
                t = (await words.nth(i).inner_text()).strip()
                await pg.evaluate("window.__robot.splice(0); window.__starts=0")
                await words.nth(i).click(); await pg.wait_for_timeout(900)
                r = await pg.evaluate("window.__robot.splice(0)"); s = await pg.evaluate("window.__starts")
                if r or not s: bad.append((t, r, s))
            print(f"   words tapped {n}, computer voice or no clip: {len(bad)}", bad[:12])
            await pg.locator("[aria-label='Rift Intel'] button", has_text=re.compile(r"^\s*Back")).first.click(); await pg.wait_for_timeout(400)
        print("tts-cache files fetched:", len({u for u in reqs if 'tts-cache' in u}))
        await b.close()
asyncio.run(main())
