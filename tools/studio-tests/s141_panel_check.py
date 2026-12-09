"""S-141 browser test (the S-127 panel script with keys moved to _fr4). Original header:
S-112 / S-113 browser test (Claude side). Real Web Workers in headless Chrome, the real Power Plan panel.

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

PP_KEY = "rift_runners_lab_power_plan_v1_fr4"
BATCH_KEY = "rift_runners_lab_power_plan_batch_v1_fr4"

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
    if (window.__failSave && k === 'rift_runners_lab_power_plan_v1_fr4') throw new DOMException('full', 'QuotaExceededError');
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
    # since S-129 a fresh device gets the Spanish help question first; mark it answered
    await ctx.add_init_script("if(!localStorage.getItem('rift_runners_gemini_w1l1_v1')) localStorage.setItem('rift_runners_gemini_w1l1_v1', JSON.stringify({settings:{languageAsked:true}}))")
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


OLD_KEY = "rift_runners_lab_power_plan_v1_s100"
OLD_BATCH = "rift_runners_lab_power_plan_batch_v1_s100"

async def tune_info(pg):
    return await pg.evaluate("""() => { const r = (JSON.parse(localStorage.getItem('%s')||'[]'))[0];
      return { ramp: r.rampTargetPct, status: r.rampStatus, tries: (r.tuneHistory||[]).map(t => [t.balanceScale, t.labWinPct, t.labAnchorPct, t.chosen?1:0]) } }""" % PP_KEY)

async def main():
    root, tests = sys.argv[1], sys.argv[2].split(",")
    srv, port = serve(root)
    url = f"http://127.0.0.1:{port}/rift-runners-studio/"
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await open_page(browser, url, 0)
        # Plant an old-format saved run under the old keys, then reload: the panel must not read it.
        await pg.evaluate("""() => { localStorage.setItem('%s', JSON.stringify([{id:'old',levelId:'w8-l1',difficulty:'hard',balanceScale:0.5}]));
                                     localStorage.setItem('%s', JSON.stringify({old:true})); }""" % (OLD_KEY, OLD_BATCH))
        await pg.reload(wait_until="networkidle")
        await open_lab(pg); await to_power_plan(pg)
        copy_txt = await pg.get_by_role("button", name=re.compile("Copy results")).inner_text()
        out(test="old_keys", copy_button=copy_txt.strip(), new_key=await pg.evaluate("() => localStorage.getItem('%s')" % PP_KEY))
        if "runs" in tests:
            for lv, df in (("w4-l5", "hard"),):
                await run_cell(pg, lv, df, "all", "default_run")
        if "tune" in tests:
            for lv, df in (("w6-l2", "expert"), ("w8-l5", "hard")):
                await run_cell(pg, lv, df, "tune", "tune")
                out(test="tune_detail", level=lv, diff=df, **(await tune_info(pg)))
        n_before = await pg.evaluate("() => (JSON.parse(localStorage.getItem('%s')||'[]')).length" % PP_KEY)
        await pg.reload(wait_until="networkidle"); await open_lab(pg); await to_power_plan(pg)
        copy_txt = await pg.get_by_role("button", name=re.compile("Copy results")).inner_text()
        out(test="reload", saved_before=n_before, copy_button_after=copy_txt.strip(), errors=pg.errs[:5])
        await pg.screenshot(path=__import__("os").environ.get("OUT", ".") + "/s141_panel.png")

asyncio.run(main())
