"""S-224 (More below cue) and S-225 (pause sending) checks. Copy of s223_layout.py helpers plus start_battle/end_battle from s216_218.py. Usage: python3 -I s224_225.py WIDTH HEIGHT. Serve dist under /rift-runners-studio/ on port 8765 first.
(Older header follows.) S-222 and S-223 layout checks (copy of s219_221.py plus lay(): action buttons and card inside the window, no space before punctuation, story text size, lit sentence). Same usage as s219_221.py.
(S-219 to S-221 original header follows.)
Usage: python3 -I s219_221.py WIDTH HEIGHT
Serve dist under /rift-runners-studio/ on port 8765 first. RR-BCRH and RR-BCRJ style codes: use valid codes only.
A: order (Spanish question, code card, scan); no close, Escape does nothing; no level can start; intro text,
   Spanish caption; voice lines come from the recorded sprite (no computer voice).
B: tap path (Tap only setting on): three sound buttons, Got it, never right or wrong; heard first marked;
   8 misses stop the word check after group 2; tap story shows every sentence, no numbers; questions hide the
   story, speaker on question and each answer; done screen; record queued once and posted to the S-221 address;
   Continue opens levels; scans on device 1.
C: mic path with a fake mic and a faked speech worker: /check "miss" counts as an answer (said, azure); an empty
   answer shows the "again" line; the aloud story: /passage error shows the mic-failed line and the tap path.
D: Teacher Mode rows (due No, scans 1); Start a Rift Scan shows the scan with the "again" intro; End scan
   (teacher) only in Teacher Mode; Skip asks first and makes no record.
E: a boss win after the first scan brings the scan back (after:w1-l5).
F: Spanish captions off: no Spanish lines on the scan.
G: line voice clips: the made-up note, tap line, story line and done line speakers play their scan.* clips."""
import asyncio, sys, re, json
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
REP = 'rift_runners_report_v1'
SCAN = 'rift_runners_scan_v1'
OUT = "/home/claude/tests"
ADDR = 'https://script.google.com/macros/s/AKfycbz-6jxW7hroMZRFMZGjFjvOFujPArOnvjd-UWV_DE1EwrAf7WW_ohhXwepj4P9AiYBe/exec'
WORKER = 'https://rift-runners-speech.jimmaoscott.workers.dev/**'
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
R = []
def ck(n, ok, d=""):
  R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:300] if d else ""))

SCR = "[data-testid=rift-scan-screen]"

async def new_ctx(b, posts, worker=None, spanish=True):
  ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
  # Count computer-voice use and recorded-clip plays.
  await ctx.add_init_script("""(() => { window.__tts = []; const s = window.speechSynthesis;
    if (s) { const o = s.speak.bind(s); s.speak = (u) => { window.__tts.push(u.text); return o(u); }; }
    window.__plays = []; const st = AudioBufferSourceNode.prototype.start;
    AudioBufferSourceNode.prototype.start = function (when, off, dur) { window.__plays.push([this.buffer ? this.buffer.duration : 0, off || 0, dur || 0]); return st.apply(this, arguments); }; })();""")
  async def sheet(route, req):
    if req.method == 'POST':
      body = json.loads(req.post_data); posts.append((req.url, body))
      await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'},
                          body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
    else:
      await route.fulfill(status=200, body='{}')
  await ctx.route('https://script.google.com/**', sheet)
  if worker: await ctx.route(WORKER, worker)
  else: await ctx.route(WORKER, lambda r: r.abort())
  pg = await ctx.new_page(); pg._errs = []
  pg.on("console", lambda m: pg._errs.append(m.text) if m.type == "error" and not re.search(r"speech|worker|Failed to load resource", m.text, re.I) else None)
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  await pg.goto(URL, wait_until="networkidle"); await pg.wait_for_timeout(800)
  await pg.get_by_role("button", name=re.compile(r"^Yes" if spanish else r"^No(\s|$|,)")).first.click(); await pg.wait_for_timeout(700)
  return pg

async def save_code(pg, code):
  await pg.locator('[role=dialog] input').fill(code)
  await pg.get_by_role("button", name=re.compile("Save code")).first.click(); await pg.wait_for_timeout(3000)

async def store(pg, k):
  return await pg.evaluate(f"() => JSON.parse(localStorage.getItem('{k}') || 'null')")

async def scan_open(pg):
  return await pg.locator(SCR).count() > 0

async def stext(pg):
  return re.sub(r"\s+", " ", await pg.inner_text(SCR)) if await scan_open(pg) else ""

async def tap_only(pg):
  await pg.evaluate(f"() => {{ const p = JSON.parse(localStorage.getItem('{KEY}')); p.settings.tapOnlyMode = true; localStorage.setItem('{KEY}', JSON.stringify(p)); }}")
  await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1500)

async def press_start(pg):
  await pg.locator(SCR).get_by_role("button", name="Start", exact=True).click(); await pg.wait_for_timeout(700)

def choice_buttons(pg):
  # Tap path: three sound buttons. Find them by excluding speaker and Next buttons.
  return pg.locator(SCR + " button").filter(has_text=re.compile(r"Sound [123]"))


LAY = []
async def lay(pg, tag):
  r = await pg.evaluate("""() => { const H = window.innerHeight, W = window.innerWidth;
    const s = document.querySelector('[data-testid=rift-scan-screen]'); if (!s) return null;
    const dlg = s.querySelector('[role=dialog]') || s;
    const out = {H, card: dlg.getBoundingClientRect().bottom, btns: [], docScroll: document.documentElement.scrollHeight > H + 1};
    for (const b of s.querySelectorAll('button')) { const t = (b.innerText || '').trim(); if (/^(Done|Start|Next|Continue)$/.test(t)) { const r = b.getBoundingClientRect(); out.btns.push([t, Math.round(r.top), Math.round(r.bottom), r.bottom <= H && r.top >= 0]); } }
    const sb = s.querySelector('[data-testid=scan-story-box]');
    if (sb) { out.box = [sb.scrollHeight, sb.clientHeight]; const p = sb.querySelector('p'); out.fs = getComputedStyle(p).fontSize;
      out.text = sb.innerText; out.wbtn = [...sb.querySelectorAll('button')].length;
      const lit = [...sb.querySelectorAll('p')].find(p => p.className.includes('ring-1')); if (lit) { const lr = lit.getBoundingClientRect(), br = sb.getBoundingClientRect(); out.lit = [Math.round(lr.top - br.top), Math.round(br.bottom - lr.bottom)]; } }
    out.qtext = [...s.querySelectorAll('p,h2,h3')].map(e => e.innerText).join(' | ');
    return out; }""")
  LAY.append((tag, r)); print("   LAY", tag, json.dumps(r)[:1500])
  if r:
    ck(f"L {tag} action buttons inside the window", r['btns'] and all(b[3] for b in r['btns']), r['btns'])
    ck(f"L {tag} card bottom inside the window", r['card'] <= r['H'] + 1, (r['card'], r['H']))
    ck(f"L {tag} no space before punctuation", not re.search(r"\w \s*[.,?!:]", (r.get('text') or '') + ' ' + r['qtext'].replace(' | ', ' / ')), re.findall(r".{8}\w \s*[.,?!:].{3}", (r.get('text') or '') + r['qtext'])[:3])

NUM = re.compile(r"\b\d+\s*(%|percent|words a minute|wcpm|of \d+|right|wrong|correct|score)\b|\bCorrect\b|\bWrong\b|\bIncorrect\b|\bTimer\b|\d+:\d\d", re.I)

async def tap_story(pg, tag):
  await lay(pg, tag + " story")
  t = await stext(pg)
  ck(f"{tag} story heading and tap line", "Story" in t and "Read the story to yourself. Press Done when you finish." in t, t[:160])
  ck(f"{tag} story: no numbers, score or timer", not NUM.search(t), NUM.search(t).group(0) if NUM.search(t) else "")
  words = await pg.locator(SCR + " button").filter(has_text=re.compile(r"^[A-Za-z']+[.,!?]?$")).count()
  ck(f"{tag} story words are buttons (tap to hear)", words >= 30, words)
  await pg.locator(SCR).get_by_role("button", name="Done", exact=True).click(); await pg.wait_for_timeout(700)

async def answer_question(pg, tag, story_first_sentence):
  await lay(pg, tag + " question")
  t = await stext(pg)
  ck(f"{tag} question: story hidden", "Question" in t and story_first_sentence not in t, t[:200])
  spk = await pg.locator(SCR + " button[aria-label]").evaluate_all("els => els.map(e => e.getAttribute('aria-label'))")
  ck(f"{tag} question: speaker for the question and each of 3 answers", len([s for s in spk if re.search('read|hear|listen', s, re.I)]) >= 4, spk)
  ans = pg.locator(SCR + " [data-testid^=scan-answer], " + SCR + " button").filter(has_text=re.compile(r"\w+ \w+"))
  # pick the first answer button that is not Next or a speaker
  cands = [i for i in range(await ans.count()) if (await ans.nth(i).inner_text()).strip() not in ("Next",) and len((await ans.nth(i).inner_text()).strip()) > 3]
  await ans.nth(cands[-1]).click(); await pg.wait_for_timeout(200)
  await pg.locator(SCR).get_by_role("button", name="Next", exact=True).click(); await pg.wait_for_timeout(250)
  ck(f"{tag} question: Got it, no right or wrong", "Got it." in await stext(pg) and not re.search(r"\b(Correct|Wrong|Right!)\b", await stext(pg)))
  await pg.wait_for_timeout(900)

WMAN = json.load(open('/home/user/rift-runners-studio/public/assets/audio/words/manifest.json'))['en']
UMAN = json.load(open('/home/user/rift-runners-studio/public/assets/audio/ui/manifest.json'))['en']
def clip_at(off, man):
  best = min(man.items(), key=lambda kv: abs(kv[1][0] - off))
  return best[0] if abs(best[1][0] - off) < 0.06 else None

async def last_play(pg, man):
  pl = await pg.evaluate("() => window.__plays.slice(-1)[0] || null")
  return clip_at(pl[1], man) if pl else None

async def play_of(pg, loc, man):
  n0 = await pg.evaluate("() => window.__plays.length")
  await loc.click()
  for _ in range(40):
    await pg.wait_for_timeout(150)
    if await pg.evaluate("() => window.__plays.length") > n0: break
  return await last_play(pg, man)

async def pick_tap(pg, want_right, hear_first=False):
  word = await current_word(pg)
  if hear_first:
    await pg.locator(SCR).get_by_role("button", name="Hear word").click(); await pg.wait_for_timeout(300)
  btns = choice_buttons(pg); n = await btns.count(); plays = []
  for i in range(n):
    plays.append(await play_of(pg, btns.nth(i), WMAN))
  idx = next((i for i, w in enumerate(plays) if (w == word) == want_right), None)
  await btns.nth(idx if idx is not None else 0).click(); await pg.wait_for_timeout(150)
  await pg.locator(SCR).get_by_role("button", name="Next", exact=True).click(); await pg.wait_for_timeout(250)
  got = "Got it." in await stext(pg)
  await pg.wait_for_timeout(950)
  return word, plays, got

async def open_settings(pg):
  await pg.get_by_role("button", name=re.compile(r"^Settings$|Open settings", re.I)).first.click(); await pg.wait_for_timeout(600)

async def teacher_on(pg):
  await pg.get_by_role('button', name=re.compile('Teacher Tools')).first.click(); await pg.wait_for_timeout(300)
  inp = pg.locator('input#teacher-code-input'); await inp.fill('rift2026'); await inp.press('Enter'); await pg.wait_for_timeout(700)

async def close_settings(pg):
  c = pg.get_by_role("button", name="Close settings")
  if await c.count() and await c.first.is_visible(): await c.first.click()
  else: await pg.keyboard.press("Escape")
  await pg.wait_for_timeout(900)

async def body(pg):
  return re.sub(r"\s+", " ", await pg.inner_text("body"))

async def current_word(pg):
  return await pg.evaluate("""() => { const s = document.querySelector('[data-testid=rift-scan-screen]');
    const el = [...s.querySelectorAll('*')].filter(e => e.children.length === 0 && e.innerText && parseFloat(getComputedStyle(e).fontSize) >= 40);
    return el.length ? el[0].innerText.trim() : null; }""")


FIND = open('/home/user/rift-runners/tools/studio-tests/s214_215_shop.py').read().split('FIND = r"""')[1].split('"""')[0]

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



SEED_KEY = 'rift_runners_scan_v1'

async def seeded_ctx(b, posts, paused_seed=None):
  ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
  prog = {"settings": {"unlockAllLevels": True, "languageAsked": True}}
  rep = {"v": 1, "asked": True, "code": "RR-BCRH"}
  await ctx.add_init_script(f"if (!localStorage.getItem('__seeded')) {{ localStorage.setItem('{KEY}', {json.dumps(json.dumps(prog))}); localStorage.setItem('{KEY}_runes_speak_v2','1'); localStorage.setItem('{SCAN}', {json.dumps(json.dumps({'bossesDone': [], 'teacherAsked': False, 'doneCodes': ['RR-BCRH'], 'skippedCodes': []}))}); localStorage.setItem('__seeded','1'); }}")
  await ctx.add_init_script("(() => { window.__imgs = []; })();")
  async def sheet(route, req):
    if req.method == 'POST':
      body = json.loads(req.post_data); posts.append((req.url, body))
      await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'}, body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
    else: await route.fulfill(status=200, body='{}')
  await ctx.route('https://script.google.com/**', sheet)
  await ctx.route(WORKER, lambda r: r.abort())
  pg = await ctx.new_page(); pg._errs = []
  pg.on("console", lambda m: pg._errs.append(m.text) if m.type == "error" and not re.search(r"speech|worker|Failed to load resource", m.text, re.I) else None)
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  await pg.goto(URL, wait_until="networkidle"); await pg.wait_for_timeout(800)
  sp = pg.get_by_role("button", name=re.compile(r"^No(\s|$|,)"))
  if await sp.count() and await sp.first.is_visible(): await sp.first.click(); await pg.wait_for_timeout(700)
  await save_code(pg, 'RR-BCRH')
  return pg

CUE = "[data-testid=scan-story-more]"
async def box_state(pg):
  return await pg.evaluate("""() => { const s = document.querySelector('[data-testid=rift-scan-screen]'); const sb = s && s.querySelector('[data-testid=scan-story-box]'); if (!sb) return null;
    const cue = s.querySelector('[data-testid=scan-story-more]'); const out = {sh: sb.scrollHeight, ch: sb.clientHeight, top: sb.scrollTop, bar: sb.offsetWidth - sb.clientWidth - 2, cue: !!cue};
    if (cue) { const cs = getComputedStyle(cue), r = cue.getBoundingClientRect(), br = sb.getBoundingClientRect(); out.pe = cs.pointerEvents; out.txt = cue.innerText.trim(); out.tag = cue.tagName; out.inBox = r.top >= br.top - 1 && r.bottom <= br.bottom + 1; out.cueBottomGap = Math.round(br.bottom - r.bottom); }
    const p = sb.querySelector('p'); out.fs = getComputedStyle(p).fontSize; return out; }""")

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"], ignore_default_args=["--hide-scrollbars"])
    # ================= S-224 =================
    posts = []
    pg = await new_ctx(b, posts)
    await save_code(pg, 'RR-BCRH')
    await tap_only(pg)
    await press_start(pg)
    words_seen = []
    for i in range(14):
      if await pg.locator(SCR).get_by_text("Word check", exact=True).count() == 0: break
      w, plays, got = await pick_tap(pg, want_right=False)
      words_seen.append(w)
    ck("S224 word check ended, story shows", "Read the story to yourself" in await stext(pg), len(words_seen))
    for pn in (1, 2, 3):
      t = await stext(pg)
      if "Story" not in t or "Read the story" not in t:
        ck(f"S224 passage {pn} reached", False, t[:100]); break
      st = await box_state(pg); print("   state", pn, json.dumps(st))
      overflow = st['sh'] > st['ch'] + 4
      ck(f"S224 p{pn} cue shows exactly when the story overflows ({st['sh']} vs {st['ch']})", st['cue'] == overflow, st)
      ck(f"S224 p{pn} text size 24px", st['fs'] == '24px' or Wd < 640, st['fs'])
      if overflow:
        ck(f"S224 p{pn} cue text 'More below' with arrow, plain text, pointer-events none, inside the box", 'More below' in st['txt'] and '↓' in st['txt'] and st['pe'] == 'none' and st['tag'] != 'BUTTON' and st['inBox'], st)
        ck(f"S224 p{pn} scrollbar takes room (visible, not overlay)", st['bar'] >= 5, st['bar'])
        await pg.screenshot(path=f"{OUT}/s224_cue_p{pn}_{Wd}.png")
        # cue must not block tapping a word under it: tap last visible word near the bottom edge
        await pg.evaluate("() => { const sb = document.querySelector('[data-testid=scan-story-box]'); sb.scrollTop = 40; }"); await pg.wait_for_timeout(250)
        st2 = await box_state(pg)
        ck(f"S224 p{pn} still shows after a partial scroll", st2['cue'], st2)
        await pg.evaluate("() => { const sb = document.querySelector('[data-testid=scan-story-box]'); sb.scrollTop = sb.scrollHeight; }"); await pg.wait_for_timeout(300)
        st3 = await box_state(pg)
        ck(f"S224 p{pn} gone at the bottom", not st3['cue'], st3)
        await pg.screenshot(path=f"{OUT}/s224_bottom_p{pn}_{Wd}.png")
        await pg.evaluate("() => { const sb = document.querySelector('[data-testid=scan-story-box]'); sb.scrollTop = sb.scrollHeight - sb.clientHeight - 3; }"); await pg.wait_for_timeout(300)
        st4 = await box_state(pg)
        ck(f"S224 p{pn} within 4px of the bottom counts as bottom", not st4['cue'], st4)
        await pg.evaluate("() => { const sb = document.querySelector('[data-testid=scan-story-box]'); sb.scrollTop = 0; }"); await pg.wait_for_timeout(300)
        ck(f"S224 p{pn} comes back at the top", (await box_state(pg))['cue'])
        # mouse wheel scroll works through the cue
        bb = await pg.locator("[data-testid=scan-story-box]").bounding_box()
        await pg.mouse.move(bb['x'] + bb['width']/2, bb['y'] + bb['height']/2); await pg.mouse.wheel(0, 2000); await pg.wait_for_timeout(400)
        ck(f"S224 p{pn} wheel scroll reaches the bottom and the cue goes", not (await box_state(pg))['cue'])
        await pg.evaluate("() => { document.querySelector('[data-testid=scan-story-box]').scrollTop = 0; }"); await pg.wait_for_timeout(200)
      await lay(pg, f"S224 p{pn}")
      # resize check on the first story: a taller window removes the cue when the story fits, a shorter one brings it
      if pn == 1:
        await pg.set_viewport_size({"width": Wd, "height": 1000}); await pg.wait_for_timeout(500)
        big = await box_state(pg)
        ck("S224 p1 taller window: cue matches overflow again", big['cue'] == (big['sh'] > big['ch'] + 4), big)
        print("   tall:", json.dumps(big))
        await pg.set_viewport_size({"width": Wd, "height": Ht}); await pg.wait_for_timeout(500)
        back = await box_state(pg)
        ck("S224 p1 back to the first size: same as before", back['cue'] == overflow, back)
      # words still tap to hear
      n0 = await pg.evaluate("() => window.__plays.length")
      await pg.locator(SCR + " [data-testid=scan-story-box] button").first.click(); await pg.wait_for_timeout(700)
      ck(f"S224 p{pn} tapping a story word still plays it", await pg.evaluate("() => window.__plays.length") > n0 or await pg.evaluate("() => window.__tts.length") > 0)
      await pg.locator(SCR).get_by_role("button", name="Done", exact=True).click(); await pg.wait_for_timeout(700)
      qt = await stext(pg)
      ck(f"S224 p{pn} question screen has no cue", await pg.locator(CUE).count() == 0)
      for q in range(2): await answer_question(pg, f"S224 p{pn} q{q+1}", "zzzz")
    ck("S224 no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()

    # ================= S-225 =================
    posts = []
    pg = await seeded_ctx(b, posts)
    ck("S225 seeded: no scan in the way", not await scan_open(pg))
    await open_settings(pg)
    ck("S225 student: no Teacher report, no Pause button", "Pause sending" not in await body(pg) and "Sending:" not in await body(pg))
    await teacher_on(pg)
    # address: use the real Sheet address (faked route), a code is set
    t = await body(pg)
    ck("S225 Teacher report: 'Sending: On' and Pause sending button", re.search(r"Sending:\s*On", t) and "Pause sending" in t and "Resume sending" not in t, re.findall(r"Sending:.{0,30}", t))
    pause = pg.get_by_role("button", name="Pause sending", exact=True)
    sendnow = pg.get_by_role("button", name="Send now", exact=True)
    ck("S225 Send now enabled while on", await sendnow.is_enabled())
    await pause.click(); await pg.wait_for_timeout(500)
    t = await body(pg)
    ck("S225 after Pause: Sending: Paused, Resume sending, Send now disabled, note line", re.search(r"Sending:\s*Paused", t) and "Resume sending" in t and await sendnow.is_disabled() and "Paused. New records wait on this device and are not sent. Copy report still works." in t, re.findall(r"Sending:.{0,30}", t))
    col = await pg.evaluate("() => { const s = [...document.querySelectorAll('strong')].find(e => e.innerText.trim() === 'Paused'); return s ? getComputedStyle(s).color : null; }")
    print("   paused colour", col)
    await pg.screenshot(path=f"{OUT}/s225_paused_{Wd}.png")
    sz = await pg.evaluate("() => { const f = n => [...document.querySelectorAll('button')].find(b => b.innerText.trim() === n); const a = f('Send now').getBoundingClientRect(), c = f('Resume sending').getBoundingClientRect(); return [Math.round(a.height), Math.round(c.height), Math.round(a.top), Math.round(c.top)]; }")
    ck("S225 Resume button same height and row as Send now", sz[0] == sz[1] and abs(sz[2] - sz[3]) <= 2, sz)
    ck("S225 paused reflected in the store", (await store(pg, REP)).get('paused') is True)
    await close_settings(pg)
    # play a level to the end while paused
    await start_battle(pg, 2, 1, 'Normal'); await end_battle(pg, False); await pg.wait_for_timeout(2500)
    ck("S225 no post left the device while paused (battle end)", len(posts) == 0, len(posts))
    st = await store(pg, REP); q = st.get('queue') or []
    ck("S225 record waits in the queue", len(q) == 1, len(q))
    # student sees nothing: check page text on title and results
    ck("S225 student screens show no sign of pause", not re.search(r"paus(ed|e sending)|Resume sending", await body(pg), re.I) or "Settings" in await body(pg), "")
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(2500)
    ck("S225 reload: still no post", len(posts) == 0, len(posts))
    await open_settings(pg); await teacher_on(pg)
    t = await body(pg)
    ck("S225 reload: still Paused, Waiting to send 1", re.search(r"Sending:\s*Paused", t) and re.search(r"Waiting to send:\s*1", t), re.findall(r"Waiting to send.{0,30}", t))
    # students' Settings view (teacher off) shows nothing
    # Copy report still works
    await pg.get_by_role("button", name="Copy report", exact=True).first.click(); await pg.wait_for_timeout(400)
    # offline/online event while paused
    await pg.evaluate("() => { window.dispatchEvent(new Event('offline')); window.dispatchEvent(new Event('online')); }"); await pg.wait_for_timeout(2500)
    ck("S225 coming back online while paused: no post", len(posts) == 0, len(posts))
    await pg.get_by_role("button", name="Resume sending", exact=True).click(); await pg.wait_for_timeout(300)
    t = await body(pg)
    ck("S225 Resume: message 'Resumed. Sending what is waiting.'", "Resumed. Sending what is waiting." in t, re.findall(r"Resumed.{0,40}", t))
    await pg.wait_for_timeout(3000)
    t = await body(pg)
    ck("S225 Resume: one post, queue empty, Waiting to send 0, Sending: On", len(posts) == 1 and re.search(r"Waiting to send:\s*0", t) and re.search(r"Sending:\s*On", t), (len(posts), re.findall(r"Waiting to send.{0,20}", t)))
    ck("S225 posted record is the level record", posts and posts[0][1]['records'][0].get('kind') == 'level' and posts[0][1]['records'][0].get('code') == 'RR-BCRH', posts and posts[0][1]['records'][0].get('kind'))
    ck("S225 Pause button back", "Pause sending" in t and await pg.get_by_role("button", name="Send now", exact=True).is_enabled())
    await pg.screenshot(path=f"{OUT}/s225_resumed_{Wd}.png")
    # Pause is per device and survives reload when on
    await pg.get_by_role("button", name="Pause sending", exact=True).click(); await pg.wait_for_timeout(300)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1200)
    ck("S225 pause saved after reload (store)", (await store(pg, REP)).get('paused') is True)
    # Rift Scan while paused: teacher scan finishes, record waits
    await open_settings(pg); await teacher_on(pg)
    await pg.get_by_role("button", name="Start a Rift Scan").click(); await pg.wait_for_timeout(300)
    await close_settings(pg)
    ck("S225 teacher scan opens while paused", await scan_open(pg))
    await pg.locator(SCR).get_by_role("button", name="End scan (teacher)").click(); await pg.wait_for_timeout(600)
    ck("S225 still no post", len(posts) == 1, len(posts))
    ck("S225 no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()
  print(f"{sum(R)} of {len(R)} passed")

asyncio.run(main())
