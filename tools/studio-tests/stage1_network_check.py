"""Stage 1 network check (IT proposal, "live browser check of the addresses").

Loads the built Studio game, plays into a level in tap mode, records every network
request host with the time it was made, and reports any host outside the Stage 1 list:
  - the page's own origin (stands in for jimmaoscott-lang.github.io)
  - fonts.googleapis.com
  - fonts.gstatic.com

Usage:
  python3 -I stage1_network_check.py [URL] [--expect-tap-only | --expect-mic] [--out FILE.json]

  URL               default http://localhost:8765/rift-runners-studio/
  (no mode flag)    baseline: just record and report. Use on a build without S-121.
  --expect-tap-only after S-121: Tap only mode is OFF by default (Mr. Scott, Dec 6), so this first turns
                    "Tap only mode (no microphone)" ON through the teacher lock (code via env
                    TEACHER_CODE, default rift2026), then reloads in the same browser profile. Only the
                    reloaded page is counted. Fails if any speech or Azure host is contacted, or any mic
                    text or SAY IT button is visible.
  --expect-mic      after S-121: a fresh browser with the default setting (OFF). Expects the speech worker
                    /health call and the SAY IT button (the mic works as before). No setup step.
  --out             write the full request log as JSON

Serve the built dist folder under /rift-runners-studio/ first, for example:
  mkdir -p /tmp/srv && ln -sfn <studio>/dist /tmp/srv/rift-runners-studio
  cd /tmp/srv && python3 -m http.server 9412
Do not run this from inside the Studio folder. Read only: it never writes to the Studio.

Exit code 0 if every host is allowed (and, with --tap-only, no mic UI is visible), else 1.
"""
import asyncio, json, os, re, sys, time
from urllib.parse import urlparse
from playwright.async_api import async_playwright

args = [a for a in sys.argv[1:] if not a.startswith("--")]
URL = args[0] if args else "http://localhost:8765/rift-runners-studio/"
EXPECT_TAP = "--expect-tap-only" in sys.argv
EXPECT_MIC = "--expect-mic" in sys.argv
OUT = None
if "--out" in sys.argv:
    OUT = sys.argv[sys.argv.index("--out") + 1]
    if OUT in args:
        args.remove(OUT)
        URL = args[0] if args else URL
CODE = os.environ.get("TEACHER_CODE", "rift2026")

ORIGIN_HOST = urlparse(URL).netloc
ALLOWED = {ORIGIN_HOST, "fonts.googleapis.com", "fonts.gstatic.com"}
SPEECH_HOSTS = ("workers.dev", "cognitive.microsoft.com", "speech.microsoft.com")

GET_CHOICES = r"""() => {
  const btn = [...document.querySelectorAll('button')].find(b => b.offsetParent && (b.getAttribute('aria-label')||'') === 'Sound 1');
  return !!btn;
}"""


class Log:
    def __init__(self):
        self.t0 = time.time()
        self.phase = "start"
        self.rows = []  # (t, phase, host, method, url, status/failure)

    def set_phase(self, name):
        self.phase = name
        print(f"[{time.time() - self.t0:6.1f}s] phase: {name}")

    def add(self, req):
        u = urlparse(req.url)
        if u.scheme in ("data", "blob", "about"):
            return
        self.rows.append({"t": round(time.time() - self.t0, 2), "phase": self.phase,
                          "host": u.netloc, "method": req.method, "path": u.path[:90], "result": "sent"})
        req._row = self.rows[-1]

    def result(self, req, text):
        row = getattr(req, "_row", None)
        if row is not None:
            row["result"] = text


async def click_text(page, text, exact=True, timeout=1500):
    loc = page.get_by_role("button", name=text, exact=exact)
    if await loc.count():
        try:
            await loc.first.click(timeout=timeout)
            return True
        except Exception:
            return False
    return False


async def set_tap_only(page, want_on):
    await click_text(page, "Settings")
    await page.wait_for_timeout(600)
    await page.get_by_role("button", name=re.compile("Teacher Tools")).first.click()
    inp = page.locator("input[type=password]").last
    await inp.fill(CODE)
    await inp.press("Enter")
    await page.wait_for_timeout(600)
    tog = page.get_by_role("button", name="Tap only mode (no microphone)")
    await tog.scroll_into_view_if_needed()
    if ((await tog.inner_text()).strip().lower() == "on") != want_on:
        await tog.click()
        await page.wait_for_timeout(500)
    await page.keyboard.press("Escape")
    await click_text(page, "Done")


async def mic_ui_visible(page):
    body = (await page.inner_text("body")).lower()
    # The Settings voice picker says "your recorded Azure voice library". That is our own recorded
    # audio clips (same origin), not the speech service, so it does not count as mic text.
    body = body.replace("recorded azure voice library", "recorded voice library")
    hits = [w for w in ("say it", "speak now", "starting mic", "mic check", "voice check:", "azure", "browser mic")
            if w in body]
    return hits


async def main():
    log = Log()
    failed_hosts = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome",
                                    args=["--autoplay-policy=no-user-gesture-required"])
        ctx = await b.new_context(viewport={"width": 1366, "height": 768})
        page = await ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("request", log.add)
        page.on("requestfinished", lambda r: log.result(r, "ok"))
        def on_fail(r):
            f = r.failure or "failed"
            log.result(r, f"FAILED: {f}")
            failed_hosts[urlparse(r.url).netloc] = f
        page.on("requestfailed", on_fail)

        if EXPECT_TAP:
            log.set_phase("setup: turn the setting on (requests here do not count)")
            await page.goto(URL, wait_until="domcontentloaded")
            await page.wait_for_timeout(2500)
            await set_tap_only(page, True)
            log.set_phase("reload with the setting on, saved on the device")
            await page.reload(wait_until="domcontentloaded")
            counted_from = len(log.rows)
        else:
            log.set_phase("title screen load")
            await page.goto(URL, wait_until="domcontentloaded")
            counted_from = 0
        await page.wait_for_timeout(5000)  # lets the on-load health check fire and time out (4 s)

        log.set_phase("title screen idle")
        await page.wait_for_timeout(1500)
        mic_hits_title = await mic_ui_visible(page)

        log.set_phase("open Settings")
        await click_text(page, "Settings")
        await page.wait_for_timeout(1200)
        mic_hits_settings = await mic_ui_visible(page)
        await page.keyboard.press("Escape")
        await click_text(page, "Done")
        await page.wait_for_timeout(500)

        log.set_phase("start level (Jump Straight to Battle)")
        await click_text(page, "Jump Straight to Battle")
        await page.wait_for_timeout(2500)
        for name in ("Skip",):
            await click_text(page, name)
            await page.wait_for_timeout(800)
        st = page.get_by_role("button", name="Skip tutorial")
        if await st.count():
            await st.first.click()
            await page.wait_for_timeout(800)
            await click_text(page, "Yes, skip")
            await page.wait_for_timeout(800)
        await page.wait_for_timeout(1500)
        await click_text(page, "Skip")

        log.set_phase("in level, reading by tapping")
        forged = 0
        mic_hits_battle = []
        t_end = time.time() + 40
        while time.time() < t_end and forged < 4:
            for t in ("Got it", "Continue", "Close", "OK", "Keep going", "Back to battle", "Resume"):
                if await click_text(page, t):
                    await page.wait_for_timeout(300)
            if await page.evaluate(GET_CHOICES):
                if not mic_hits_battle:
                    mic_hits_battle = await mic_ui_visible(page)
                await click_text(page, "Sound 1")
                await page.wait_for_timeout(1500)
                fb = page.locator("button").filter(has_text=re.compile(r"^\s*Forge"))
                if await fb.count() and not await fb.first.is_disabled():
                    await fb.first.click()
                    forged += 1
                await page.wait_for_timeout(900)
            else:
                await page.wait_for_timeout(500)
        # also tap "hear the word" once (audio clip fetches stay on our own origin)
        await page.keyboard.press("h")
        await page.wait_for_timeout(1500)
        await page.screenshot(path="/tmp/stage1_network_check_battle.png")
        await b.close()

    counted = log.rows[counted_from:]
    hosts = {}
    for r in counted:
        h = hosts.setdefault(r["host"], {"count": 0, "first_t": r["t"], "first_phase": r["phase"],
                                         "sample": r["path"], "failed": 0})
        h["count"] += 1
        if str(r["result"]).startswith("FAILED"):
            h["failed"] += 1

    print("\n=== hosts contacted (counted part of the run) ===")
    bad = []
    for host, h in sorted(hosts.items(), key=lambda kv: kv[1]["first_t"]):
        tag = "allowed" if host in ALLOWED else "NOT ON STAGE 1 LIST"
        if host not in ALLOWED:
            bad.append(host)
        note = f", {h['failed']} failed" if h["failed"] else ""
        print(f"  {host:55s} {tag:22s} {h['count']:4d} requests, first at {h['first_t']}s "
              f"({h['first_phase']}), e.g. {h['sample']}{note}")

    print("\n=== failed requests, by cause ===")
    any_fail = False
    for r in counted:
        if str(r["result"]).startswith("FAILED"):
            any_fail = True
            print(f"  t={r['t']}s {r['host']}{r['path']}  {r['result']}")
    if not any_fail:
        print("  none")
    print("  Note: a failure with net::ERR_TUNNEL_CONNECTION_FAILED, ERR_PROXY or ERR_CERT_* means the")
    print("  container's network blocked the host. The game still MADE the request. Requests the game")
    print("  never made do not appear in this list at all.")

    speech_rows = [r for r in counted if any(s in r["host"] for s in SPEECH_HOSTS)]
    print("\n=== speech worker / Azure requests ===")
    if speech_rows:
        for r in speech_rows:
            print(f"  t={r['t']}s [{r['phase']}] {r['method']} {r['host']}{r['path']} -> {r['result']}")
    else:
        print("  none")

    print("\n=== mic UI visible text hits ===")
    print("  title:", mic_hits_title, "| settings:", mic_hits_settings, "| in level:", mic_hits_battle)
    print("  words forged by tapping:", forged, "| page errors:", errs[:3])

    ok = not bad
    if EXPECT_TAP:
        ok = ok and not speech_rows and not (mic_hits_title or mic_hits_settings or mic_hits_battle) and forged > 0
    if EXPECT_MIC:
        health = [r for r in speech_rows if r["path"].endswith("/health")]
        other_bad = [h for h in bad if not any(x in h for x in SPEECH_HOSTS)]
        ok = bool(health) and "say it" in mic_hits_battle and forged > 0 and not other_bad
        print("  expect-mic: /health seen:", bool(health), "| SAY IT shown in level:", "say it" in mic_hits_battle)
    print("\nRESULT:", "PASS" if ok else "FAIL")
    if OUT:
        json.dump({"url": URL, "expect_tap": EXPECT_TAP, "expect_mic": EXPECT_MIC, "rows": log.rows, "counted_from": counted_from,
                   "hosts": hosts, "bad_hosts": bad}, open(OUT, "w"), indent=1)
    sys.exit(0 if ok else 1)


asyncio.run(main())
