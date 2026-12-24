"""Settings, what each control does (Dec 24, Test 186; S-408 to S-410). settings_check.py looks at the text; this one uses it.
Usage: PYTHONPATH=tools/studio-tests/pyshim python3 settings_behavior.py WIDTH HEIGHT   (built Studio served on 8765)"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w3l2_open as W
from playwright.async_api import async_playwright
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); KEY = W.KEY; R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d != "" and not ok else ""), flush=True)
async def fresh(b, settings, extra=None):
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
    seed = {"settings": {"languageAsked": True, **settings}, **(extra or {})}
    await ctx.add_init_script(f"if(!localStorage.getItem('{KEY}')){{localStorage.setItem('{KEY}',{json.dumps(json.dumps(seed))});localStorage.setItem('{KEY}_runes_speak_v2','1');}}")
    pg = await ctx.new_page(); pg.set_default_timeout(6000); pg._errs = []
    pg.on("pageerror", lambda e: pg._errs.append(str(e)))
    await pg.goto(W.URL, wait_until="networkidle"); await pg.wait_for_timeout(700)
    sk = pg.get_by_role("button", name="I don't have a code")
    if await sk.count(): await sk.first.click(); await pg.wait_for_timeout(300)
    return pg
async def opens(pg):
    loc = pg.locator('button[aria-label="Open Settings"]')
    await (loc.first if await loc.count() else pg.locator("button", has_text=re.compile(r"^\s*Settings\s*$")).first).click(); await pg.wait_for_timeout(400)
    return pg.locator("[role=dialog]").last
async def saved(pg): await pg.wait_for_timeout(250); return (await pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))"))["settings"]
def row(d, label): return d.locator(f'xpath=.//div[normalize-space(text())="{label}"]/ancestor::div[.//button][1]')
async def code(d, pg, c):
    await d.locator("button", has_text="Teacher Tools").first.click(); await pg.wait_for_timeout(300)
    i = d.locator("input[type=password], input[type=text]").last; await i.fill(c); await i.press("Enter"); await pg.wait_for_timeout(500)
async def student(b):
    pg = await fresh(b, {"wardenVoice": "Charon", "speakFirst": 2, "speakRunes": False}); d = await opens(pg)
    await d.get_by_role("button", name="OpenDyslexic").click(); await d.get_by_role("button", name="Extra Large").click()
    await row(d, "Half Speed").get_by_role("button").first.click(); await row(d, "Less Motion").get_by_role("button").first.click()
    before = await saved(pg); sl = d.locator("input[type=range]"); n = await sl.count()
    for i in range(n): await sl.nth(i).focus(); await sl.nth(i).press("ArrowLeft")
    s = await saved(pg)
    ck("an old save with another voice becomes Leda", s["wardenVoice"] == "Leda", s["wardenVoice"])
    ck("Speak First and Spoken Runes keep their saved values", s["speakFirst"] == 2 and s["speakRunes"] is False, s)
    ck("font, size, Half Speed and Less Motion are saved", "yslexic" in json.dumps(s) and s["focusMode"] is True and s["reducedMotion"] is True, s)
    ck("three sliders, each saved", n == 3 and all(s[k] != before[k] for k in ("voiceVol", "musicVol", "effectsVol")), (n, s))
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(500); t = await saved(pg)
    ck("everything is still saved after a reload", t == s, [k for k in s if s[k] != t.get(k)])
    sk = pg.get_by_role("button", name="I don't have a code")
    if await sk.count(): await sk.first.click(); await pg.wait_for_timeout(300)
    d = await opens(pg); await d.get_by_role("button", name=re.compile("^Check ")).first.click(); await pg.wait_for_timeout(500)
    ck("a Check button opens the Sound check", "sound" in (await pg.locator("[role=dialog]").last.inner_text()).lower() and await pg.locator("[role=dialog]").last.locator("[data-testid=settings-reading]").count() == 0)
    ck("student page errors: none", not pg._errs, pg._errs)
async def teacher(b):
    pg = await fresh(b, {}); d = await opens(pg); await code(d, pg, "rift2026")
    ck("the mic section shows before Tap only mode", await d.get_by_test_id("settings-mic").count() == 1)
    await row(d, "Tap only mode (no microphone)").get_by_role("button").first.click(); s = await saved(pg); t = await d.inner_text()
    ck("Tap only mode hides the mic section and says so", s["tapOnlyMode"] and await d.get_by_test_id("settings-mic").count() == 0 and "hidden while Tap only mode is on" in t)
    await d.get_by_test_id("settings-teacher").get_by_role("button", name="Turn off").first.click(); await pg.wait_for_timeout(300)
    ck("Turn off closes the teacher block", await d.get_by_test_id("settings-teacher").count() == 0)
    ck("a student in Tap only mode sees no mic section", await d.get_by_test_id("settings-mic").count() == 0)
    pg2 = await fresh(b, {}); d = await opens(pg2); await code(d, pg2, "wrong-code"); ck("a wrong code opens nothing", await d.get_by_test_id("settings-teacher").count() == 0)
    pg3 = await fresh(b, {}); d = await opens(pg3); await code(d, pg3, "runner-build")
    ck("Builder Mode shows the dials", "Builder Mode on" in await d.inner_text() and await d.locator('input[aria-label$="%"]').count() > 0)
    f = d.get_by_label("Normal Creature health %", exact=True); await f.fill("150"); await f.press("Tab"); ck("a dial takes a number", await f.input_value() == "150")
    ck("teacher page errors: none", not (pg._errs + pg2._errs + pg3._errs), pg._errs + pg2._errs + pg3._errs)
async def battle(b):
    pg = await W.open_level(b, Wd, Ht, world=1, level=2, diff="Normal"); d = await opens(pg); bt = d.get_by_test_id("settings-battle")
    ck("in a battle, Hard is off and Easy is on", await bt.get_by_role("button", name="Hard").is_disabled() and await bt.get_by_role("button", name="Easy").is_enabled())
    await bt.get_by_role("button", name="Easy").click(); await pg.wait_for_timeout(400)
    y = d.get_by_role("button", name=re.compile("^(Yes|Switch|Drop)"))
    if await y.count(): await y.first.click()
    ck("in a battle, difficulty goes down to Easy", (await saved(pg))["difficulty"] == "easy", await bt.inner_text())
    ck("Normal is now off", await bt.get_by_role("button", name="Normal").is_disabled())
async def scene(b):
    pg = await fresh(b, {"wardenVoice": "Charon"}); got = []; pg.on("request", lambda r: got.append(r.url) if "/audio/" in r.url else None)
    d = await opens(pg); await code(d, pg, "rift2026"); await pg.keyboard.press("Escape"); await pg.wait_for_timeout(300)  # Watch Intro is a video now
    if await pg.locator("[role=dialog]").count(): await d.get_by_role("button", name="Done").click()
    await pg.locator("button", has_text="Opening Scene").first.click(); await pg.wait_for_timeout(4000); t = await pg.inner_text("body")
    ck("a level scene has no Voice button", "Voice:" not in t); ck("a level scene plays recorded lines, none from another voice", got and not [u for u in got if "Charon" in u], got[:5])
    ck("no 'Voice unavailable'", "unavailable" not in t.lower())
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
        for f in (student, teacher, battle, scene):
            try: await f(b)
            except Exception as e: ck(f.__name__ + " ran to the end", False, str(e)[:280])
        await b.close()
    print(f"{sum(R)} of {len(R)} passed"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
