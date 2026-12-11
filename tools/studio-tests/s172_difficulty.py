# S-172 (Dec 11): difficulty down only in a battle, the win counts for the lowest difficulty used, Expert locked per
# level until a Hard win (Teacher Mode opens all). Logic checks in headless Chrome on a built copy.
# Usage: python3 -I s171_difficulty.py WIDTH HEIGHT [PORT]     (needs w3l2_open.py in the same folder)
# PART=logic (default) checks the prewritten logic only (works before AI Studio adds the looks).
# PART=all also checks AI Studio's looks: title Expert lock text, Settings buttons above the battle's difficulty
# turned off in a battle, the battle button's new tooltip.
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w3l2_open as W

Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
PART = os.environ.get("PART", "logic")
res = []
def check(name, ok, info=""):
    res.append(ok); print(("PASS " if ok else "FAIL ") + name + (f"  {info}" if info != "" else ""))

async def save(pg): return await pg.evaluate(f"()=>JSON.parse(localStorage.getItem('{W.KEY}'))")
async def eng_diff(pg): return await pg.evaluate("()=>window.__eng.difficulty")
async def toast_text(pg): return await pg.evaluate("()=>document.body.innerText")
async def hud_btn(pg):
    return pg.locator("button[title^='Difficulty:']").first

async def open_with(b, stars, diff_btn, extra=None, teacher=False):
    s = {"difficulty": "normal"}; s.update(extra or {})
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
    seed = {"settings": {"unlockAllLevels": True, "languageAsked": True, **s}, "levelDifficultyStars": stars, "seenKillCapTip": True}
    await ctx.add_init_script("window.__seen=[];new MutationObserver(()=>{const t=document.body&&document.body.innerText||'';for(const k of ['This battle is on Hard','only go down','lowest difficulty'])if(t.includes(k)&&!window.__seen.includes(k))window.__seen.push(k)}).observe(document,{subtree:true,childList:true,characterData:true});")
    await ctx.add_init_script(f"if(!sessionStorage.getItem('seeded')){{localStorage.setItem('{W.KEY}', JSON.stringify({json.dumps(seed)})); localStorage.setItem('{W.KEY}_runes_speak_v2','1'); sessionStorage.setItem('seeded','1');}}")
    pg = await ctx.new_page(); pg._errs = []
    pg.on("pageerror", lambda e: pg._errs.append(str(e)))
    await pg.goto(W.URL, wait_until="networkidle")
    await pg.get_by_role("button", name="World 1:", exact=False).first.click(); await pg.wait_for_timeout(300)
    await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && /^2\\s/.test(e.innerText.trim())); b&&b.click()}")
    await pg.wait_for_timeout(300)
    await pg.get_by_role("button", name=re.compile("^" + diff_btn + "\\b")).first.click()
    await pg.wait_for_timeout(200)
    title_text = await pg.evaluate("()=>document.body.innerText")
    await pg.get_by_role("button", name="Jump Straight to Battle").click()
    for _ in range(40):
        await pg.wait_for_timeout(400)
        for name in ["Yes, skip", "Skip tutorial", "Skip", "Start Battle"]:
            l = pg.get_by_role("button", name=name, exact=True)
            try:
                if await l.count() and await l.first.is_visible(): await l.first.click(); break
            except Exception: pass
        if await pg.evaluate(W.FIND) and await pg.evaluate("()=>!!(window.__eng.level&&window.__eng.level.id)"): break
    pg._title = title_text
    return ctx, pg

async def win(pg):
    await pg.evaluate("()=>{const e=window.__eng; e.finishBattle(true,false);}")
    await pg.wait_for_timeout(1500)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # A. Fresh device, Expert picked: the battle starts on Hard with the toast; Expert locked on the title.
        ctx, pg = await open_with(b, {}, "Expert")
        lid = await pg.evaluate("()=>window.__eng.level.id")
        d = await eng_diff(pg); s = await save(pg)
        check("A1 Expert locked: a battle picked on Expert starts on Hard", d == "hard" and s["settings"]["difficulty"] == "hard", (lid, d, s["settings"]["difficulty"]))
        seen_t = await pg.evaluate("()=>window.__seen")
        check("A2 toast says why (seen on screen)", "This battle is on Hard" in seen_t, seen_t)
        if PART == "all":
            check("A3 title shows the Expert lock text", "win Hard" in pg._title or "Win this level on Hard to open Expert." in pg._title)
        # B. The battle button steps down and stops at Easy.
        hb = await hud_btn(pg)
        seen = []
        for _ in range(4):
            await hb.click(); await pg.wait_for_timeout(250); seen.append(await eng_diff(pg))
        body = await toast_text(pg)
        check("B1 battle button: Hard, then Normal, Easy, stays Easy", seen == ["normal", "easy", "easy", "easy"], seen)
        check("B2 at Easy the toast says it is the lowest", "Easy is the lowest difficulty." in body)
        # C. Settings in a battle cannot raise it.
        await pg.get_by_role("button", name="Open Settings").first.click(); await pg.wait_for_timeout(500)
        ex = pg.get_by_role("button", name="Expert", exact=True)
        if PART == "all":
            check("C0 Settings in a battle: Normal, Hard, Expert turned off", await ex.first.is_disabled())
        try: await ex.first.click(timeout=1500, force=True)
        except Exception: pass
        await pg.wait_for_timeout(300)
        d = await eng_diff(pg); s = await save(pg); body = await toast_text(pg)
        check("C1 Settings in a battle: Expert refused, still Easy", d == "easy" and s["settings"]["difficulty"] == "easy", (d, s["settings"]["difficulty"]))
        if PART != "all":
            check("C2 refusal toast", "In a battle, difficulty can only go down." in body)
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)
        for name in ["Close", "Done", "Close settings"]:
            l = pg.get_by_role("button", name=name, exact=True)
            if await l.count() and await l.first.is_visible(): await l.first.click(); break
        # D. Win: counted for Easy only.
        await win(pg); s = await save(pg)
        st = s.get("levelDifficultyStars", {}).get(lid, {})
        check("D1 the win counts for Easy (lowest used), not Hard or Expert", st.get("easy", 0) > 0 and not st.get("hard") and not st.get("expert"), st)
        check("D2 no page errors", not pg._errs, pg._errs[:3])
        await ctx.close()
        # E. Hard already won: Expert opens; lower to Hard mid-battle; the win counts for Hard.
        ctx, pg = await open_with(b, {"w1-l2": {"hard": 1}}, "Expert")
        lid = await pg.evaluate("()=>window.__eng.level.id")
        check("E1 after a Hard win the battle starts on Expert", await eng_diff(pg) == "expert", (lid, await eng_diff(pg)))
        await (await hud_btn(pg)).click(); await pg.wait_for_timeout(250)
        check("E2 one press: Hard", await eng_diff(pg) == "hard")
        await win(pg); st = (await save(pg))["levelDifficultyStars"].get(lid, {})
        check("E3 the win counts for Hard, no Expert badge", st.get("hard", 0) >= 1 and not st.get("expert"), st)
        await ctx.close()
        # F. Expert win with no change counts for Expert.
        ctx, pg = await open_with(b, {"w1-l2": {"hard": 1}}, "Expert")
        await win(pg); st = (await save(pg))["levelDifficultyStars"].get("w1-l2", {})
        check("F1 an Expert battle with no change counts for Expert", st.get("expert", 0) >= 1, st)
        await ctx.close()
        # G. Normal battle: nothing changes for a student who never touches the button.
        ctx, pg = await open_with(b, {}, "Normal")
        check("G1 Normal starts on Normal, no toast", await eng_diff(pg) == "normal" and "This battle is on Hard" not in await toast_text(pg))
        await win(pg); st = (await save(pg))["levelDifficultyStars"].get("w1-l2", {})
        check("G2 Normal win counts for Normal", st.get("normal", 0) >= 1 and len(st) == 1, st)
        await ctx.close()
        await b.close()
    print(f"{sum(res)} of {len(res)} passed at {Wd} x {Ht}")

asyncio.run(main())
