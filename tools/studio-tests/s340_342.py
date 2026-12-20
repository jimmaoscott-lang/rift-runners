"""S-340 to S-342: tap is always reachable (audit, Dec 20). Headless Chrome, fake mic, faked speech worker.
Usage: PYTHONPATH=tools/studio-tests/pyshim python3 s340_342.py WIDTH HEIGHT
Serve dist under /rift-runners-studio/ on port 8765 first.
A (S-340): Rift Scan word check, mic path, the worker hears nothing: first try shows the "again" line, the second
   try shows the three tap choices on the same word.
B (S-342): Rift Scan word check, the mic permission is never answered: within 12 seconds the tap choices show.
C (S-341): Forge with Speak First Tries 3, the worker hears nothing: choices hidden at first, still hidden after one
   quiet try, shown after the second. D: same with the worker failing (HTTP 500).
E (S-341 and S-342): Forge with Speak First Tries 3 and the mic permission never answered: choices show in 12 seconds.
F: Forge control, a scored miss still counts one try (choices still hidden after 1 of 3)."""
import asyncio, sys, re, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from w3l2_open import open_level

URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
SCR = "[data-testid=rift-scan-screen]"
WORKER = re.compile(r'.*rift-runners-speech.*')
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
R = []
def ck(n, ok, d=""):
  R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:260] if d else ""))

H = {"access-control-allow-origin": "*", "content-type": "application/json"}
def make_worker(mode, calls):
  async def worker(route):
    u = route.request.url
    if u.endswith("/health"):
      await route.fulfill(status=200, headers=H, body='{"ok":true,"region":"test"}')
    elif "/check" in u:
      calls["check"] += 1
      if mode["check"] == "nothing":
        await route.fulfill(status=200, headers=H, body=json.dumps({"status": "NoMatch"}))
      elif mode["check"] == "error":
        await route.fulfill(status=500, headers=H, body='{"ok":false}')
      else:
        await route.fulfill(status=200, headers=H, body=json.dumps({"status": "Success", "heard": "zzz", "word": {"error": "Omission", "phonemes": []}}))
    else:
      await route.abort()
  return worker

# A mic permission bubble nobody answers: getUserMedia never settles.
NEVER_MIC = "navigator.mediaDevices.getUserMedia = () => new Promise(() => {});"

async def stext(pg):
  return re.sub(r"\s+", " ", await pg.inner_text(SCR)) if await pg.locator(SCR).count() else ""
def scan_choices(pg):
  return pg.locator(SCR + " button").filter(has_text=re.compile(r"Sound [123]"))
async def scan_word(pg):
  return await pg.evaluate("""() => { const s = document.querySelector('[data-testid=rift-scan-screen]');
    const el = [...s.querySelectorAll('*')].filter(e => e.children.length === 0 && e.innerText && parseFloat(getComputedStyle(e).fontSize) >= 40);
    return el.length ? el[0].innerText.trim() : null; }""")

async def open_scan(b, worker, init=None):
  ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
  await ctx.add_init_script(f"if (!localStorage.getItem('{KEY}')) localStorage.setItem('{KEY}', JSON.stringify({{settings: {{languageAsked: true}}}}));")
  if init: await ctx.add_init_script(init)
  await ctx.route('https://script.google.com/**', lambda r: r.fulfill(status=200, headers=H, body='{"ok":true,"got":[]}'))
  await ctx.route(WORKER, worker)
  pg = await ctx.new_page(); pg._errs = []
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  await pg.goto(URL, wait_until="networkidle"); await pg.wait_for_timeout(1500)
  await pg.locator('[role=dialog] input').fill('RR-BCRH')
  await pg.get_by_role("button", name=re.compile("Save code")).first.click(); await pg.wait_for_timeout(2500)
  # Since S-261 the first scan waits for a win, so ask for a teacher scan (the same word check).
  await pg.evaluate("""() => { let st = {}; try { st = JSON.parse(localStorage.getItem('rift_runners_scan_v1') || '{}') || {}; } catch (e) {}
    st.teacherAsked = true; localStorage.setItem('rift_runners_scan_v1', JSON.stringify(st)); }""")
  await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(2000)
  await pg.locator(SCR).get_by_role("button", name="Start", exact=True).click(); await pg.wait_for_timeout(700)
  return pg

async def scan_try(pg, until):
  """Press the mic once and wait until `until(text, choices)` or 14 s. No second press: it could start a new try."""
  mic = pg.locator(SCR).get_by_role("button", name=re.compile("Read the word out loud")).last
  await mic.click()
  for i in range(28):
    await pg.wait_for_timeout(500)
    t = await stext(pg); n = await scan_choices(pg).count()
    if until(t, n): return t, n, (i + 1) * 0.5
  return await stext(pg), await scan_choices(pg).count(), 14.0

FORGE = r"""() => ({
  sounds: [...document.querySelectorAll('button[aria-label^="Sound "]')].filter(e => e.offsetParent).length,
  say: (() => { const b = [...document.querySelectorAll('button')].find(e => /SAY IT/.test(e.innerText)); return b ? !b.disabled : null })(),
  hint: (() => { const m = document.body.innerText.match(/Choices in (\d)/); return m ? +m[1] : null })(),
  line: (() => { const all = ['The mic caught no word. Press SAY IT and read it clearly.', 'The mic caught no word. Use the sound choices below, or press SAY IT to try again.',
     'The checker missed that one. Press the mic and say it again.', 'The checker missed that one again. Use the sound choices below, or press the mic to try again.',
     'The microphone did not turn on. Tap mode still works for everything.'];
     return all.find(x => document.body.innerText.includes(x)) || '' })() })"""

async def open_forge(b, worker, init=None):
  orig = b.new_context
  async def nc(**kw):
    ctx = await orig(**kw); await ctx.route(WORKER, worker); return ctx
  b.new_context = nc
  try:
    pg = await open_level(b, Wd, Ht, 2, 1, 'Normal', extra_settings={'speakFirst': 3}, init_script=init)
  finally:
    b.new_context = orig
  await pg.wait_for_timeout(1500)
  return pg

async def forge_try(pg, until, limit=14.0):
  say = pg.get_by_role('button', name=re.compile('SAY IT'))
  before = await pg.evaluate(FORGE)
  await say.first.click()
  n = int(limit / 0.5)
  for i in range(n):
    await pg.wait_for_timeout(500)
    st = await pg.evaluate(FORGE)
    if until(st, before):
      await pg.wait_for_timeout(600)  # let the line and buttons settle
      return await pg.evaluate(FORGE), (i + 1) * 0.5
  return await pg.evaluate(FORGE), limit

async def main():
  async with async_playwright() as p:
    args = ["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"]
    b = await p.chromium.launch(args=args)

    # ---------- A: Rift Scan, nothing heard twice ----------
    calls = {"check": 0}; mode = {"check": "nothing"}
    pg = await open_scan(b, make_worker(mode, calls))
    t = await stext(pg)
    ck("A scan opens on the mic path", "Read the word out loud." in t and await scan_choices(pg).count() == 0, t[:120])
    w0 = await scan_word(pg)
    t, n, _ = await scan_try(pg, lambda t, n: "I did not catch that" in t or n == 3)
    ck("A first quiet try: the 'again' line, no tap choices yet", "I did not catch that. Say the word again." in t and n == 0, f"choices {n}; {t[:120]}")
    t, n, _ = await scan_try(pg, lambda t, n: n == 3)
    ck("A second quiet try: three tap choices show", n == 3, f"choices {n}; checks {calls['check']}; {t[:140]}")
    ck("A same word, tap line shown", await scan_word(pg) == w0 and "Tap the one you read" in t, f"{w0} -> {await scan_word(pg)}; {t[:140]}")
    await scan_choices(pg).first.click(); await pg.wait_for_timeout(400)
    await pg.locator(SCR).get_by_role("button", name="Next", exact=True).click(); await pg.wait_for_timeout(2200)
    w1 = await scan_word(pg)
    ck("A a tap answer moves to the next word", w1 != w0, f"{w0} -> {w1}")
    # Some scan words are tap only by design (baf is one). The mic path must come back on the next mic word.
    back = False
    for _ in range(3):
      if await scan_choices(pg).count() == 0 and "Read the word out loud." in await stext(pg): back = True; break
      await scan_choices(pg).first.click(); await pg.wait_for_timeout(400)
      await pg.locator(SCR).get_by_role("button", name="Next", exact=True).click(); await pg.wait_for_timeout(2200)
    ck("A the mic path comes back on a later word (the tap switch is for one word only)", back, f"now {await scan_word(pg)}")
    ck("A no page errors", not pg._errs, pg._errs[:2])
    await pg.context.close()

    # ---------- B: Rift Scan, permission never answered ----------
    calls = {"check": 0}; mode = {"check": "nothing"}
    pg = await open_scan(b, make_worker(mode, calls), init=NEVER_MIC)
    ok0 = "Read the word out loud." in await stext(pg)
    mic = pg.locator(SCR).get_by_role("button", name=re.compile("Read the word out loud")).last
    await mic.click(); secs = 0.0; n = 0
    for i in range(28):
      await pg.wait_for_timeout(500); secs = (i + 1) * 0.5
      n = await scan_choices(pg).count()
      if n == 3: break
    ck("B mic never opens: tap choices show within 12 seconds", ok0 and n == 3 and 9 <= secs <= 12, f"mic path first {ok0}; choices {n} after {secs}s")
    ck("B no page errors", not pg._errs, pg._errs[:2])
    await pg.context.close()

    # ---------- C, D: Forge, Speak First Tries 3, unscored tries ----------
    for tag, m in (("C nothing heard", "nothing"), ("D checker error", "error")):
      calls = {"check": 0}; mode = {"check": m}
      pg = await open_forge(b, make_worker(mode, calls))
      st = await pg.evaluate(FORGE)
      ck(f"{tag}: choices hidden at first, 'Choices in 3'", st['sounds'] == 0 and st['hint'] == 3 and st['say'], st)
      st, _ = await forge_try(pg, lambda s, b0: s['line'] != '' and s['say'])
      ck(f"{tag}: after one unscored try the choices stay hidden", st['sounds'] == 0 and st['hint'] == 3 and 'again' not in st['line'].split('.')[0] + '' and st['line'] != '', st)
      st, _ = await forge_try(pg, lambda s, b0: s['sounds'] == 3)
      ck(f"{tag}: after the second unscored try three choices show", st['sounds'] == 3 and 'Use the sound choices below' in st['line'], f"{st}; checks {calls['check']}")
      ck(f"{tag}: SAY IT still works", st['say'] is True, st)
      ck(f"{tag}: no page errors", not [e for e in pg._errs if 'favicon' not in e and 'Failed to load resource' not in e], pg._errs[:2])
      await pg.context.close()

    # ---------- E: Forge, permission never answered ----------
    calls = {"check": 0}; mode = {"check": "nothing"}
    pg = await open_forge(b, make_worker(mode, calls), init=NEVER_MIC)
    st = await pg.evaluate(FORGE)
    hidden = st['sounds'] == 0
    say = pg.get_by_role('button', name=re.compile('SAY IT'))
    await say.first.click(); secs = 0.0
    for i in range(28):
      await pg.wait_for_timeout(500); secs = (i + 1) * 0.5
      st = await pg.evaluate(FORGE)
      if st['sounds'] == 3: break
    ck("E mic never opens: three choices show within 12 seconds", hidden and st['sounds'] == 3 and 9 <= secs <= 12, f"hidden first {hidden}; {st}; {secs}s")
    ck("E the line says tap mode works", 'Tap mode still works' in st['line'], st)
    await pg.context.close()

    # ---------- F: Forge control, a scored miss counts one try ----------
    calls = {"check": 0}; mode = {"check": "miss"}
    pg = await open_forge(b, make_worker(mode, calls))
    st, _ = await forge_try(pg, lambda s, b0: s['hint'] == 2 or s['sounds'] > 0)
    ck("F a scored miss: 'Choices in 2', choices still hidden", st['hint'] == 2 and st['sounds'] == 0, f"{st}; checks {calls['check']}")
    await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")

asyncio.run(main())
