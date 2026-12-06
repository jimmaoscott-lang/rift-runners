"""S-122 check: change the teacher code. Usage: python3 -I s122_check.py URL WIDTH HEIGHT [SHOTDIR]
Serve the built dist under /rift-runners-studio/ first. Fresh browser for each scenario.
Covers: the form on open, all five errors in order (nothing cleared), success, no network call during the
change, no code anywhere except the one saved setting, reload and unlock with old and new code, the Builder
code before and after, Show codes, the Progress Note, console clean, and layout at the given size."""
import asyncio, json, re, sys
from playwright.async_api import async_playwright

URL = sys.argv[1]
W, H = int(sys.argv[2]), int(sys.argv[3])
SHOTS = sys.argv[4] if len(sys.argv) > 4 else None
KEY = "rift_runners_gemini_w1l1_v1"
NEW = "Maple2026"
NEW2 = "Pine2027"

HOOK = r"""
(() => {
  window.__net = [];
  const of = window.fetch; window.fetch = function (...a) { window.__net.push('fetch ' + String(a[0] && a[0].url || a[0])); return of.apply(this, a); };
  const ox = XMLHttpRequest.prototype.open; XMLHttpRequest.prototype.open = function (m, u, ...a) { window.__net.push('xhr ' + u); return ox.call(this, m, u, ...a); };
  const sb = navigator.sendBeacon && navigator.sendBeacon.bind(navigator);
  if (sb) navigator.sendBeacon = (...a) => { window.__net.push('beacon ' + a[0]); return sb(...a); };
  const OW = window.WebSocket; window.WebSocket = function (...a) { window.__net.push('ws ' + a[0]); return new OW(...a); };
  const OE = window.EventSource; if (OE) window.EventSource = function (...a) { window.__net.push('es ' + a[0]); return new OE(...a); };
})();
"""

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

async def new_page(b, errs, logs):
    ctx = await b.new_context(viewport={"width": W, "height": H})
    await ctx.add_init_script(HOOK)
    page = await ctx.new_page()
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    def on_console(m):
        logs.append(m.text)
        loc = (m.location or {}).get("url", "")
        if m.type == "error" and not ("favicon.ico" in loc or "/api/speech/" in loc or "workers.dev" in loc):
            errs.append("console.error: " + m.text + " @" + loc)
    page.on("console", on_console)
    return ctx, page

async def settle(page, ms=700):
    await page.wait_for_timeout(ms)

async def open_settings(page):
    await page.get_by_role("button", name="Settings", exact=True).first.click(); await settle(page)

async def close_settings(page):
    await page.keyboard.press("Escape")
    l = page.get_by_role("button", name="Done", exact=True)
    if await l.count():
        try: await l.first.click(timeout=800)
        except Exception: pass
    await settle(page, 400)

async def unlock(page, code):
    tt = page.get_by_role("button", name=re.compile("Teacher Tools"))
    if await tt.count():
        await tt.first.click()
    inp = page.locator("input#teacher-code-input")
    await inp.fill(code); await inp.press("Enter"); await settle(page)

async def body(page):
    return await page.inner_text("body")

F_CUR, F_NEW, F_AGAIN = "input#current-teacher-code-input", "input#new-teacher-code-input", "input#new-teacher-code-again-input"

async def fill3(page, cur, new, again):
    for sel, v in ((F_CUR, cur), (F_NEW, new), (F_AGAIN, again)):
        await page.locator(sel).fill(v)

async def vals(page):
    return [await page.locator(s).input_value() for s in (F_CUR, F_NEW, F_AGAIN)]

async def press_change(page):
    b = page.get_by_role("button", name="Change code", exact=True)
    await b.scroll_into_view_if_needed(); await b.click(); await settle(page, 400)

async def msg(page):
    """Text and colour class of the message line under the Change code button."""
    return await page.evaluate("""() => {
      const ps = [...document.querySelectorAll('form p')].filter(p => p.className.includes('font-semibold') && /text-(rose|emerald)-300/.test(p.className));
      return ps.length ? { text: ps[0].innerText.trim(), cls: ps[0].className } : null; }""")

async def types(page):
    return [await page.locator(s).get_attribute("type") for s in (F_CUR, F_NEW, F_AGAIN)]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        errs, logs = [], []
        ctx, page = await new_page(b, errs, logs)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(3500)
        await open_settings(page)
        t0 = await body(page)
        check("form is hidden until Teacher Mode is on", "Change code" not in t0 and "Current teacher code" not in t0)
        await unlock(page, "rift2026")
        t = await body(page)
        check("Teacher Mode on after the starting code", "Teacher Mode on" in t)
        for lab in ("Teacher code", "Current teacher code", "New teacher code", "Type the new code again", "Show codes", "Change code",
                    "Letters and numbers only, 4 to 20 characters. Capital letters count."):
            check(f"panel shows: {lab}", lab in t)
        check("old one-box form is gone", "Change teacher code" not in t and "Save code" not in t)
        check("three fields are password type", await types(page) == ["password"] * 3, str(await types(page)))
        check("three fields empty on open", await vals(page) == ["", "", ""])
        attrs = await page.evaluate("""() => ['current-teacher-code-input','new-teacher-code-input','new-teacher-code-again-input'].map(i => { const e = document.getElementById(i); return [e.maxLength, e.autocomplete]; })""")
        check("maxLength 20 and autocomplete off on all three", attrs == [[20, "off"]] * 3, str(attrs))
        ph = await page.locator(F_NEW).get_attribute("placeholder")
        check("placeholder on the new code box", ph == "4 to 20 letters or numbers", str(ph))
        check("amber starting-code reminder shown", "This device still uses the starting teacher code. It is published in the game's public source, so students could find it. Choose your own code below." in t)
        check("forgotten-code note shown", "If you forget the code, there is no reset inside the game, so students cannot use one either. The only way back in is to clear this site's data in Chrome (Settings, Privacy and security, Site settings, View permissions and data stored across sites). That erases this device's saved progress and puts the starting code back. This lock keeps students out of teacher tools during normal play. It is not a security system." in t)
        check("Builder code is not mentioned on screen", "runner-build" not in t.lower() and "builder code" not in t.lower())
        # Show codes
        await page.get_by_text("Show codes", exact=True).click()
        check("Show codes switches all three to text", await types(page) == ["text"] * 3)
        await page.get_by_text("Show codes", exact=True).click()
        check("Show codes switches back to password", await types(page) == ["password"] * 3)
        if SHOTS:
            await page.screenshot(path=f"{SHOTS}/s122_{W}_panel.png")

        # five errors in order, nothing cleared
        cases = [
            ("1 wrong current", ("wrong1", "Maple2026", "Maple2026"), "The current code is not right."),
            ("1b wrong current beats everything else", ("wrong1", "abc", "x"), "The current code is not right."),
            ("2 too short abc", ("rift2026", "abc", "abc"), "Use 4 to 20 letters or numbers. Capital letters count."),
            ("2b space inside", ("rift2026", "ab cd", "ab cd"), "Use 4 to 20 letters or numbers. Capital letters count."),
            ("3 starting code as new", ("rift2026", "rift2026", "rift2026"), "That is the starting code, and it is public. Choose a different one."),
            ("5 two entries differ", ("rift2026", "Maple2026", "Maple2027"), "The two new codes do not match. Type them again."),
        ]
        before = json.dumps(await page.evaluate("(k)=>localStorage.getItem(k)", KEY))
        for name, (c, n, a), want in cases:
            await fill3(page, c, n, a); await press_change(page)
            m = await msg(page)
            ok = m and m["text"] == want and "rose" in m["cls"]
            check(f"error {name}", ok, (m or {}).get("text", "none"))
            check(f"error {name}: fields not cleared", await vals(page) == [c, n, a])
        after = json.dumps(await page.evaluate("(k)=>localStorage.getItem(k)", KEY))
        check("nothing saved on any error", before == after)

        # success (network hook around the change)
        await page.evaluate("window.__net.length = 0")
        n_before = len(logs)
        await fill3(page, "rift2026", NEW, NEW); await press_change(page)
        m = await msg(page)
        want_ok = "Teacher code changed. It is saved on this device only. Rift Runners cannot show it to you again, so write it down and keep it somewhere safe."
        check("success message, green", m and m["text"] == want_ok and "emerald" in m["cls"], (m or {}).get("text", "none"))
        check("success: fields cleared", await vals(page) == ["", "", ""])
        check("success: Show codes off, fields password", await types(page) == ["password"] * 3 and not await page.get_by_role("checkbox").first.is_checked())
        t = await body(page)
        check("success: still in Teacher Mode", "Teacher Mode on" in t)
        check("success: amber reminder gone", "This device still uses the starting teacher code" not in t)
        net = await page.evaluate("window.__net")
        check("no network call during the change", net == [], str(net))
        # Show codes after a save with show on (reset after save)
        await page.get_by_text("Show codes", exact=True).click()
        await fill3(page, NEW, NEW2, NEW2)
        # custom device: same-as-current, starting, mismatch
        await fill3(page, NEW, NEW, NEW); await press_change(page)
        m = await msg(page)
        check("error 4 same as the current code", m and m["text"] == "That is the code you already use. Choose a new one.", (m or {}).get("text", "none"))
        check("error 4: fields not cleared", await vals(page) == [NEW, NEW, NEW])
        await fill3(page, "rift2026", NEW2, NEW2); await press_change(page)
        m = await msg(page)
        check("custom device: old starting code as current is wrong", m and m["text"] == "The current code is not right.")
        # storage: one copy only
        dump = await page.evaluate("""() => { const o = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } return {local: o, session: {...sessionStorage}}; }""")
        blob = json.loads(dump["local"][KEY])
        check("saved settings hold the new code", blob["settings"]["teacherCode"] == NEW)
        hits = [k for k, v in dump["local"].items() if NEW in v]
        check("new code appears in one saved key only, once", hits == [KEY] and dump["local"][KEY].count(NEW) == 1, str(hits))
        check("old (starting) code not stored anywhere", not any("rift2026" in v for v in dump["local"].values()))
        check("nothing in sessionStorage", NEW not in json.dumps(dump["session"]))
        check("no console message contains a code", not any(NEW in l or NEW2 in l for l in logs))
        # Progress note
        await page.context.grant_permissions(["clipboard-read", "clipboard-write"])
        pn = page.get_by_role("button", name=re.compile("Copy Progress Note"))
        await pn.scroll_into_view_if_needed(); await pn.click(); await settle(page, 500)
        clip = await page.evaluate("() => navigator.clipboard.readText()")
        check("Progress Note has no code", clip and NEW not in clip and "rift2026" not in clip and "runner-build" not in clip, str(len(clip or "")))
        # Turn off clears the form
        await fill3(page, "aaaa", "bbbb", "cccc"); await press_change(page)
        await page.get_by_role("dialog").get_by_role("button", name="Turn off", exact=True).click(); await settle(page, 400)
        await unlock(page, NEW)
        check("Turn off then unlock: form starts empty, no message", await vals(page) == ["", "", ""] and await msg(page) is None)
        await close_settings(page)
        check("no console or page errors (part 1)", not errs, "; ".join(errs[:3]))

        # reload: old code fails, new works, still there after another reload
        await page.reload(wait_until="domcontentloaded"); await page.wait_for_timeout(3000)
        await open_settings(page)
        await page.get_by_role("button", name=re.compile("Teacher Tools")).first.click()
        inp = page.locator("input#teacher-code-input")
        await inp.fill("rift2026"); await inp.press("Enter"); await settle(page, 500)
        check("after reload the starting code no longer unlocks", "That code did not work." in await body(page) and "Teacher Mode on" not in await body(page))
        await inp.fill("runner-build"); await inp.press("Enter"); await settle(page, 500)
        t = await body(page)
        check("Builder code on a custom-code device: 'That code did not work.' and nothing opens", "That code did not work." in t and "Builder Mode on" not in t and "Teacher Mode on" not in t)
        await inp.fill(NEW.lower()); await inp.press("Enter"); await settle(page, 500)
        check("wrong capitals do not unlock", "That code did not work." in await body(page) and "Teacher Mode on" not in await body(page))
        await inp.fill(NEW); await inp.press("Enter"); await settle(page, 600)
        check("after reload the new code unlocks", "Teacher Mode on" in await body(page))
        check("after unlock with the new code the amber reminder is not shown", "This device still uses the starting teacher code" not in await body(page))
        # change again from the custom code
        await fill3(page, NEW, NEW2, NEW2); await press_change(page)
        m = await msg(page)
        check("custom to custom change works", m and "emerald" in m["cls"])
        await close_settings(page)
        await page.reload(wait_until="domcontentloaded"); await page.wait_for_timeout(3000)
        await open_settings(page); await unlock(page, NEW2)
        check("second reload: newest code still works", "Teacher Mode on" in await body(page))
        check("no console or page errors (part 2)", not errs, "; ".join(errs[:3]))
        await ctx.close()

        # starting-code device: Builder code opens Builder Mode
        errs2, logs2 = [], []
        ctx, page = await new_page(b, errs2, logs2)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(3000)
        await open_settings(page); await unlock(page, "runner-build")
        t = await body(page)
        check("starting-code device: Builder code still opens Builder Mode", "Builder Mode on" in t)
        check("Builder Mode shows the Teacher code panel and amber reminder", "Current teacher code" in t and "This device still uses the starting teacher code" in t)
        # padded entry still works for the starting code
        await ctx.close()

        # old save with an empty / invalid teacherCode falls back to the starting code
        ctx, page = await new_page(b, errs2, logs2)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(2500)
        await page.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'{\"settings\":{}}'); s.settings=s.settings||{}; s.settings.teacherCode='ab'; localStorage.setItem(k, JSON.stringify(s));}", KEY)
        await page.reload(wait_until="domcontentloaded"); await page.wait_for_timeout(2500)
        await open_settings(page); await unlock(page, "rift2026")
        check("saved code that is not 4 to 20 letters or numbers falls back to rift2026", "Teacher Mode on" in await body(page))
        # layout: every field and the button inside the viewport width, nothing clipped horizontally
        box = await page.evaluate("""() => { const ids = ['current-teacher-code-input','new-teacher-code-input','new-teacher-code-again-input'];
          const r = ids.map(i => document.getElementById(i).getBoundingClientRect());
          const btn = [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Change code').getBoundingClientRect();
          const modal = document.querySelector('[role=dialog]'); const mr = modal ? modal.getBoundingClientRect() : {left:0,right:innerWidth};
          return { fields: r.map(x => [Math.round(x.left), Math.round(x.right)]), btn: [Math.round(btn.left), Math.round(btn.right)], modal: [Math.round(mr.left), Math.round(mr.right)], vw: innerWidth }; }""")
        inside = all(f[0] >= box["modal"][0] - 1 and f[1] <= box["modal"][1] + 1 for f in box["fields"] + [box["btn"]])
        check("layout: fields and button inside the Settings panel width", inside, str(box))
        cb = page.get_by_role("button", name="Change code", exact=True)
        await cb.scroll_into_view_if_needed()
        vis = await page.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Change code').getBoundingClientRect(); return b.top >= 0 && b.bottom <= innerHeight; }""")
        check("layout: Change code button can be scrolled fully into view", vis)
        if SHOTS:
            await page.screenshot(path=f"{SHOTS}/s122_{W}_button.png")
        check("no console or page errors (part 3)", not errs2, "; ".join(errs2[:3]))
        await ctx.close()
        await b.close()

    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)} passed, {len(bad)} failed at {W}x{H}")
    sys.exit(1 if bad else 0)

asyncio.run(main())
