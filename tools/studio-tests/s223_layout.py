"""S-222 and S-223 layout checks (copy of s219_221.py plus lay(): action buttons and card inside the window, no space before punctuation, story text size, lit sentence). Same usage as s219_221.py.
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

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    # ---------- A: order, lock, intro ----------
    posts = []
    pg = await new_ctx(b, posts)
    ck("A no scan before the code card is answered", not await scan_open(pg))
    await save_code(pg, 'RR-BCRH')
    ck("A after a code: the Rift Scan shows", await scan_open(pg))
    t = await stext(pg)
    ck("A intro: title, start intro, Start", "Calibrating your rift gear" in t and "Before your first mission, your gear needs a reading check." in t and "Start" in t, t[:200])
    ck("A intro: Spanish caption", "Antes de tu primera misión" in t)
    ck("A intro: no End scan button for a student", "End scan" not in t)
    await pg.screenshot(path=f"{OUT}/s220_intro_{Wd}.png")
    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(500)
    ck("A Escape does not close the scan", await scan_open(pg))
    # A student cannot reach the level buttons under the scan.
    hit = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(e => /Jump Straight to Battle/.test(e.innerText)); if (!b) return 'none'; b.scrollIntoView({block: 'center'});
      const r = b.getBoundingClientRect(); const top = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2); return b.contains(top) ? 'reachable' : 'covered'; }""")
    ck("A Jump Straight to Battle is covered by the scan", hit == 'covered', hit)
    # voice: intro speaker plays a recorded clip, never the computer voice
    got = await play_of(pg, pg.locator(SCR).get_by_role("button", name=re.compile("Read directions aloud|aloud", re.I)).first, UMAN)
    tts = await pg.evaluate("() => window.__tts")
    ck("A intro speaker plays the recorded scan.intro clip (no computer voice)", not tts and got == 'scan.intro', (tts, got))
    sw = await pg.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1")
    ck("A no sideways scroll", sw)
    # ---------- B: tap path ----------
    await tap_only(pg)
    ck("B reload mid-intro: scan still shows (still due)", await scan_open(pg))
    await press_start(pg)
    t = await stext(pg)
    ck("B tap path line", "Read the word. Tap the one you read." in t, t[:200])
    for nm, key in [("Read note aloud", "scan.madeUp"), ("Read directions aloud", "scan.wordsTap")]:
      got = await play_of(pg, pg.locator(SCR).get_by_role("button", name=nm).first, UMAN)
      ck(f"G {key} speaker plays its recorded clip", got == key, got)
    ck("B made-up note and Spanish", "Some words are made up. Read them the way they are spelled." in t and "Algunas palabras son inventadas" in t)
    ck("B word screen: no numbers or timer", not NUM.search(t), NUM.search(t).group(0) if NUM.search(t) else "")
    await pg.screenshot(path=f"{OUT}/s220_word_tap_{Wd}.png")
    btns = choice_buttons(pg)
    n = await btns.count()
    labels = [await btns.nth(i).inner_text() for i in range(n)]
    ck("B three sound buttons", n == 3, labels)
    # Next is disabled until a choice is picked
    nx = pg.locator(SCR).get_by_role("button", name="Next", exact=True)
    ck("B Next waits for a pick", await nx.is_disabled())
    words_seen = []
    # Word 1: hear it first, then pick the right sound (counts as not right: heard first). Then miss on purpose.
    for i in range(14):
      if await pg.locator(SCR).get_by_text("Word check", exact=True).count() == 0: break
      w, plays, got = await pick_tap(pg, want_right=(i == 0), hear_first=(i == 0))
      words_seen.append(w)
      if i == 0:
        ck("B the three sound buttons play three different words, one is the word", len(set(plays)) == 3 and w in plays, plays)
        ck("B Got it after an answer", got)
    print("   words seen:", words_seen)
    # Stop rule: depends on how many blind picks were right; the record says.
    t = await stext(pg)
    in_story = "Story" in t and "Read the story to yourself" in t
    ck("B word check ends and the first story shows", in_story, t[:120])
    ck("B 8 misses (heard first counts as a miss): stop after group 2", len(words_seen) == 8, words_seen)
    first_sentence = ""
    if in_story:
      sents = await pg.evaluate("() => [...document.querySelectorAll('[data-testid=rift-scan-screen] p')].map(p => p.innerText.trim()).filter(x => x.split(' ').length > 3)")
      first_sentence = next((s for s in sents if not s.startswith("Read the story")), "")
      await pg.screenshot(path=f"{OUT}/s220_story_tap_{Wd}.png")
      await tap_story(pg, "B passage 1")
      await pg.screenshot(path=f"{OUT}/s220_question_{Wd}.png")
      for q in range(2): await answer_question(pg, f"B p1 q{q+1}", first_sentence[:25] if first_sentence else "zzzz")
      for pn in (2, 3):
        t = await stext(pg)
        if "Story" not in t: break
        await tap_story(pg, f"B passage {pn}")
        for q in range(2): await answer_question(pg, f"B p{pn} q{q+1}", "zzzz")
    await pg.wait_for_timeout(1500)
    t = await stext(pg)
    ck("B done: Gear calibrated and the thanks line", "Gear calibrated" in t and "Thanks, runner. Your gear is ready." in t and "Gracias. Tu equipo está listo." in t, t[:200])
    await pg.screenshot(path=f"{OUT}/s220_done_{Wd}.png")
    rep = await store(pg, REP)
    scans_q = [r for r in rep['queue'] if r.get('kind') == 'scan']
    scan_posts = [(u, r) for (u, body) in posts for r in body['records'] if r.get('kind') == 'scan']
    ck("B one scan record made before Continue (queued or sent)", len(scans_q) + len(scan_posts) >= 1 and rep['scans'] == 1, (len(scans_q), len(scan_posts), rep['scans']))
    await pg.wait_for_timeout(2500)
    scan_posts = [(u, r) for (u, body) in posts for r in body['records'] if r.get('kind') == 'scan']
    ck("B the scan record posts to the S-221 address", scan_posts and all(u.startswith(ADDR) for u, _ in scan_posts), [u for u, _ in scan_posts][:1])
    if scan_posts:
      rec = scan_posts[0][1]
      print("   scan record:", json.dumps(rec)[:900])
      ck("B record: code RR-BCRH, reason start, checker tap", rec.get('code') == 'RR-BCRH' and rec.get('reason') == 'start', {k: rec.get(k) for k in ('code', 'reason', 'checker')})
      ck("B record: no names, typed text or audio", not re.search(r'"(name|first|last|audio|heardText|typed)"', json.dumps(rec)))
      ck("B record: three passages tapped (no words a minute)", len(rec.get('passages', [])) in (1, 3) and all(pp.get('mode') == 'tap' and not pp.get('wcpm') for pp in rec.get('passages', [])), rec.get('passages'))
      missed = rec.get('missed', [])
      hf = [m for m in missed if m.get('heard') or m.get('heardFirst')]
      ck("B record: the word heard first is marked", any((m.get('w') or m.get('word')) == words_seen[0] for m in hf) or any(words_seen[0] in json.dumps(g) for g in rec.get('groups', []) if 'heard' in json.dumps(g)), json.dumps(missed)[:200])
    await pg.locator(SCR).get_by_role("button", name="Continue").click(); await pg.wait_for_timeout(1200)
    ck("B Continue: scan closed, title open", not await scan_open(pg))
    hit = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(e => /Jump Straight to Battle/.test(e.innerText)); if (!b) return 'none'; b.scrollIntoView({block: 'center'});
      const r = b.getBoundingClientRect(); const top = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2); return b.contains(top) ? 'reachable' : 'covered'; }""")
    ck("B levels open again", hit == 'reachable', hit)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1500)
    ck("B reload: no scan (done)", not await scan_open(pg))
    # ---------- D: Teacher Mode ----------
    await open_settings(pg); await teacher_on(pg)
    t = await body(pg)
    ck("D Teacher report: Rift Scan due: No, Scans on this device: 1", "Rift Scan due: No" in t and "Scans on this device: 1" in t, re.search(r"Rift Scan due:.{0,60}", t).group(0) if "Rift Scan due" in t else "")
    ck("D S-221: Sending to Teacher Sheet", re.search(r"Sending to:\s*Teacher Sheet", t) is not None, re.search(r"Sending to:.{0,40}", t).group(0) if "Sending to" in t else "")
    sk = pg.get_by_role("button", name="Skip the scan that is due")
    ck("D Skip is off when nothing is due", await sk.is_disabled())
    await pg.get_by_role("button", name="Start a Rift Scan").click(); await pg.wait_for_timeout(400)
    ck("D Start a Rift Scan: due teacher", "Rift Scan due: teacher" in await body(pg))
    await pg.screenshot(path=f"{OUT}/s220_teacher_rows_{Wd}.png", full_page=False)
    await close_settings(pg)
    ck("D closing Settings shows the scan", await scan_open(pg))
    t = await stext(pg)
    ck("D teacher scan: the 'again' intro", "Time to calibrate your gear again." in t, t[:150])
    ck("D End scan (teacher) shows in Teacher Mode", "End scan (teacher)" in t)
    await pg.locator(SCR).get_by_role("button", name="End scan (teacher)").click(); await pg.wait_for_timeout(700)
    ck("D End scan closes it", not await scan_open(pg))
    rep2 = await store(pg, REP)
    ck("D End scan makes no record", rep2['scans'] == 1)
    await open_settings(pg); t = await body(pg)
    end_left = re.search(r"Rift Scan due:\s*(\S+)", t).group(1) if "Rift Scan due" in t else "?"
    print("   after End scan, due:", end_left)
    await close_settings(pg)
    came_back = await scan_open(pg)
    print("   after End scan and Settings closed, scan back:", came_back)
    ck("D S-222: End scan takes back the teacher scan (due No, it does not come back)", end_left == 'No' and not came_back, (end_left, came_back))
    if came_back:
      await pg.locator(SCR).get_by_role("button", name="End scan (teacher)").click(); await pg.wait_for_timeout(700)
    # Skip needs a scan that is due: ask for one again
    await open_settings(pg)
    await pg.get_by_role("button", name="Start a Rift Scan").click(); await pg.wait_for_timeout(400)
    await close_settings(pg)
    if await scan_open(pg):
      await pg.locator(SCR).get_by_role("button", name="End scan (teacher)").click(); await pg.wait_for_timeout(700)
    await open_settings(pg)
    if "Rift Scan due: No" in await body(pg):
      await pg.get_by_role("button", name="Start a Rift Scan").click(); await pg.wait_for_timeout(400)
    await pg.get_by_role("button", name="Skip the scan that is due").click(); await pg.wait_for_timeout(300)
    ck("D Skip asks first", "Skip the scan on this device? No record is made." in await body(pg))
    await pg.get_by_role("button", name="Skip scan", exact=True).click(); await pg.wait_for_timeout(400)
    t = await body(pg)
    ck("D after Skip: due No, still 1 scan", "Rift Scan due: No" in t and "Scans on this device: 1" in t)
    await close_settings(pg)
    ck("D after Skip: no scan", not await scan_open(pg))
    # ---------- G2: shared device: a second student code gets its own first scan ----------
    await open_settings(pg)
    if "Rift Scan due" not in await body(pg): await teacher_on(pg)
    await pg.get_by_label("Student code").fill("RR-6KTP"); await pg.get_by_role("button", name="Save code").first.click(); await pg.wait_for_timeout(500)
    t = await body(pg)
    saved2 = "RR-6KTP" in t
    ck("G2 S-222: a second code on this device: Rift Scan due: start", saved2 and "Rift Scan due: start" in t, re.search(r"Rift Scan due:.{0,20}", t).group(0) if "Rift Scan due" in t else t[:100])
    await pg.get_by_label("Student code").fill("RR-BCRH"); await pg.get_by_role("button", name="Save code").first.click(); await pg.wait_for_timeout(500)
    ck("G2 back to the first code: due No", "Rift Scan due: No" in await body(pg))
    await close_settings(pg)
    # ---------- E: boss win brings a re-scan ----------
    await pg.evaluate(f"() => {{ const p = JSON.parse(localStorage.getItem('{KEY}')); p.levelDifficultyStars = Object.assign(p.levelDifficultyStars || {{}}, {{'w1-l5': {{normal: 3}}}}); localStorage.setItem('{KEY}', JSON.stringify(p)); }}")
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1500)
    ck("E after a W1 boss win: the scan shows again", await scan_open(pg))
    t = await stext(pg)
    ck("E re-scan uses the 'again' intro", "Time to calibrate your gear again." in t, t[:120])
    ck("E no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()

    # ---------- F: Spanish off ----------
    pg = await new_ctx(b, [], spanish=False)
    await save_code(pg, 'RR-BCRH')
    t = await stext(pg)
    ck("F Spanish off: scan shows, no Spanish caption", "Calibrating" in t and "Antes de tu" not in t)
    await press_start(pg)
    ck("F Spanish off: no Spanish made-up note", "Algunas palabras" not in await stext(pg))
    await pg.context.close()

    await b.close()

    # ---------- C: mic path, fake mic and faked speech worker ----------
    b2 = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])
    calls = {"check": 0, "passage": 0}
    mode = {"check": "miss"}
    async def worker(route):
      u = route.request.url
      h = {"access-control-allow-origin": "*", "content-type": "application/json"}
      if u.endswith("/health"):
        await route.fulfill(status=200, headers=h, body='{"ok":true,"region":"test"}')
      elif "/check" in u:
        calls["check"] += 1
        if mode["check"] == "miss":
          await route.fulfill(status=200, headers=h, body=json.dumps({"status": "Success", "heard": "zzz", "word": {"error": "Omission", "phonemes": []}}))
        else:
          await route.fulfill(status=200, headers=h, body=json.dumps({"status": "NoMatch"}))
      elif "/passage" in u:
        calls["passage"] += 1
        await route.fulfill(status=500, headers=h, body='{"ok":false}')
      else:
        await route.abort()
    posts = []
    pg = await new_ctx(b2, posts, worker=worker)
    await pg.wait_for_timeout(1500)
    await save_code(pg, 'RR-BCRH')
    await press_start(pg)
    t = await stext(pg)
    ck("C mic path line", "Read the word out loud." in t, t[:120])
    await pg.screenshot(path=f"{OUT}/s220_word_mic_{Wd}.png")
    mic = pg.locator(SCR).get_by_role("button", name=re.compile("Read the word out loud")).last
    # 'again' first (worker hears nothing)
    mode["check"] = "nothing"
    await mic.click()
    for _ in range(30):
      await pg.wait_for_timeout(500)
      if "I did not catch that" in await stext(pg) or "Got it" in await stext(pg): break
      if _ == 6:
        try: await mic.click()  # submit now
        except Exception: pass
    t = await stext(pg)
    ck("C mic: nothing heard shows the 'again' line, same word", "I did not catch that. Say the word again." in t, f"checks {calls['check']}; " + t[:150])
    mode["check"] = "miss"
    w0 = await current_word(pg)
    await mic.click()
    for _ in range(30):
      await pg.wait_for_timeout(500)
      if await current_word(pg) != w0: break
      if _ == 6:
        try: await mic.click()
        except Exception: pass
    ck("C mic: a miss counts as an answer and the next word shows", await current_word(pg) != w0, f"{w0} -> {await current_word(pg)}; checks {calls['check']}")
    # finish the word check with misses via mic
    fell_back = False
    for i in range(14):
      t = await stext(pg)
      if "Word check" not in t: break
      w0 = await current_word(pg)
      mb = pg.locator(SCR).get_by_role("button", name=re.compile("Read the word out loud"))
      if not await mb.count():
        if not fell_back:
          fell_back = True
          ck("C mic blocked mid-scan (headless Chrome speech refuses): next word offers the tap path", "Read the word. Tap the one you read." in t and await choice_buttons(pg).count() == 3, t[:120])
        await pick_tap(pg, want_right=False); continue
      await mb.last.click()
      for _ in range(30):
        await pg.wait_for_timeout(400)
        if "Word check" not in await stext(pg) or await current_word(pg) != w0: break
        if _ == 6:
          try: await pg.locator(SCR + " button").filter(has_text=re.compile("Listening|Done|Stop|Check", re.I)).first.click(timeout=1000)
          except Exception: pass
    t = await stext(pg)
    ck("C mic misses: stop after two weak groups, story shows", "Story" in t, t[:150])
    ck("C aloud story line (fake mic, worker up)", "Read the story out loud, one line at a time." in t, t[:200])
    await lay(pg, "aloud story before start")
    await pg.screenshot(path=f"{OUT}/s220_story_aloud_{Wd}.png")
    # start reading, press Next through the lines; the faked /passage fails
    startb = pg.locator("[data-testid=scan-story-start]")
    await startb.click(); await pg.wait_for_timeout(1500)
    await lay(pg, "aloud recording")
    for _ in range(10):
      nb = pg.locator("[data-testid=scan-story-next]")
      if await nb.count() and await nb.first.is_enabled():
        await nb.first.click(); await pg.wait_for_timeout(900); await lay(pg, "aloud after Next")
      if "The mic stopped working" in await stext(pg): break
    for _ in range(20):
      if "The mic stopped working" in await stext(pg): break
      await pg.wait_for_timeout(500)
    t = await stext(pg)
    ck("C aloud story: a checker error shows the mic-failed line and the tap path", "The mic stopped working. Read the story to yourself, then press Done." in t and "Done" in t, f"passage calls {calls['passage']}; " + t[:200])
    await pg.screenshot(path=f"{OUT}/s220_micfailed_{Wd}.png")
    await pg.wait_for_timeout(500)
    await pg.locator(SCR).get_by_role("button", name="Done", exact=True).click(); await pg.wait_for_timeout(800)
    for pn in range(3):
      for q in range(2):
        if "Question" not in await stext(pg): break
        await answer_question(pg, f"C p{pn+1} q{q+1}", "zzzz")
      t = await stext(pg)
      if "Story" in t:
        if "Read the story out loud" in t:
          # read aloud again would hit the faked error; use the reader start then fail again
          await pg.locator("[data-testid=scan-story-start]").click(); await pg.wait_for_timeout(1500)
          for _ in range(10):
            nb = pg.locator("[data-testid=scan-story-next]")
            if await nb.count() and await nb.first.is_enabled(): await nb.first.click(); await pg.wait_for_timeout(900)
            if "The mic stopped working" in await stext(pg): break
          for _ in range(20):
            if "The mic stopped working" in await stext(pg): break
            await pg.wait_for_timeout(500)
        await pg.locator(SCR).get_by_role("button", name="Done", exact=True).click(); await pg.wait_for_timeout(800)
    await pg.wait_for_timeout(2500)
    t = await stext(pg)
    ck("C done", "Gear calibrated" in t, t[:150])
    scan_posts = [r for (u, body) in posts for r in body['records'] if r.get('kind') == 'scan']
    if scan_posts:
      rec = scan_posts[0]
      print("   mic scan record:", json.dumps(rec)[:700])
      ck("C record: words said, checked by azure", 'azure' in json.dumps(rec), json.dumps(rec)[:200])
    else:
      ck("C record posted", False, posts[:1])
    ck("C no console errors", not pg._errs, pg._errs[:3])
    await b2.close()
  print(f"{sum(R)} of {len(R)} passed")

asyncio.run(main())
