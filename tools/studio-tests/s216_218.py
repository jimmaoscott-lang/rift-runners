"""S-216 and S-218 in headless Chrome. Usage: python3 -I s216_218.py WIDTH HEIGHT
Serve dist under /rift-runners-studio/ on port 8765 first. RR-BCRH is a valid test code.
A: fresh device: Spanish question first, then the Runner code card; one text box only; wrong code message
   (English and Spanish); skip closes it; reload: it does not come back; nothing kept.
B: fresh device, right code: "Code saved: RR-BCRH", card closes, code kept; no My report row before a
   record; a battle end makes 1 waiting record; My report row shows code, waiting 1, Copy my report.
C: Teacher report section only in Teacher Mode; status lines; bad test address message; Send now to a
   faked script: "Sent 1. Waiting 0."; Copy report text starts "Rift Runners report for".
D: S-216: Try any skin never changes the saved shop; battle shows the tried skin, then Standard;
   after Teacher Mode ends the shop shows Glacier In use and battle shows Glacier."""
import asyncio, sys, re, json
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
SHOP = 'rift_runners_shop_v1'
REP = 'rift_runners_report_v1'
OUT = "/home/claude/tests"
ADDR = 'https://script.google.com/macros/s/AKfycbTESTTESTTESTTESTTEST123/exec'
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
R = []
def ck(n, ok, d=""):
  R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:300] if d else ""))

FIND = open('/home/user/rift-runners/tools/studio-tests/s214_215_shop.py').read().split('FIND = r"""')[1].split('"""')[0]

async def new_ctx(b, progress=None, shop=None, report=None, posts=None):
  ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
  await ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin='http://localhost:8765')
  seed = ""
  if progress is not None: seed += f"localStorage.setItem('{KEY}', {json.dumps(json.dumps(progress))}); localStorage.setItem('{KEY}_runes_speak_v2','1');"
  if shop is not None: seed += f"localStorage.setItem('{SHOP}', {json.dumps(json.dumps(shop))});"
  if report is not None: seed += f"localStorage.setItem('{REP}', {json.dumps(json.dumps(report))});"
  await ctx.add_init_script("(() => { window.__imgs = []; const D = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src'); Object.defineProperty(HTMLImageElement.prototype, 'src', { configurable: true, set(v) { window.__imgs.push(String(v)); D.set.call(this, v); }, get() { return D.get.call(this); } }); })();")
  await ctx.add_init_script("if (!localStorage.getItem('rift_runners_scan_v1')) localStorage.setItem('rift_runners_scan_v1', JSON.stringify({bossesDone: [], teacherAsked: false, doneCodes: ['RR-BCRH'], skippedCodes: []}));")  # Dec 13: since S-219 a code opens the Rift Scan; mark RR-BCRH done so this script tests S-216 and S-218 only
  await ctx.add_init_script(f"if (!localStorage.getItem('__seeded')) {{ {seed} localStorage.setItem('__seeded','1'); }}")
  async def handle(route, req):
    if req.method == 'POST':
      body = json.loads(req.post_data)
      if posts is not None: posts.append(body)
      await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'},
                          body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
    else:
      await route.fulfill(status=200, body='{}')
  await ctx.route('https://script.google.com/**', handle)
  pg = await ctx.new_page(); pg._errs = []
  pg.on("console", lambda m: pg._errs.append(m.text) if m.type == "error" and not re.search(r"speech|worker|Failed to load resource", m.text, re.I) else None)
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  await pg.goto(URL, wait_until="networkidle"); await pg.wait_for_timeout(800)
  return pg

async def store(pg, k):
  return await pg.evaluate(f"() => JSON.parse(localStorage.getItem('{k}') || 'null')")

async def card_open(pg):
  return await pg.get_by_text("Runner code", exact=True).count() > 0 and await pg.get_by_text("Runner code", exact=True).first.is_visible()

async def open_settings(pg):
  btn = pg.get_by_role("button", name=re.compile(r"^Settings$|Open settings", re.I))
  await btn.first.click(); await pg.wait_for_timeout(600)

async def teacher_on(pg):
  await pg.get_by_role('button', name=re.compile('Teacher Tools')).first.click(); await pg.wait_for_timeout(300)
  inp = pg.locator('input#teacher-code-input'); await inp.fill('rift2026'); await inp.press('Enter'); await pg.wait_for_timeout(700)

async def close_modal(pg):
  c = pg.get_by_role("button", name="Close settings")
  if await c.count() and await c.first.is_visible(): await c.first.click()
  else: await pg.keyboard.press("Escape")
  await pg.wait_for_timeout(500)

# start_battle and end_battle copied from s214_215_shop.py
async def start_battle(pg, world, level, diff):
  await pg.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await pg.wait_for_timeout(300)
  await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", str(level))
  await pg.wait_for_timeout(300)
  await pg.get_by_role("button", name=re.compile("^" + diff + "\\b")).first.click()
  await pg.get_by_role("button", name="Jump Straight to Battle").click()
  for _ in range(40):
    await pg.wait_for_timeout(400)
    for name in ["Yes, skip", "Skip tutorial", "Skip", "Start Battle", "Start", "Begin", "Ready", "Deploy", "Let's Go"]:
      l = pg.get_by_role("button", name=name, exact=True)
      try:
        if await l.count() and await l.first.is_visible(): await l.first.click(); break
      except Exception: pass
    if await pg.evaluate(FIND):
      if await pg.evaluate("()=>window.__eng.level.id"): break
  await pg.wait_for_timeout(1500)  # skin pictures load

async def end_battle(pg, win):
  await pg.evaluate("(w) => { const e = window.__eng; e.creatures.forEach(c => { c.alive = false; }); e.finishBattle(w, false); }", win)
  for _ in range(6):
    await pg.wait_for_timeout(400)
    ok = pg.get_by_role("button", name="OK", exact=True)
    if await ok.count() and await ok.first.is_visible(): await ok.first.click()
  await pg.wait_for_timeout(1500)

async def to_title(pg):
  for _ in range(12):
    j = pg.get_by_role("button", name="Jump Straight to Battle")
    if await j.count() and await j.first.is_visible(): return True
    for name in ["Next", "Continue", "Back to Title", "Title", "Main Menu", "Done", "Close", "OK", "Return to Title"]:
      l = pg.get_by_role("button", name=name, exact=True)
      try:
        if await l.count() and await l.first.is_visible(): await l.first.click(); break
      except Exception: pass
    await pg.wait_for_timeout(600)
  return False

async def body(pg):
  return re.sub(r"\s+", " ", await pg.inner_text("body"))

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    # ---------- A: fresh device, skip ----------
    pg = await new_ctx(b)
    ck("A fresh device: Spanish question first, no code card yet", not await card_open(pg))
    await pg.get_by_role("button", name=re.compile(r"^Yes")).first.click(); await pg.wait_for_timeout(800)
    ck("A after the Spanish question: Runner code card shows", await card_open(pg))
    t = await body(pg)
    ck("A line and Spanish caption", "Type the code your teacher gave you." in t and "Escribe el código que te dio tu maestro." in t)
    n_inputs = await pg.evaluate("() => [...document.querySelectorAll('[role=dialog] input, [role=dialog] textarea')].filter(e=>e.offsetParent).length")
    ck("A one text box only (no name box)", n_inputs == 1, n_inputs)
    attrs = await pg.evaluate("() => { const i = document.querySelector('[role=dialog] input'); return [i.getAttribute('autocomplete'), i.getAttribute('spellcheck'), i.getAttribute('autocapitalize'), i.maxLength, i.placeholder]; }")
    ck("A box: autocomplete off, spellcheck false, caps, max 9, 'Code'", attrs == ['off', 'false', 'characters', 9, 'Code'], attrs)
    ck("A Spanish button captions", "Guardar código" in t and "No tengo código" in t)
    await pg.screenshot(path=f"{OUT}/s218_card_{Wd}.png")
    await pg.locator('[role=dialog] input').fill('RR-2222'); await pg.get_by_role("button", name=re.compile("Save code")).first.click(); await pg.wait_for_timeout(500)
    t = await body(pg)
    ck("A wrong code: English and Spanish message, card stays", "That code does not match. Check each letter and number, then try again." in t and "Ese código no coincide." in t and await card_open(pg))
    await pg.screenshot(path=f"{OUT}/s218_wrong_{Wd}.png")
    await pg.get_by_role("button", name=re.compile("I don't have a code")).first.click(); await pg.wait_for_timeout(500)
    ck("A skip closes the card", not await card_open(pg))
    st = await store(pg, REP)
    ck("A skip keeps no code, asked true", st and st.get('asked') is True and not st.get('code'), st)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1000)
    ck("A reload: card does not come back", not await card_open(pg))
    await open_settings(pg)
    ck("A Settings: no My report row without a code", "My runner code" not in await body(pg))
    ck("A Settings as a student: no Teacher report section", "Sending to:" not in await body(pg))
    ck("A no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()
    # ---------- B: right code, then a record ----------
    pg = await new_ctx(b, progress={"settings": {"unlockAllLevels": True}})
    await pg.get_by_role("button", name=re.compile(r"^No thanks")).first.click(); await pg.wait_for_timeout(800)
    ck("B card shows after 'No' too", await card_open(pg))
    ck("B no Spanish caption when Spanish is off", "Escribe el código" not in await body(pg))
    await pg.locator('[role=dialog] input').fill('rr-bcrh'); await pg.locator('[role=dialog] input').press('Enter'); await pg.wait_for_timeout(400)
    ck("B 'Code saved: RR-BCRH'", "Code saved: RR-BCRH" in await body(pg))
    await pg.wait_for_timeout(2300)
    ck("B card closes after about 2 s", not await card_open(pg))
    st = await store(pg, REP); ck("B code kept on the device", st and st.get('code') == 'RR-BCRH', st)
    await start_battle(pg, 2, 1, 'Normal')
    ck("B no code card during battle", not await card_open(pg))
    await end_battle(pg, False)
    await pg.wait_for_timeout(1000)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1000)
    st = await store(pg, REP); q = st.get('queue') or st.get('pending') or []
    ck("B battle end: 1 record waiting", len(q) == 1, len(q))
    await open_settings(pg)
    t = await body(pg)
    ck("B My report row: code and waiting 1", "My runner code: RR-BCRH" in t and re.search(r"Reports waiting to send:\s*1", t), re.findall(r"My report.{0,120}", t)[:1])
    await pg.get_by_role("button", name=re.compile("Copy my report")).first.click(); await pg.wait_for_timeout(500)
    clip = await pg.evaluate("() => navigator.clipboard.readText()")
    ck("B Copy my report: toast and text starts 'Rift Runners report for'", "Report copied. Paste it where your teacher asked." in await body(pg) and clip.startswith("Rift Runners report for"), clip[:60])
    ck("B student Settings: no Teacher report section", "Sending to:" not in await body(pg))
    await pg.screenshot(path=f"{OUT}/s218_myreport_{Wd}.png")
    # ---------- C: Teacher report ----------
    posts = []
    await teacher_on(pg)
    t = await body(pg)
    ck("C Teacher report section shows in Teacher Mode", "Teacher report" in t and "Student code: RR-BCRH" in t, re.findall(r"Teacher report.{0,80}", t)[:1])
    ck("C status lines", re.search(r"Waiting to send:\s*1", t) and "Last sent: Never" in t and "Last problem: None" in t and "Sending to: No address yet" in t and re.search(r"Device:\s*\w{6}", t), re.findall(r"Waiting to send.{0,200}", t)[:1])
    addr = pg.locator('#teacher-test-address-input')
    await addr.fill('https://example.com/x'); await pg.get_by_role("button", name="Save", exact=True).first.click(); await pg.wait_for_timeout(300)
    ck("C bad test address message", "That is not an Apps Script web app address." in await body(pg))
    ck("C test address note", "For testing. Leave empty to use the teacher's Sheet." in await body(pg))
    await pg.context.close()
    # fresh page with the same store plus the route, so Send now goes to the faked script
    pg = await new_ctx(b, progress={"settings": {"unlockAllLevels": True, "languageAsked": True}}, report=st, posts=posts)
    await pg.wait_for_timeout(1500)
    sent_on_load = len(posts)
    await open_settings(pg); await teacher_on(pg)
    addr = pg.locator('#teacher-test-address-input')
    await addr.fill(ADDR); await pg.get_by_role("button", name="Save", exact=True).first.click(); await pg.wait_for_timeout(400)
    ck("C Sending to: Test address", "Sending to: Test address" in await body(pg))
    await pg.get_by_role("button", name="Send now", exact=True).first.click(); await pg.wait_for_timeout(1500)
    t = await body(pg)
    ck("C Send now: 'Sent 1. Waiting 0.' and one post", "Sent 1. Waiting 0." in t and len(posts) == 1 and sent_on_load == 0, (len(posts), re.findall(r"Sent \d+\. Waiting \d+\.", t)))
    rec = posts[0]['records'][0] if posts else {}
    ck("C posted record: code, level w2-l1, kind level", rec.get('code') == 'RR-BCRH' and rec.get('level') == 'w2-l1' and rec.get('kind') == 'level', {k: rec.get(k) for k in ('code', 'level', 'kind')})
    ck("C status refreshed: waiting 0, Last sent not Never", re.search(r"Waiting to send:\s*0", t) and "Last sent: Never" not in t)
    await pg.get_by_role("button", name="Copy report", exact=True).first.click(); await pg.wait_for_timeout(400)
    clip = await pg.evaluate("() => navigator.clipboard.readText()")
    ck("C Copy report text starts 'Rift Runners report for'", clip.startswith("Rift Runners report for"), clip[:60])
    await pg.get_by_role("button", name="Remove code from this device").first.click(); await pg.wait_for_timeout(300)
    ck("C remove asks first", "Remove the code? Records already waiting still send." in await body(pg))
    await pg.get_by_role("button", name="Remove code", exact=True).first.click(); await pg.wait_for_timeout(300)
    ck("C code removed: Student code: None", "Student code: None" in await body(pg))
    await pg.screenshot(path=f"{OUT}/s218_teacher_{Wd}.png", full_page=True)
    ck("B-C no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()
    # ---------- D: S-216 ----------
    shop0 = {"v": 1, "cogs": 10, "backPayDone": True, "paidWins": [], "owned": ["tesla_glacier"], "equipped": {"tesla": "tesla_glacier"}}
    pg = await new_ctx(b, progress={"settings": {"unlockAllLevels": True, "languageAsked": True}}, shop=shop0, report={"asked": True})
    saved0 = await pg.evaluate(f"() => localStorage.getItem('{SHOP}')")
    await open_settings(pg); await teacher_on(pg); await close_modal(pg)
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(700)
    tog = pg.get_by_role("button", name=re.compile("Try any skin", re.I))
    if not await tog.count(): tog = pg.get_by_label(re.compile("Try any skin", re.I))
    await tog.first.click(); await pg.wait_for_timeout(400)
    sel = lambda k: f"[data-testid=\"skin-card-{k}\"]"
    async def use(k):
      await pg.evaluate("""(k) => { const c = document.querySelector(`[data-testid="skin-card-${k}"]`);
        const bs = [...c.querySelectorAll('button')].filter(b => !(b.getAttribute('aria-label')||'').match(/read|hear|listen|speak/i));
        bs[bs.length-1].click(); }""", k); await pg.wait_for_timeout(300)
    async def btn(k):
      return await pg.evaluate("""(k) => { const c = document.querySelector(`[data-testid="skin-card-${k}"]`); if (!c) return null;
        const bs = [...c.querySelectorAll('button')].filter(b => !(b.getAttribute('aria-label')||'').match(/read|hear|listen|speak/i));
        return bs.length ? bs[bs.length-1].innerText.replace(/\\s+/g,' ').trim() : null; }""", k)
    await use('tesla_riftshadow')
    ck("D trying Rift Shadow: card In use", await btn('tesla_riftshadow') == 'In use', await btn('tesla_riftshadow'))
    ck("D saved shop unchanged after trying Rift Shadow", await pg.evaluate(f"() => localStorage.getItem('{SHOP}')") == saved0)
    await close_modal(pg)
    mark = await pg.evaluate("() => (window.__imgs || []).length")
    await start_battle(pg, 4, 5, 'Normal')
    sk = await pg.evaluate("(m) => [[Object.keys(window.__eng.towerSkinSprites || {}).join(','), window.__imgs.slice(m).filter(u => !u.startsWith('data:') && /skin/i.test(u)).join(' ')]]", mark)
    ck("D battle: Tesla shows Rift Shadow", len(sk) == 1 and sk[0][0] == 'tesla' and re.search(r"shadow", sk[0][1], re.I), sk)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1000)
    # reload ends Teacher Mode (it is not saved); turn it back on and try Standard
    await open_settings(pg); await teacher_on(pg); await close_modal(pg)
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(700)
    tog = pg.get_by_role("button", name=re.compile("Try any skin", re.I))
    if not await tog.count(): tog = pg.get_by_label(re.compile("Try any skin", re.I))
    await tog.first.click(); await pg.wait_for_timeout(400)
    keys = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=skin-card-]')].map(e=>e.dataset.testid.slice(10))")
    std = next((k for k in keys if k.startswith('tesla') and 'standard' in k), None) or next((k for k in keys if k in ('tesla', 'standard-tesla', 'tesla-standard')), None)
    await use(std)
    ck("D trying Standard: card In use", await btn(std) == 'In use', (std, await btn(std)))
    ck("D saved shop unchanged after trying Standard", await pg.evaluate(f"() => localStorage.getItem('{SHOP}')") == saved0)
    await close_modal(pg)
    await start_battle(pg, 4, 5, 'Normal')
    sk = await pg.evaluate("() => Object.keys(window.__eng.towerSkinSprites || {})")
    ck("D battle: Standard Tesla (no skin picture)", sk == [], sk)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1000)
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(700)
    ck("D Teacher Mode ended: Glacier In use", await btn('tesla_glacier') == 'In use', await btn('tesla_glacier'))
    await close_modal(pg)
    mark = await pg.evaluate("() => (window.__imgs || []).length")
    await start_battle(pg, 4, 5, 'Normal')
    sk = await pg.evaluate("(m) => [[Object.keys(window.__eng.towerSkinSprites || {}).join(','), window.__imgs.slice(m).filter(u => !u.startsWith('data:') && /skin/i.test(u)).join(' ')]]", mark)
    ck("D battle: Glacier Tesla", len(sk) == 1 and re.search(r"glacier", sk[0][1], re.I), sk)
    ck("D no console errors", not pg._errs, pg._errs[:3])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
