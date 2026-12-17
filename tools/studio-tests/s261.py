"""S-261 (the baseline Rift Scan in three parts after W1-L1, W1-L2, W1-L3) in headless Chrome, tap path.
Usage: python3 -I s261.py WIDTH HEIGHT  (serve dist under /rift-runners-studio/ on port 8765 first)
Helpers copied from s219_221.py. Wins are set in saved progress, so no battle is played here.
"""
import asyncio, sys, re, json, os
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
REP = 'rift_runners_report_v1'
SCAN = 'rift_runners_scan_v1'
OUT = "/tmp/s261-shots"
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

NUM = re.compile(r"\b\d+\s*(%|percent|words a minute|wcpm|of \d+|right|wrong|correct|score)\b|\bCorrect\b|\bWrong\b|\bIncorrect\b|\bTimer\b|\d+:\d\d", re.I)

async def tap_story(pg, tag):
  t = await stext(pg)
  ck(f"{tag} story heading and tap line", "Story" in t and "Read the story to yourself. Press Done when you finish." in t, t[:160])
  ck(f"{tag} story: no numbers, score or timer", not NUM.search(t), NUM.search(t).group(0) if NUM.search(t) else "")
  words = await pg.locator(SCR + " button").filter(has_text=re.compile(r"^[A-Za-z']+[.,!?]?$")).count()
  ck(f"{tag} story words are buttons (tap to hear)", words >= 30, words)
  await pg.locator(SCR).get_by_role("button", name="Done", exact=True).click(); await pg.wait_for_timeout(700)

async def answer_question(pg, tag, story_first_sentence):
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


def W(*ids):
  return {i: {"easy": 1} for i in ids}

async def set_wins(pg, ids):
  await pg.evaluate("""(a) => { const k = a[0]; const p = JSON.parse(localStorage.getItem(k));
    p.levelDifficultyStars = a[1]; p.wins = Object.keys(a[1]).length; p.losses = 0;
    p.levelWins = Object.fromEntries(Object.keys(a[1]).map(x => [x, 1])); localStorage.setItem(k, JSON.stringify(p)); }""", [KEY, W(*ids)])
  await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1800)

async def run_part(pg, n, first_word, last):
  t = await stext(pg)
  ck(f"P{n} intro: part {n} of 3 line and Spanish", f"Gear check, part {n} of 3. A few words and one short story. There is no timer." in t and f"Prueba del equipo, parte {n} de 3" in t, t[:220])
  ck(f"P{n} intro: no 'Before your first mission'", "Before your first mission" not in t)
  await pg.screenshot(path=f"{OUT}/s261_intro{n}_{Wd}.png")
  await press_start(pg)
  w0 = await current_word(pg)
  ck(f"P{n} first word is {first_word}", w0 == first_word, w0)
  seen = []
  for i in range(20):
    if await pg.locator(SCR).get_by_text("Word check", exact=True).count() == 0: break
    w, plays, got = await pick_tap(pg, want_right=True)
    seen.append(w)
  ck(f"P{n} 16 words, then the story", len(seen) == 16 and "Story" in await stext(pg), seen)
  sents = await pg.evaluate("() => [...document.querySelectorAll('[data-testid=rift-scan-screen] p')].map(p => p.innerText.trim()).filter(x => x.split(' ').length > 3)")
  first_sentence = next((s for s in sents if not s.startswith("Read the story")), "")
  await tap_story(pg, f"P{n} story")
  for q in range(2): await answer_question(pg, f"P{n} q{q+1}", first_sentence[:25] if first_sentence else "zzzz")
  await pg.wait_for_timeout(1500)
  t = await stext(pg)
  if last:
    ck(f"P{n} done: Gear calibrated and thanks", "Gear calibrated" in t and "Thanks, runner. Your gear is ready." in t, t[:200])
  else:
    ck(f"P{n} done: Part {n} of 3 done and the next part line", f"Part {n} of 3 done" in t and "Nice work, runner. The next part comes after your next level." in t and "Buen trabajo." in t, t[:220])
  ck(f"P{n} done: cogs line and Spanish", "You earned 10 cogs for finishing." in t and "Ganaste 10 engranajes por terminar." in t, t[:300])
  ck(f"P{n} done: no score shown", not NUM.search(t.replace("10 cogs", "").replace("1 of 3", "").replace("2 of 3", "")), NUM.search(t).group(0) if NUM.search(t) else "")
  sw = await pg.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth + 1")
  btn = pg.locator(SCR).get_by_role("button", name="Continue")
  box = await btn.bounding_box()
  ck(f"P{n} done: no sideways scroll, Continue on screen", sw and box and box['y'] + box['height'] <= Ht, box)
  await pg.screenshot(path=f"{OUT}/s261_done{n}_{Wd}.png")
  await btn.click(); await pg.wait_for_timeout(1200)
  ck(f"P{n} Continue closes the scan", not await scan_open(pg))

async def main():
  os.makedirs(OUT, exist_ok=True)
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    posts = []
    pg = await new_ctx(b, posts)
    await save_code(pg, 'RR-BCRH')
    ck("A code saved, no level won: no scan", not await scan_open(pg))
    hit = await pg.evaluate("""() => { const b = [...document.querySelectorAll('button')].find(e => /Jump Straight to Battle/.test(e.innerText)); if (!b) return 'none'; b.scrollIntoView({block: 'center'});
      const r = b.getBoundingClientRect(); const top = document.elementFromPoint(r.x + r.width/2, r.y + r.height/2); return b.contains(top) ? 'reachable' : 'covered'; }""")
    ck("A Level 1 can start before any scan", hit == 'reachable', hit)
    await tap_only(pg)
    await set_wins(pg, ['w1-l1'])
    ck("A W1-L1 won: part 1 shows", await scan_open(pg))
    await run_part(pg, 1, 'cab', False)
    ck("P1 no scan record sent or queued", not [r for (u, bd) in posts for r in bd['records'] if r.get('kind') == 'scan'] and not [r for r in (await store(pg, REP))['queue'] if r.get('kind') == 'scan'])
    shop = await store(pg, 'rift_runners_shop_v1')
    ck("P1 10 cogs paid", shop and shop.get('cogs') == 10, shop and shop.get('cogs'))
    sc = await store(pg, SCAN)
    ck("P1 part saved for the code", sc and 'RR-BCRH' in sc.get('parts', {}) and len(sc['parts']['RR-BCRH']['pieces']) == 1, json.dumps(sc)[:200])
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1500)
    ck("P1 reload: no part 2 before W1-L2 is won", not await scan_open(pg))
    await open_settings(pg); await teacher_on(pg)
    t = await body(pg)
    ck("T Teacher rows: due No, baseline parts done 1 of 3", "Rift Scan due: No" in t and "Baseline parts done: 1 of 3" in t, re.search(r"Rift Scan due:.{0,80}", t).group(0) if "Rift Scan due" in t else "")
    await close_settings(pg)
    # teacher mode stays on for the rest; turn it off by reload is not needed (End scan button only)
    await set_wins(pg, ['w1-l1', 'w1-l2'])
    ck("P2 W1-L2 won: part 2 shows", await scan_open(pg))
    await run_part(pg, 2, 'notch', False)
    shop = await store(pg, 'rift_runners_shop_v1')
    ck("P2 20 cogs in all", shop.get('cogs') == 20, shop.get('cogs'))
    await set_wins(pg, ['w1-l1', 'w1-l2', 'w1-l3'])
    ck("P3 W1-L3 won: part 3 shows", await scan_open(pg))
    await run_part(pg, 3, 'steam', True)
    await pg.wait_for_timeout(3000)
    recs = [r for (u, bd) in posts for r in bd['records'] if r.get('kind') == 'scan'] + [r for r in (await store(pg, REP))['queue'] if r.get('kind') == 'scan']
    ck("P3 one scan record", len(recs) == 1, len(recs))
    if recs:
      r = recs[0]
      print("   record:", json.dumps(r)[:700])
      ck("P3 record: start, 12 groups, 3 tap stories", r['reason'] == 'start' and len(r['groups']) == 12 and len(r['passages']) == 3 and all(x['mode'] == 'tap' for x in r['passages']))
      ck("P3 record: three parts after W1-L1, L2, L3 with battles 1, 2, 3", [x['after'] for x in r.get('pieces', [])] == ['w1-l1', 'w1-l2', 'w1-l3'] and [x['battles'] for x in r['pieces']] == [1, 2, 3], r.get('pieces'))
      ck("P3 record: checker tap 48", r['checker'].get('tap') == 48, r['checker'])
    shop = await store(pg, 'rift_runners_shop_v1')
    ck("P3 30 cogs in all", shop.get('cogs') == 30, shop.get('cogs'))
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(1500)
    ck("P3 reload: nothing due", not await scan_open(pg))
    await set_wins(pg, ['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4', 'w1-l5'])
    ck("R no re-scan after W1-L5", not await scan_open(pg))
    await set_wins(pg, ['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4', 'w1-l5', 'w2-l5'])
    if os.environ.get('BEFORE_S264'):  # Test 122 (Studio e9dde1c) ran with this set: W2-L5 still brought a re-scan
      t = await stext(pg)
      ck("R World 2 boss win: whole re-scan with the 'again' intro", "Time to calibrate your gear again." in t, t[:200])
    else:  # S-264: only two scans; no boss level brings a scan
      ck("R no re-scan after the World 2 boss (S-264)", not await scan_open(pg))
    ck("R console clean", not pg._errs, pg._errs[:3])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed at {Wd} x {Ht}")

asyncio.run(main())
