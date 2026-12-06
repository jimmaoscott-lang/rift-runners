"""S-121 check: Tap only mode (no microphone). Usage: python3 -I s121_check.py URL WIDTH HEIGHT
Serve the built dist under /rift-runners-studio/ first. Runs in a fresh browser each scenario.

Scenarios:
  A  fresh browser: mic and speech engine hooks never called, no speech-host request, no mic UI,
     tutorial step 6 shows the tap only text with no narration, Level 1 played by tapping
     (right answers), no console errors or page errors.
  B  old save with no tapOnlyMode loads ON, and the Teacher Note lists "Tap only mode (no microphone)".
  C  teacher turns it OFF (no reload): one /health request, SAY IT back, Voice Verification back,
     SAY IT really calls getUserMedia / SpeechRecognition (positive control for the hooks).
     Then ON again (no reload): SAY IT gone, mic tracks ended, no further speech request.
  D  OFF saved on the device survives a reload, and step 6 shows the original text.
Headless limits: the container proxy blocks the speech worker, so with OFF the game falls back to the
Chrome engine (SAY IT still shows). A fake microphone is used for the positive control.
"""
import asyncio, json, re, sys
from playwright.async_api import async_playwright

URL = sys.argv[1]
W, H = int(sys.argv[2]), int(sys.argv[3])
KEY = "rift_runners_gemini_w1l1_v1"
CODE = "rift2026"

HOOKS = r"""
(() => {
  window.__mic = { gum: 0, rec: 0, recStart: 0, tts: 0, audioStart: 0, media: 0, streams: [], speechReq: [] };
  const md = navigator.mediaDevices;
  if (md && md.getUserMedia) {
    const orig = md.getUserMedia.bind(md);
    md.getUserMedia = async (...a) => { window.__mic.gum++; const s = await orig(...a); window.__mic.streams.push(s); return s; };
  }
  const hookRec = (name) => {
    const O = window[name];
    if (!O) return;
    window[name] = function (...a) {
      window.__mic.rec++;
      const r = new O(...a);
      const st = r.start.bind(r);
      r.start = (...b) => { window.__mic.recStart++; return st(...b); };
      return r;
    };
    window[name].prototype = O.prototype;
  };
  hookRec('SpeechRecognition'); hookRec('webkitSpeechRecognition');
  if (window.speechSynthesis) {
    const sp = window.speechSynthesis.speak.bind(window.speechSynthesis);
    window.speechSynthesis.speak = (u) => { window.__mic.tts++; return sp(u); };
  }
  const as = AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start = function (...a) { window.__mic.audioStart++; return as.apply(this, a); };
  const pl = HTMLMediaElement.prototype.play;
  HTMLMediaElement.prototype.play = function (...a) { window.__mic.media++; return pl.apply(this, a); };
  const of = window.fetch;
  window.fetch = function (u, ...a) { try { const s = String(u && u.url || u); if (/workers\.dev|\/api\/speech|cognitive|speech\.microsoft/.test(s)) window.__mic.speechReq.push(s); } catch (e) {} return of.call(this, u, ...a); };
  const ox = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (m, u, ...a) { try { if (/workers\.dev|\/api\/speech/.test(String(u))) window.__mic.speechReq.push(String(u)); } catch (e) {} return ox.call(this, m, u, ...a); };
})();
"""

GET_STATE = r"""() => {
  const btn = [...document.querySelectorAll('button')].find(b => b.offsetParent && (b.getAttribute('aria-label')||'') === 'Sound 1');
  if (!btn) return null;
  const key = Object.keys(btn).find(k => k.startsWith('__reactFiber'));
  let f = btn[key], word = null, choices = null;
  while (f && !(word && choices)) {
    let h = f.memoizedState, n = 0;
    while (h && n < 200) {
      const v = h.memoizedState;
      const c = Array.isArray(v) ? v[0] : v;
      if (!word && c && typeof c === 'object' && !Array.isArray(c) && typeof c.w === 'string' && (c.kind === 'real' || c.kind === 'rune') && Array.isArray(c.options)) word = c.w;
      if (!choices && Array.isArray(v) && v.length >= 2 && v.length <= 4 && v.every(x => typeof x === 'string')) choices = v;
      h = h.next; n++;
    }
    const pr = f.memoizedProps || {};
    for (const k in pr) { const c = pr[k]; if (!word && c && typeof c === 'object' && typeof c.w === 'string' && (c.kind === 'real' || c.kind === 'rune') && Array.isArray(c.options)) word = c.w; }
    f = f.return;
  }
  return { word, choices };
}"""

async def fake_worker(route):
    """Pretend the speech worker answers /health (the container proxy blocks the real one)."""
    if route.request.url.endswith("/health"):
        await route.fulfill(status=200, content_type="application/json", headers={"access-control-allow-origin": "*"}, body='{"ok":true,"region":"test"}')
    else:
        await route.abort()

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))

async def btn(page, name, exact=True, timeout=1500):
    loc = page.get_by_role("button", name=name, exact=exact)
    if await loc.count():
        try:
            await loc.first.click(timeout=timeout); return True
        except Exception:
            return False
    return False

async def body(page):
    return (await page.inner_text("body"))

async def new_page(b, errs, init_storage=None):
    ctx = await b.new_context(viewport={"width": W, "height": H})
    await ctx.add_init_script(HOOKS)
    if init_storage is not None:
        await ctx.add_init_script("if(!sessionStorage.getItem('__seeded')){sessionStorage.setItem('__seeded','1');localStorage.setItem(%s,%s);}" % (json.dumps(KEY), json.dumps(init_storage)))
    page = await ctx.new_page()
    page.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    def on_console(m):
        loc = (m.location or {}).get("url", "")
        # Noise that only exists in this test setup: no favicon on the local server, the local-only
        # /api/speech path, and the container proxy refusing the speech worker.
        if "favicon.ico" in loc or "/api/speech/" in loc or "workers.dev" in loc:
            return
        if m.type == "error":
            errs.append("console.error: " + m.text + " @" + (m.location or {}).get("url", ""))
    page.on("console", on_console)
    reqs = []
    page.on("request", lambda r: reqs.append(r.url))
    page._reqs = reqs
    return ctx, page

def speech_reqs(page):
    """Requests to the speech worker or Azure. The localhost-only /api/speech path is the dev server's own
    proxy route; it does not exist on GitHub Pages, so it is listed apart (local_api_reqs)."""
    return [u for u in page._reqs if re.search(r"workers\.dev|cognitive|speech\.microsoft", u)]

def local_api_reqs(page):
    return [u for u in page._reqs if "/api/speech" in u]

async def mic(page):
    return await page.evaluate("() => { const m = window.__mic; return { gum: m.gum, rec: m.rec, recStart: m.recStart, tts: m.tts, audioStart: m.audioStart, media: m.media, speechReq: m.speechReq.length, live: m.streams.reduce((n,s)=>n+s.getTracks().filter(t=>t.readyState==='live').length,0), tracks: m.streams.reduce((n,s)=>n+s.getTracks().length,0) } }")

async def open_settings(page):
    await btn(page, "Settings"); await page.wait_for_timeout(700)

async def close_settings(page):
    await page.keyboard.press("Escape")
    await btn(page, "Done"); await page.wait_for_timeout(400)

async def unlock(page, code=CODE):
    tt = page.get_by_role("button", name=re.compile("Teacher Tools"))
    if not await tt.count():
        return  # Teacher Mode is already on in this page session
    await tt.first.click()
    inp = page.locator("input#teacher-code-input")
    await inp.fill(code); await inp.press("Enter"); await page.wait_for_timeout(600)

async def start_level(page):
    await btn(page, "Jump Straight to Battle"); await page.wait_for_timeout(2500)
    await btn(page, "Skip"); await page.wait_for_timeout(800)

async def skip_tutorial(page):
    for _ in range(6):
        st = page.get_by_role("button", name="Skip tutorial")
        if not await st.count():
            break
        try:
            await st.first.click(timeout=1500)
        except Exception:
            pass
        await page.wait_for_timeout(800)
        await btn(page, "Yes, skip"); await page.wait_for_timeout(1000)

async def go_to_step6(page):
    """Click through tutorial steps 1 to 5. Returns the text shown on step 6."""
    for _ in range(40):
        t = await body(page)
        m = re.search(r"STEP (\d+) OF", t, re.I)
        if m and int(m.group(1)) >= 6:
            return t
        if not await btn(page, "Next"):
            await page.wait_for_timeout(400)
    return await body(page)

async def tap_words(page, n):
    forged = 0
    for _ in range(n * 6):
        if forged >= n: break
        for t in ("Got it", "Continue", "Close", "OK", "Keep going", "Back to battle", "Resume"):
            if await btn(page, t, timeout=500): await page.wait_for_timeout(250)
        st = await page.evaluate(GET_STATE)
        if not st or not st.get("word") or not st.get("choices"):
            await page.wait_for_timeout(500); continue
        word, ch = st["word"], st["choices"]
        idx = ch.index(word) if word in ch else 0
        await btn(page, f"Sound {idx+1}", timeout=800); await page.wait_for_timeout(500)
        fb = page.locator("button").filter(has_text=re.compile(r"^\s*Forge"))
        if await fb.count() and not await fb.first.is_disabled():
            await fb.first.click(); forged += 1
        await page.wait_for_timeout(1100)
    return forged

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome",
            args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])

        # ---- A fresh browser
        errs = []
        ctx, page = await new_page(b, errs)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(6000)
        t = (await body(page)).lower()
        check("A title: no mic words", not any(w in t for w in ("browser mic", "azure ready", "checking...")), t[:0])
        await open_settings(page)
        t = (await body(page)).lower().replace("recorded azure voice library", "")
        check("A settings (student): no Voice Verification section, no mic words", await page.locator("h3", has_text="Voice Verification").count() == 0 and "azure" not in t and "browser mic" not in t)
        await close_settings(page)
        await start_level(page)
        t = await go_to_step6(page)
        a0 = await mic(page)
        await page.wait_for_timeout(2500)
        a1 = await mic(page)
        check("A tutorial step 6 text", "Read the word. Tap the sound that matches it, then press Forge." in t and "Say It" not in t, t[t.find("STEP"):t.find("STEP")+140].replace("\n", " | "))
        check("A tutorial step 6 silent (no clip, no computer voice) while shown", a1["audioStart"] == a0["audioStart"] and a1["tts"] == a0["tts"] and a1["media"] == a0["media"], f"{a0} -> {a1}")
        # hear-again button does nothing on step 6
        await page.get_by_role("button", name="Hear this step again").click(); await page.wait_for_timeout(1200)
        a2 = await mic(page)
        check("A 'Hear this step again' silent on step 6", a2["audioStart"] == a1["audioStart"] and a2["tts"] == a1["tts"], f"{a1} -> {a2}")
        forged = await tap_words(page, 1)
        body_t = (await body(page))
        # finish tutorial (skip) then play
        await skip_tutorial(page)
        forged += await tap_words(page, 8)
        bt = (await body(page)).lower()
        check("A level: no SAY IT, no Voice check line, no 'tap mode active'", "say it" not in bt and "voice check" not in bt and "tap mode active" not in bt)
        await page.keyboard.press("m"); await page.wait_for_timeout(600)
        m = await mic(page)
        check("A M key does nothing; getUserMedia, SpeechRecognition, rec.start never called", m["gum"] == 0 and m["rec"] == 0 and m["recStart"] == 0, str(m))
        check("A no speech request in page hooks or network (worker, Azure, local /api/speech)", m["speechReq"] == 0 and not speech_reqs(page) and not local_api_reqs(page), str(speech_reqs(page) + local_api_reqs(page)))
        check("A level 1 played by tapping", forged >= 6, f"{forged} words forged")
        check("A no console or page errors", not errs, "; ".join(errs[:3]))
        await ctx.close()

        # ---- B old save (no tapOnlyMode)
        errs = []
        old = json.dumps({"bestStars": 0, "wins": 0, "settings": {"font": "lexend", "textSize": "normal", "spanish": False, "speakFirst": 0, "speakRunes": True, "difficulty": "normal", "teacherCode": "rift2026"}})
        ctx, page = await new_page(b, errs, init_storage=old)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(5500)
        saved = await page.evaluate("(k)=>JSON.parse(localStorage.getItem(k)||'{}')", KEY)
        check("B old save: no tapOnlyMode in the saved blob to begin with", "tapOnlyMode" not in (saved.get("settings") or {}), json.dumps(saved.get("settings"))[:100])
        check("B old save: no speech request", not speech_reqs(page) and not local_api_reqs(page) and (await mic(page))["speechReq"] == 0, str(speech_reqs(page)))
        await open_settings(page); await unlock(page)
        tog = page.get_by_role("button", name="Tap only mode (no microphone)")
        check("B old save loads with the toggle On", (await tog.inner_text()).strip() == "On")
        check("B hidden-note shown under toggle", "Microphone settings are hidden while Tap only mode is on." in await body(page))
        check("B Progress Note (Settings) lists the setting", await note_has(page, "Tap only mode (no microphone)"))
        check("B no console errors", not errs, "; ".join(errs[:3]))
        await ctx.close()

        # ---- C turn OFF then ON, no reload
        errs = []
        ctx, page = await new_page(b, errs)
        # Pretend the speech worker answers (the container proxy blocks it), so the Azure path is live.
        await page.route(re.compile(r"https://rift-runners-speech\.jimmaoscott\.workers\.dev/.*"), fake_worker)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(5500)
        n0 = len(speech_reqs(page))
        await open_settings(page); await unlock(page)
        tog = page.get_by_role("button", name="Tap only mode (no microphone)")
        await tog.scroll_into_view_if_needed(); await tog.click(); await page.wait_for_timeout(900)
        health = [u for u in speech_reqs(page) if u.endswith("/health")]
        check("C OFF: exactly one /health request to the speech worker, made without reload", len(speech_reqs(page)) - n0 == 1 and len(health) == 1, str(speech_reqs(page)))
        t = await body(page)
        check("C OFF: Voice Verification section back (Speak First Tries, Spoken Runes)", "Speak First Tries" in t and "Spoken Runes" in t and "Microphone settings are hidden" not in t)
        check("C OFF: Progress Note no longer lists tap only", not await note_has(page, "Tap only mode (no microphone)"))
        await close_settings(page)
        await start_level(page)
        await skip_tutorial(page)
        t = (await body(page)).lower()
        check("C OFF: SAY IT and Voice check line in the level", "say it" in t and "voice check:" in t)
        # positive control: pressing SAY IT reaches the mic / speech engine
        say = page.locator("button").filter(has_text=re.compile(r"SAY IT", re.I))
        await say.first.click(timeout=3000); await page.wait_for_timeout(1500)
        m = await mic(page)
        check("C OFF positive control: SAY IT reaches getUserMedia and a live fake mic stream (hooks work)", m["gum"] >= 1 and m["live"] >= 1, str(m))
        await page.keyboard.press("m"); await page.wait_for_timeout(300)
        # open Settings inside the battle and turn ON
        opened = False
        for nm in ("Settings", "Open settings", "Voice"):
            if await btn(page, nm, exact=False): opened = True; break
        if not opened:
            print("battle buttons:", await page.eval_on_selector_all("button", "els=>els.filter(e=>e.offsetParent).map(e=>(e.getAttribute('aria-label')||e.innerText||'').trim().slice(0,30))"))
        await page.wait_for_timeout(800)
        if opened:
            await unlock(page)
            tog = page.get_by_role("button", name="Tap only mode (no microphone)")
            await tog.scroll_into_view_if_needed(); await tog.click(); await page.wait_for_timeout(800)
            before = len(speech_reqs(page))
            await close_settings(page); await page.wait_for_timeout(800)
            t = (await body(page)).lower()
            i = t.find("say it")
            check("C ON again in battle (no reload): SAY IT and Voice check gone", "say it" not in t and "voice check" not in t, t[max(0,i-60):i+60].replace("\n"," | ") if i >= 0 else "")
            m = await mic(page)
            check("C ON again: no live microphone tracks", m["live"] == 0, str(m))
            check("C ON again: no new speech request", len(speech_reqs(page)) == before)
        else:
            check("C found a Settings button inside the battle", False)
        check("C no console or page errors", not errs, "; ".join(errs[:3]))
        # D reload keeps OFF? (turn off again through UI and reload)
        await ctx.close()

        errs = []
        ctx, page = await new_page(b, errs)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(5000)
        await open_settings(page); await unlock(page)
        tog = page.get_by_role("button", name="Tap only mode (no microphone)")
        await tog.scroll_into_view_if_needed(); await tog.click(); await page.wait_for_timeout(500)
        await close_settings(page)
        await page.reload(wait_until="domcontentloaded"); await page.wait_for_timeout(5500)
        check("D after reload OFF is kept and the health check runs", any(u.endswith("/health") for u in speech_reqs(page)[-2:]) or (await mic(page))["speechReq"] >= 1)
        await start_level(page)
        t = await go_to_step6(page)
        check("D OFF: tutorial step 6 shows the original text", "Press Say It and read the word out loud. Or tap each sound, then press Forge." in t, t[t.find("STEP"):t.find("STEP")+140].replace("\n", " | "))
        check("D no console or page errors", not errs, "; ".join(errs[:3]))
        await ctx.close()

        # ---- E microphone tester running in Settings when the teacher turns it ON
        errs = []
        ctx, page = await new_page(b, errs)
        await page.route(re.compile(r"https://rift-runners-speech\.jimmaoscott\.workers\.dev/.*"), fake_worker)
        await page.goto(URL, wait_until="domcontentloaded"); await page.wait_for_timeout(5000)
        await open_settings(page); await unlock(page)
        tog = page.get_by_role("button", name="Tap only mode (no microphone)")
        await tog.scroll_into_view_if_needed(); await tog.click(); await page.wait_for_timeout(1200)
        test = page.get_by_role("button", name=re.compile(r'^Test "'))
        await test.first.scroll_into_view_if_needed(); await test.first.click(); await page.wait_for_timeout(1500)
        m = await mic(page)
        listening = await page.get_by_role("button", name=re.compile(r"^Listening \(")).count()
        check("E tester running with the setting OFF (live mic stream, button says Listening)", m["live"] >= 1 and listening == 1, str(m))
        tog = page.get_by_role("button", name="Tap only mode (no microphone)")
        await tog.scroll_into_view_if_needed(); await tog.click(); await page.wait_for_timeout(1500)
        m = await mic(page)
        t = await body(page)
        check("E ON while tester runs: microphone released, tester gone, no result text left", m["live"] == 0 and "Listening (" not in t and "MISS on" not in t and "PASS on" not in t, str(m))
        await tog.click(); await page.wait_for_timeout(800)  # OFF again
        t = await body(page)
        check("E OFF again: tester is idle and shows no stale message", "Listening (" not in t and "MISS on" not in t and 'Listening... Say' not in t)
        check("E no console or page errors", not errs, "; ".join(errs[:3]))
        await ctx.close()
        await b.close()

    bad = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(bad)} passed, {len(bad)} failed at {W}x{H}")
    sys.exit(1 if bad else 0)

async def note_has(page, text):
    btnc = page.get_by_role("button", name=re.compile("Copy Progress Note"))
    if not await btnc.count():
        return None
    await page.context.grant_permissions(["clipboard-read", "clipboard-write"])
    await btnc.first.scroll_into_view_if_needed(); await btnc.first.click(); await page.wait_for_timeout(500)
    try:
        clip = await page.evaluate("() => navigator.clipboard.readText()")
    except Exception:
        return None
    return text in clip

asyncio.run(main())
