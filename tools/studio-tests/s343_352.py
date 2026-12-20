"""S-343 to S-352 (stability, speech reliability, small bugs, speed; from the Dec 20 audit). Headless Chrome.
Usage: PYTHONPATH=tools/studio-tests/pyshim python3 s343_352.py WIDTH HEIGHT [PORT]
Serve dist under /rift-runners-studio/ on port 8765 first (or pass another port to run it on an older build
and see which checks that build fails).
343: a picture that fails twice still loads; a picture that keeps failing is tried again in the next battle.
344: an error in the battle loop shows a message, throws nothing at the page, and the battle carries on after.
345: two failed requests to the scorer rest it, so a third speak press does not call it.
346: the word changes while the mic is open: the mic closes and nothing is sent to the scorer.
347: a line with no saved clip is looked up once.
348: a meteor in the air waits while the battle is paused.
350: Ctrl+S does not send a wave; S does.
351: the reduced-motion setting is asked for at most once a second of battle (was hundreds of times).
352: a quiet battle sends the screen no repeated updates; a change still gets through.
S-349 (the stray 0 on the Basic Training results screen) has no check here."""
import asyncio, sys, re, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as O
from w3l2_open import open_level, FIND

Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
PORT = sys.argv[3] if len(sys.argv) > 3 else "8765"
O.URL = f"http://localhost:{PORT}/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
WORKER = re.compile(r'.*rift-runners-speech.*')
H = {"access-control-allow-origin": "*", "content-type": "application/json"}
R = []
def ck(n, ok, d=""):
  R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:260] if d else ""))

def worker_for(mode, calls):
  async def worker(route):
    u = route.request.url
    if u.endswith("/health"): await route.fulfill(status=200, headers=H, body='{"ok":true,"region":"test"}')
    elif "/check" in u:
      calls["check"] += 1
      if mode["check"] == "abort": await route.abort()
      else: await route.fulfill(status=200, headers=H, body=json.dumps({"status": "NoMatch"}))
    else: await route.abort()
  return worker

async def level(b, world=2, lvl=1, diff='Normal', settings=None, routes=None, init=None, reduced=False):
  orig = b.new_context
  async def nc(**kw):
    ctx = await orig(**kw)
    for pat, fn in (routes or []): await ctx.route(pat, fn)
    return ctx
  b.new_context = nc
  try:
    pg = await open_level(b, Wd, Ht, world, lvl, diff, reduced=reduced, extra_settings=settings, init_script=init)
  finally:
    b.new_context = orig
  await pg.wait_for_timeout(1200)
  return pg

def real_errs(pg):
  return [e for e in pg._errs if 'Failed to load resource' not in e and 'favicon' not in e and 'Battle loop error' not in e and 'net::' not in e]

SPR = "() => Boolean(window.__eng && window.__eng.sprites)"
SWAP = r"""() => {
  const lv = window.__eng.level;
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k];
    while (f) { let h = f.memoizedState, n = 0;
      while (h && n < 200) { const v = h.memoizedState;
        if (v && typeof v === 'object' && !Array.isArray(v) && typeof v.w === 'string' && Array.isArray(v.options) && h.queue && h.queue.dispatch) {
          const entry = lv.realWords.find(e => e.w !== v.w && e.kind !== 'rune');
          h.queue.dispatch(Object.assign({}, entry)); return v.w + '>' + entry.w; }
        h = h.next; n++; }
      f = f.return; } }
  return 'no hook'; }"""

async def main():
  async with async_playwright() as p:
    args = ["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"]
    b = await p.chromium.launch(args=args)

    # ---------- 343 a: one picture fails twice, then loads ----------
    seen = {"n": 0}
    async def flaky(route):
      seen["n"] += 1
      if seen["n"] <= 2: await route.abort()
      else: await route.continue_()
    pg = await level(b, routes=[(re.compile(r'.*/images/.*archer.*'), flaky)])
    ok = False
    for _ in range(40):
      if await pg.evaluate(SPR): ok = True; break
      await pg.wait_for_timeout(500)
    ck("343 a picture that fails twice still loads (art shows)", ok and seen["n"] >= 3, f"requests for the picture {seen['n']}")
    await pg.context.close()

    # ---------- 343 b: one picture keeps failing, the next battle tries again ----------
    state = {"block": True, "n": 0}
    async def dead(route):
      state["n"] += 1
      if state["block"]: await route.abort()
      else: await route.continue_()
    pg = await level(b, routes=[(re.compile(r'.*/images/.*archer.*'), dead)])
    await pg.wait_for_timeout(6000)
    first = await pg.evaluate(SPR)
    state["block"] = False
    await pg.get_by_role("button", name="Stop Game and Return to Title").click(); await pg.wait_for_timeout(1200)
    await pg.evaluate("() => { window.__eng = null; }")
    await pg.get_by_role("button", name="Jump Straight to Battle").click()
    ok = False
    for _ in range(40):
      await pg.wait_for_timeout(500)
      for name in ["Yes, skip", "Skip tutorial", "Skip", "Start Battle", "Start"]:
        l = pg.get_by_role("button", name=name, exact=True)
        try:
          if await l.count() and await l.first.is_visible(): await l.first.click()
        except Exception: pass
      if await pg.evaluate(FIND) and await pg.evaluate(SPR): ok = True; break
    ck("343 a picture that keeps failing: placeholder art in that battle, real art in the next", (not first) and ok, f"first battle art {first}; next battle art {ok}; requests {state['n']}")
    await pg.context.close()

    # ---------- 344: an error in the loop ----------
    pg = await level(b)
    await pg.evaluate("() => { const e = window.__eng; e.__step = e.stepSimulation; e.stepSimulation = () => { throw new Error('test crash'); }; }")
    msg = 'Something went wrong in this battle. Press Stop, then start the level again.'
    shown = False
    for _ in range(10):
      await pg.wait_for_timeout(400)
      if msg in await pg.inner_text("body"): shown = True; break
    ck("344 a crash in the battle loop shows the message", shown)
    ck("344 nothing is thrown at the page", not [e for e in pg._errs if 'test crash' in e and 'Battle loop error' not in e], pg._errs[:2])
    await pg.evaluate("() => { const e = window.__eng; e.stepSimulation = e.__step; }")
    await pg.wait_for_timeout(600)
    st = await pg.evaluate("() => ({ n: window.__eng.loopErrorCount, w: window.__eng.canvas.width, c0: window.__eng.clock })")
    await pg.wait_for_timeout(500)
    c1 = await pg.evaluate("() => window.__eng.clock")
    ck("344 the battle carries on once the error stops", st['n'] == 0 and c1 > st['c0'] and st['w'] > 0, f"{st} -> clock {c1}")
    ck("344 the Stop button still works", await pg.get_by_role("button", name="Stop Game and Return to Title").count() == 1)
    await pg.context.close()

    # ---------- 345: two failed scorer requests rest the scorer ----------
    calls = {"check": 0}; mode = {"check": "abort"}
    pg = await level(b, routes=[(WORKER, worker_for(mode, calls))])
    say = pg.get_by_role('button', name=re.compile('SAY IT'))
    for k in range(2):
      n0 = calls["check"]
      await say.first.click()
      for _ in range(24):
        await pg.wait_for_timeout(500)
        if calls["check"] > n0 and 'The checker missed that one' in await pg.inner_text("body"): break
      await pg.wait_for_timeout(700)
    two = calls["check"]
    pressed = False
    if await say.count() and await say.first.is_enabled():
      pressed = True
      await say.first.click(); await pg.wait_for_timeout(6000)
    ck("345 after two failed requests the scorer rests: a third speak press sends nothing", two == 2 and calls["check"] == 2, f"requests after two tries {two}, after a third press {calls['check']} (SAY IT pressed again: {pressed})")
    ck("345 tap choices are there", await pg.locator('button[aria-label^="Sound "]').count() == 3)
    await pg.context.close()

    # ---------- 346: the word changes while the mic is open ----------
    calls = {"check": 0}; mode = {"check": "nothing"}
    pg = await level(b, routes=[(WORKER, worker_for(mode, calls))])
    say = pg.get_by_role('button', name=re.compile('SAY IT'))
    await say.first.click(); await pg.wait_for_timeout(900)
    listening = await pg.evaluate("() => /SPEAK NOW|LISTENING|Opening mic|Speak now/i.test(document.body.innerText)")
    sw = await pg.evaluate(SWAP); await pg.wait_for_timeout(900)
    back = await say.count() > 0 and await say.first.is_enabled()
    await pg.wait_for_timeout(5000)
    ck("346 the word changed with the mic open: the mic closes at once", listening and back, f"listening before {listening}; swap {sw}; SAY IT back {back}")
    ck("346 nothing was sent to the scorer for the old word", calls["check"] == 0, calls)
    ck("346 no page errors", not real_errs(pg), real_errs(pg)[:2])
    await pg.context.close()

    # ---------- 347: a missing clip is looked up once ----------
    heads = []
    async def tts(route):
      if route.request.method == 'HEAD': heads.append(route.request.url.split('/')[-1])
      await route.fulfill(status=404, body='')
    pg = await level(b, routes=[(re.compile(r'.*/tts-cache/.*'), tts)])
    presses = 0
    for _ in range(3):
      # Show a toast (the meteor call-out), then press its speaker. The toast line has no saved clip.
      await pg.evaluate("() => { const e = window.__eng; e.powers.meteor = 999; e.castHeroPower('meteor'); }")
      await pg.wait_for_timeout(500)
      hear = pg.get_by_role('button', name='Hear message')
      if await hear.count():
        await hear.first.click(); presses += 1
      await pg.wait_for_timeout(2200)
    uniq = len(set(heads))
    print(f"   347 info: {presses} presses, {len(heads)} lookups, {uniq} different files")
    ck("347 no saved-clip file is looked up twice", presses == 3 and uniq >= 1 and len(heads) == uniq, f"{len(heads)} lookups for {uniq} files: {heads[:6]}")
    await pg.context.close()

    # ---------- 348: a meteor waits while paused ----------
    pg = await level(b)
    await pg.evaluate("() => { const e = window.__eng; e.powers.meteor = 999; e.castHeroPower('meteor'); }")
    await pg.wait_for_timeout(150)
    n = await pg.evaluate("() => window.__eng.meteors.length")
    await pg.evaluate("() => window.__eng.setPaused(true)"); await pg.wait_for_timeout(100)
    a0 = await pg.evaluate("() => window.__eng.meteors.length ? window.__eng.meteors[0].age : -1")
    await pg.wait_for_timeout(1500)
    a1 = await pg.evaluate("() => window.__eng.meteors.length ? window.__eng.meteors[0].age : -1")
    await pg.evaluate("() => window.__eng.setPaused(false)"); await pg.wait_for_timeout(600)
    a2 = await pg.evaluate("() => window.__eng.meteors.length ? window.__eng.meteors[0].age : 99")
    ck("348 a meteor in the air waits while the battle is paused, then goes on", n >= 1 and a0 >= 0 and a1 == a0 and a2 > a1, f"meteors {n}; age {a0} -> {a1} (paused) -> {a2}")
    await pg.context.close()

    # ---------- 350: Ctrl+S does not send a wave ----------
    pg = await level(b)
    W = "() => ({ wave: window.__eng.wave, q: window.__eng.spawnQueue.length + window.__eng.creatures.length })"
    w0 = await pg.evaluate(W)
    await pg.keyboard.press("Control+s"); await pg.wait_for_timeout(500)
    w1 = await pg.evaluate(W)
    await pg.keyboard.press("s"); await pg.wait_for_timeout(500)
    w2 = await pg.evaluate(W)
    ck("350 Ctrl+S does not send a wave", w1 == w0, f"{w0} -> {w1}")
    ck("350 S alone still sends a wave", w2 != w1, f"{w1} -> {w2}")
    await pg.context.close()

    # ---------- 351: reduced motion asked once ----------
    pg = await level(b)
    await pg.keyboard.press("s"); await pg.wait_for_timeout(1500)
    n = await pg.evaluate("""async () => { let n = 0; const o = window.matchMedia.bind(window);
      window.matchMedia = (q) => { if (/reduced-motion/.test(q)) n++; return o(q); };
      await new Promise(r => setTimeout(r, 1000)); window.matchMedia = o; return n; }""")
    calm = await pg.evaluate("() => window.__eng.isCalmMotion()")
    ck("351 the reduced-motion setting is asked for at most once in a second of battle", n <= 1, f"asked {n} times")
    await pg.context.close()
    pg = await level(b, reduced=True)
    calm2 = await pg.evaluate("() => window.__eng.isCalmMotion()")
    ck("351 the answer is still right (off normally, on with reduced motion)", calm is False and calm2 is True, f"{calm} / {calm2}")
    await pg.context.close()

    # ---------- 352: no repeated screen updates ----------
    pg = await level(b)
    await pg.wait_for_timeout(1500)
    n = await pg.evaluate("""async () => { const e = window.__eng; let n = 0; const o = e.callbacks.onSnapshot;
      e.callbacks.onSnapshot = (s) => { n++; return o(s); };
      await new Promise(r => setTimeout(r, 2000)); const quiet = n;
      e.crystals += 7; await new Promise(r => setTimeout(r, 600)); const after = n - quiet;
      e.callbacks.onSnapshot = o; return [quiet, after]; }""")
    shown = await pg.evaluate("() => window.__eng.crystals")
    ck("352 a quiet battle sends no repeated updates", n[0] <= 1, f"{n[0]} updates in 2 quiet seconds")
    ck("352 a change still reaches the screen", n[1] >= 1 and str(shown) in await pg.inner_text("body"), f"{n[1]} updates after crystals changed to {shown}")
    ck("352 no page errors", not real_errs(pg), real_errs(pg)[:2])
    await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")

asyncio.run(main())
