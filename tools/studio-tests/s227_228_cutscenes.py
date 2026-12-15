"""S-227 and S-228 checks (voice restart fix, scripts, boss victory skipped). Usage: python3 -I s227_228_cutscenes.py WIDTH HEIGHT [PORT]. Helpers copied from s224_225.py, whose header follows.
S-224 (More below cue) and S-225 (pause sending) checks. Copy of s223_layout.py helpers plus start_battle/end_battle from s216_218.py. Usage: python3 -I s224_225.py WIDTH HEIGHT. Serve dist under /rift-runners-studio/ on port 8765 first.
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
URL = f"http://localhost:{sys.argv[3] if len(sys.argv) > 3 else 8765}/rift-runners-studio/"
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
  await ctx.add_init_script("(() => { window.__imgs = []; window.__plays = []; const pl = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.__plays.push(Date.now()); return pl.apply(this, arguments); }; })();")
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
async def open_level_cutscene(pg, world, num):
  await pg.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await pg.wait_for_timeout(300)
  await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", str(num))
  await pg.wait_for_timeout(300)
  await pg.get_by_role("button", name=re.compile("With Opening Cutscene")).first.click(); await pg.wait_for_timeout(900)

async def report_next(pg):
  nb = pg.get_by_role("button", name=re.compile(r"^Next"))
  if await nb.count(): await nb.first.click()
  await pg.wait_for_timeout(1200)

async def plays(pg): return await pg.evaluate("() => window.__plays.length")
async def scene_text(pg): return re.sub(r"\s+", " ", await pg.inner_text("body"))

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    posts = []
    # ---- A: the voice does not restart when the app redraws (voice picker opens at 3 s)
    pg = await seeded_ctx(b, posts)
    await open_level_cutscene(pg, 1, 2)
    t = await scene_text(pg); ck("A W1-L2 opening shows", "Scene 1 of 2" in t, t[:120])
    await pg.wait_for_timeout(2500)
    n0 = await plays(pg); ck("A the first line is playing once", n0 == 1, n0)
    await pg.get_by_role("button", name=re.compile("Voice: ")).first.click(); await pg.wait_for_timeout(1200)
    n1 = await plays(pg); ck("A opening the voice picker does not restart the line", n1 == n0, f"{n0} -> {n1}")
    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(1500)
    ck("A closing it does not restart the line", await plays(pg) == n0, await plays(pg))
    ck("A still on scene 1", "Scene 1 of 2" in await scene_text(pg))
    ck("A no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()

    # ---- B: new words show (opening of a level that had no voice, a rewritten one)
    pg = await seeded_ctx(b, posts)
    await open_level_cutscene(pg, 1, 3)
    t = await scene_text(pg); ck("B W1-L3 opening scene 1 of 2", "Scene 1 of 2" in t)
    nxt = pg.get_by_role("button", name="Next", exact=True)
    await pg.wait_for_timeout(500)
    if await nxt.count(): await nxt.first.click(); await pg.wait_for_timeout(1500)
    t = await scene_text(pg)
    ck("B scene 2 says Frost Totems cannot hit fliers", "Frost Totems cannot hit fliers" in t or "Archer Towers shoot the bats down" in t, t[:300])
    await pg.context.close()

    # ---- C: boss victory has no scene; a normal victory does; a defeat does
    for world, lvl, boss in [(1, 5, True), (2, 5, True), (1, 4, False)]:
      pg = await seeded_ctx(b, posts)
      await start_battle(pg, world, lvl, "Easy")
      await end_battle(pg, True)
      ck(f"C W{world}-L{lvl} Level Report shows first", "Hide report" in await scene_text(pg))
      await report_next(pg)
      t = await scene_text(pg)
      tag = f"W{world}-L{lvl}"
      if boss:
        ck(f"C {tag} boss win: no victory scene (straight to the results)", "Scene 1 of" not in t and "The Rift Warden" not in t, t[:160])
        # Dec 14: W1-L5, W2-L5 and W3-L6 now play a boss victory video (Skip), then the results.
        vid = await pg.locator("video").count()
        ck(f"C {tag} boss win: victory video plays", vid > 0, t[:160])
        if vid:
          await pg.get_by_role("button", name="Skip").first.click(); await pg.wait_for_timeout(1500)
          t = await scene_text(pg)
        ck(f"C {tag} boss win: results or report on screen", re.search(r"Level Report|Victory|Rift Sealed|Next|Menu|Replay", t) is not None, t[:200])
      else:
        ck(f"C {tag} normal win: victory scene plays", "Scene 1 of 2" in t, t[:160])
      ck(f"C {tag} no console errors", not pg._errs, pg._errs[:3])
      await pg.context.close()
    pg = await seeded_ctx(b, posts)
    await start_battle(pg, 2, 5, "Easy")
    await end_battle(pg, False)
    await pg.get_by_role("button", name="Hide report").first.click()
    t = ""  # Dec 14: the caption pages with the recorded voice, so wait for the second line
    for _i in range(30):
      await pg.wait_for_timeout(500); t2 = await scene_text(pg)
      if "Scene 1 of 1" not in t2: break
      t = t2
      if "Rail Turrets pierce his armor" in t: break
    ck("C W2-L5 defeat scene shows the new tip", "Scene 1 of 1" in t and "Rail Turrets pierce his armor" in t, t[:300])
    await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
