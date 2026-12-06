"""S-112 / S-113 browser test (Claude side). Real Web Workers in headless Chrome, the real Power Plan panel.

Usage (from any folder; Playwright for Python and /usr/bin/google-chrome needed):
  python3 -I s112_s113_panel_test.py SERVE_ROOT TESTS [CORES]
    SERVE_ROOT  a folder that holds rift-runners-studio/ (a built dist copied there)
    TESTS       comma list of: single (3 runs), alarm, stop, close, batch, tick, hooks, savefail, lab
    CORES       value to report as navigator.hardwareConcurrency (default: the real one)
Prints one JSON line per check. The Power Plan result hash is the whole saved result without id,
createdAt and elapsedMs, hashed like tools/studio-tests/pp_cell_await.mts does, so it can be compared
with the Node hash. Serves on a random port above 9000.
"""
import asyncio, json, random, re, sys, threading, time, functools, http.server, socketserver
from playwright.async_api import async_playwright

PP_KEY = "rift_runners_lab_power_plan_v1_s100"
BATCH_KEY = "rift_runners_lab_power_plan_batch_v1_s100"

def serve(root):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k):
            pass
    handler = functools.partial(Quiet, directory=root)
    for _ in range(50):
        port = random.randint(9100, 9900)
        try:
            srv = socketserver.ThreadingTCPServer(("127.0.0.1", port), handler)
            break
        except OSError:
            continue
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, port

HOOKS = r"""
(() => {
  const W = window.Worker;
  window.__w = { created: 0, terminated: 0, alive: new Set() };
  window.Worker = function (u, o) {
    const w = new W(u, o); window.__w.created++; window.__w.alive.add(w);
    const t = w.terminate.bind(w);
    w.terminate = () => { if (window.__w.alive.delete(w)) window.__w.terminated++; t(); };
    return w;
  };
  window.Worker.prototype = W.prototype;
  // Web Lock and wake lock hooks. Calls are logged; a fake wake lock is used when the browser refuses.
  window.__keep = { lockRequests: [], lockReleased: 0, wakeRequests: 0, wakeReleased: 0, sentinels: [] };
  if (navigator.locks && navigator.locks.request) {
    const real = navigator.locks.request.bind(navigator.locks);
    navigator.locks.request = (name, a, b) => {
      const opts = typeof a === 'function' ? undefined : a; const cb = typeof a === 'function' ? a : b;
      window.__keep.lockRequests.push({ name, mode: opts && opts.mode });
      const wrapped = (lock) => { const p = cb(lock); Promise.resolve(p).then(() => window.__keep.lockReleased++); return p; };
      return opts ? real(name, opts, wrapped) : real(name, wrapped);
    };
  }
  const makeSentinel = () => {
    const s = { released: false, type: 'screen', release() { if (!s.released) { s.released = true; window.__keep.wakeReleased++; } return Promise.resolve(); } };
    window.__keep.sentinels.push(s); return s;
  };
  const fake = { request: async (type) => { window.__keep.wakeRequests++; return makeSentinel(); } };
  Object.defineProperty(navigator, 'wakeLock', { configurable: true, get: () => fake });
  // Storage failure switch: window.__failSave = true makes saving the Power Plan results throw.
  const set = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k, v) {
    if (window.__failSave && k === 'rift_runners_lab_power_plan_v1_s100') throw new DOMException('full', 'QuotaExceededError');
    return set.call(this, k, v);
  };
})();
"""

SHA = """async () => {
  const runs = JSON.parse(localStorage.getItem('%s') || '[]'); if (!runs.length) return { n: 0 };
  const r = runs[0]; delete r.id; delete r.createdAt; delete r.elapsedMs;
  const t = JSON.stringify(r); const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return { n: runs.length, sha: [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 16),
    scale: r.balanceScale, lab: [r.labWinRate, r.labAnchorPct], any: r.anyPlanWinRate, level: r.levelId, diff: r.difficulty };
}""" % PP_KEY

def out(**kw):
    print(json.dumps(kw), flush=True)

async def open_page(browser, url, cores):
    ctx = await browser.new_context(viewport={"width": 1366, "height": 768})
    await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
    if cores:
        await ctx.add_init_script(f"Object.defineProperty(navigator,'hardwareConcurrency',{{get:()=>{cores}}})")
    await ctx.add_init_script(HOOKS)
    pg = await ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.on("console", lambda m: m.type == "error" and errs.append("console: " + m.text))
    pg.errs = errs
    await pg.goto(url, wait_until="networkidle")
    return pg

async def open_lab(pg):
    s = pg.locator('button[aria-label="Open Settings"]')
    if await s.count(): await s.first.click()
    else: await pg.locator("button", has_text=re.compile(r"Settings")).first.click()
    await pg.wait_for_timeout(500)
    await pg.get_by_role("button", name=re.compile("Teacher Tools")).first.click(); await pg.wait_for_timeout(300)
    i = pg.locator("input[type=password], input[type=text]").last; await i.fill("runner-build"); await i.press("Enter"); await pg.wait_for_timeout(500)
    for nm in ("^(Done|Close|Save.*|Back.*)$", "Close"):
        l = pg.get_by_role("button", name=re.compile(nm))
        if await l.count(): await l.last.click(); await pg.wait_for_timeout(500); break
    await pg.get_by_role("button", name="Balance Lab", exact=True).first.click(); await pg.wait_for_timeout(600)

async def to_power_plan(pg):
    await pg.get_by_role("button", name="Power Plan", exact=True).click(); await pg.wait_for_timeout(400)

async def choose(pg, level, diff):
    await pg.locator("select:has(option[value='w8-l1'])").select_option(level)
    await pg.locator("select:has(option[value='expert'])").last.select_option(diff)
    await pg.wait_for_timeout(200)

BTN = {"tune": "Tune to ramp", "all": "Run", "no_rail": "Without Rail Turret", "no_flame": "Without Flamethrower", "control": "Control (no Archer)"}

async def wait_idle(pg, timeout=900):
    t = time.time()
    while time.time() - t < timeout:
        if await pg.get_by_role("button", name="Stop", exact=True).count() == 0:
            return time.time() - t
        await pg.wait_for_timeout(500)
    raise RuntimeError("timeout")

async def start(pg, mode):
    nm = BTN.get(mode)
    if mode == "no_newest":
        await pg.get_by_role("button", name=re.compile(r"^Without (?!Rail|Flame)")).first.click()
    else:
        await pg.get_by_role("button", name=nm, exact=True).click()

async def run_cell(pg, level, diff, mode, tag):
    await choose(pg, level, diff)
    t0 = time.time()
    await start(pg, mode)
    await pg.wait_for_timeout(800)
    cores_txt = await pg.evaluate("() => { const m = document.body.innerText.match(/Using (\\d+) cores?/); return m ? m[0] : null }")
    await wait_idle(pg)
    secs = time.time() - t0
    r = await pg.evaluate(SHA)
    alive = await pg.evaluate("() => window.__w.alive.size")
    await pg.get_by_role("button", name=re.compile("Copy results")).click(); await pg.wait_for_timeout(400)
    clip = await pg.evaluate("() => navigator.clipboard.readText()")
    import hashlib
    out(test=tag, run_mode=mode, seconds=round(secs, 1), cores_shown=cores_txt, workers_alive_after=alive,
        copy_sha=hashlib.sha256(clip.encode()).hexdigest()[:16], errors=pg.errs[:3], **r)
    return r

async def main():
    root, tests = sys.argv[1], sys.argv[2].split(",")
    cores = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    srv, port = serve(root)
    url = f"http://127.0.0.1:{port}/rift-runners-studio/"
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh():
            pg = await open_page(browser, url, cores); await open_lab(pg); await to_power_plan(pg); return pg
        if "single" in tests:
            pg = await fresh()
            await run_cell(pg, "w8-l1", "hard", "tune", "single")
            await run_cell(pg, "w4-l1", "expert", "tune", "single")
            await pg.context.close()
        if "alarm" in tests:
            pg = await fresh()
            await run_cell(pg, "w8-l1", "hard", "no_newest", "alarm")
            await pg.context.close()
        if "stop" in tests:
            pg = await fresh()
            await choose(pg, "w8-l1", "hard")
            before = await pg.evaluate(SHA)
            await start(pg, "tune"); await pg.wait_for_timeout(6000)
            alive_running = await pg.evaluate("() => window.__w.alive.size")
            await pg.get_by_role("button", name="Stop", exact=True).click(); await pg.wait_for_timeout(1500)
            after = await pg.evaluate(SHA)
            alive = await pg.evaluate("() => window.__w.alive.size")
            idle = await pg.get_by_role("button", name="Run", exact=True).count()
            await pg.wait_for_timeout(8000)   # a stopped run must not save later
            later = await pg.evaluate(SHA)
            body = await pg.inner_text("body")
            out(test="stop", saved_before=before.get("n", 0), saved_after=after.get("n", 0), saved_8s_later=later.get("n", 0),
                workers_alive_while_running=alive_running, workers_alive_after_stop=alive, run_button_back=bool(idle),
                shows_stopped="Stopped early" in body, error_shown=("encountered an error" in body or "stopped" in body.lower().replace("stopped early", "")), errors=pg.errs[:3])
            await pg.context.close()
        if "close" in tests:
            pg = await fresh()
            await choose(pg, "w8-l1", "hard")
            await start(pg, "tune"); await pg.wait_for_timeout(5000)
            alive_running = await pg.evaluate("() => window.__w.alive.size")
            await pg.get_by_role("button", name="Close", exact=True).click(); await pg.wait_for_timeout(1500)
            alive = await pg.evaluate("() => window.__w.alive.size")
            c = await pg.evaluate("() => [window.__w.created, window.__w.terminated]")
            await pg.wait_for_timeout(6000)
            runs = await pg.evaluate("() => (JSON.parse(localStorage.getItem('%s')||'[]')).length" % PP_KEY)
            out(test="close", alive_while_running=alive_running, alive_after_close=alive, created_terminated=c, runs_saved=runs, errors=pg.errs[:3])
            await pg.context.close()
        if "batch" in tests:
            pg = await fresh()
            await pg.get_by_role("button", name="Run all Worlds 5 to 8", exact=True).click()
            await pg.wait_for_timeout(1500)
            cores_txt = await pg.evaluate("() => { const m = document.body.innerText.match(/Using (\\d+) cores?/); return m ? m[0] : null }")
            t = time.time()
            while time.time() - t < 900:
                n = await pg.evaluate("() => (JSON.parse(localStorage.getItem('%s')||'{}').completedStepKeys||[]).length" % BATCH_KEY)
                if n >= 1: break
                await pg.wait_for_timeout(1000)
            created1 = await pg.evaluate("() => window.__w.created")
            await pg.get_by_role("button", name="Stop", exact=True).click(); await pg.wait_for_timeout(1500)
            st1 = await pg.evaluate("() => JSON.parse(localStorage.getItem('%s'))" % BATCH_KEY)
            runs1 = await pg.evaluate("() => JSON.parse(localStorage.getItem('%s')).map(r=>[r.levelId,r.difficulty,r.mode,r.balanceScale])" % PP_KEY)
            alive = await pg.evaluate("() => window.__w.alive.size")
            resume = await pg.get_by_role("button", name=re.compile(r"^Resume Worlds 5 to 8")).count()
            out(test="batch_stop", using=cores_txt, steps_saved=st1["completedStepKeys"], tuned=st1["tunedScales"], runs=runs1, workers_alive_after_stop=alive, resume_button=resume, workers_created_first_step=created1)
            await pg.get_by_role("button", name=re.compile(r"^Resume Worlds 5 to 8")).click()
            t = time.time()
            while time.time() - t < 900:
                n = await pg.evaluate("() => (JSON.parse(localStorage.getItem('%s')||'{}').completedStepKeys||[]).length" % BATCH_KEY)
                if n >= 2: break
                await pg.wait_for_timeout(1000)
            await pg.get_by_role("button", name="Stop", exact=True).click(); await pg.wait_for_timeout(1000)
            st2 = await pg.evaluate("() => JSON.parse(localStorage.getItem('%s'))" % BATCH_KEY)
            runs2 = await pg.evaluate("() => JSON.parse(localStorage.getItem('%s')).map(r=>[r.levelId,r.difficulty,r.mode,r.balanceScale])" % PP_KEY)
            alive = await pg.evaluate("() => window.__w.alive.size")
            out(test="batch_resume", steps_saved=st2["completedStepKeys"], tuned=st2["tunedScales"], runs=runs2, workers_alive_after_stop=alive, errors=pg.errs[:3])
            await pg.context.close()
        if "tick" in tests:
            pg = await fresh()
            await choose(pg, "w8-l1", "hard")
            await start(pg, "tune"); await pg.wait_for_timeout(500)
            vals = []
            for _ in range(60):
                v = await pg.evaluate("() => { const m = document.body.innerText.match(/(\\d+\\.\\d)s/); return m ? m[1] : null }")
                if not vals or vals[-1] != v: vals.append(v)
                await pg.wait_for_timeout(100)
            await pg.get_by_role("button", name="Stop", exact=True).click()
            out(test="tick", seconds_watched=6, distinct_values=vals, changes=len(vals) - 1)
            await pg.context.close()
        if "hooks" in tests:
            pg = await fresh()
            await choose(pg, "w8-l1", "hard")
            await start(pg, "tune"); await pg.wait_for_timeout(2000)
            mid = await pg.evaluate("() => JSON.parse(JSON.stringify(window.__keep, (k, v) => k === 'sentinels' ? v.map(s => s.released) : v))")
            # simulate the browser releasing the screen lock when the tab was hidden, then the tab coming back
            await pg.evaluate("() => { window.__keep.sentinels.forEach(s => { s.released = true; }); document.dispatchEvent(new Event('visibilitychange')); }")
            await pg.wait_for_timeout(500)
            reask = await pg.evaluate("() => window.__keep.wakeRequests")
            await pg.get_by_role("button", name="Stop", exact=True).click(); await pg.wait_for_timeout(1000)
            end = await pg.evaluate("() => JSON.parse(JSON.stringify(window.__keep, (k, v) => k === 'sentinels' ? v.map(s => s.released) : v))")
            await pg.evaluate("() => document.dispatchEvent(new Event('visibilitychange'))"); await pg.wait_for_timeout(300)
            after_event = await pg.evaluate("() => window.__keep.wakeRequests")
            out(test="hooks", while_running=mid, wake_requests_after_visibility=reask, after_stop=end, wake_requests_after_stop_and_event=after_event, errors=pg.errs[:3])
            await pg.context.close()
        if "savefail" in tests:
            pg = await fresh()
            # first a good run so there is a result to remove later
            await run_cell(pg, "w4-l1", "hard", "control", "savefail_seed_run")
            await pg.evaluate("() => { window.__failSave = true; }")
            await run_cell(pg, "w4-l1", "hard", "no_flame", "savefail_bad_run")
            body = await pg.inner_text("body")
            msg = "Results could not be saved on this computer (storage is full). Click Copy results now so nothing is lost, then Clear saved."
            shown = msg in body
            colour = await pg.evaluate("(m) => { const e = [...document.querySelectorAll('div')].find(d => d.children.length === 0 && d.textContent.trim() === m); return e ? getComputedStyle(e).color + '|' + getComputedStyle(e.parentElement).backgroundColor : null }", msg)
            copied_ok = True
            await pg.evaluate("() => { window.__failSave = false; }")
            await run_cell(pg, "w4-l1", "hard", "control", "savefail_good_run")
            body2 = await pg.inner_text("body")
            out(test="savefail", message_shown_after_failed_save=shown, colour=colour, message_gone_after_good_save=(msg not in body2),
                saved_runs_in_storage=(await pg.evaluate(SHA)).get("n"))
            await pg.context.close()
        if "lab" in tests:
            pg = await open_page(browser, url, cores); await open_lab(pg)   # the Lab opens on the Balance Lab tab
            await pg.locator("select:visible").first.select_option("w1-l1")
            await pg.get_by_role("button", name="Run", exact=True).click(); t = time.time()
            await pg.wait_for_timeout(1500)
            mid = await pg.evaluate("() => JSON.parse(JSON.stringify(window.__keep, (k, v) => k === 'sentinels' ? v.map(s => s.released) : v))")
            while time.time() - t < 900:
                if await pg.get_by_role("button", name="Run", exact=True).count(): break
                await pg.wait_for_timeout(2000)
            end = await pg.evaluate("() => JSON.parse(JSON.stringify(window.__keep, (k, v) => k === 'sentinels' ? v.map(s => s.released) : v))")
            await pg.get_by_role("button", name=re.compile("Copy results")).click(); await pg.wait_for_timeout(500)
            clip = await pg.evaluate("() => navigator.clipboard.readText()")
            import hashlib
            clean = "\n".join(l for l in clip.splitlines() if not re.search(r"\b\d+(\.\d+)?\s*(s|sec|seconds|ms)\b", l, re.I))
            open(f"lab_copy_{sys.argv[2].replace(',', '_')}_{port}.txt", "w").write(clip)   # saved in the current folder
            out(test="lab", seconds=round(time.time() - t, 1), keep_while_running=mid, keep_at_end=end, copy_chars=len(clip),
                copy_sha_no_time_lines=hashlib.sha256(clean.encode()).hexdigest()[:16], errors=pg.errs[:3])
            await pg.context.close()
        await browser.close()
    srv.shutdown()

asyncio.run(main())
