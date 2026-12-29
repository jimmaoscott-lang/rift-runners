"""S-535 and S-536: the grown Rift Scan in headless Chrome. Four baseline parts, the end scan, teacher rows, and the mic path for a sure and
an unsure answer. Usage: python3 -I s535.py WIDTH HEIGHT PORT SNAP.json OUT_FOLDER [DOUBT.json]
Serve dist under /rift-runners-studio/ first (range_server.py). SNAP.json: `npx tsx s535_snap.mts` in the Studio copy (the saved game after 0 to
4 parts, so each part is its own page and all run side by side). DOUBT.json: one saved checker answer with a doubt ("jog" said as "jug").
Math.random is fixed, so the first sound button is always the word. Clips are not needed and not checked."""
import asyncio, json, re, sys
from playwright.async_api import async_playwright
Wd, Ht, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; SNAP = json.load(open(sys.argv[4])); OUT = sys.argv[5]
DOUBT = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else None
URL, KEY, SCR = f"http://localhost:{PORT}/rift-runners-studio/", 'rift_runners_gemini_w1l1_v1', "[data-testid=rift-scan-screen]"
IDS, R, T = ['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4'], [], SNAP['text']
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: {n}" + (f"  {str(d)[:260]}" if d and not ok else ""))
async def page(b, wins, store, tap=True, worker=None):
  c = await b.new_context(viewport={"width": Wd, "height": Ht}, permissions=["microphone"]); posts = []
  await c.add_init_script("Math.random = () => 0.999;")
  async def sheet(route, req):
    body = json.loads(req.post_data) if req.method == 'POST' else {'records': []}; posts.extend(body['records'])
    await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'}, body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
  await c.route('https://script.google.com/**', sheet); await c.route('https://rift-runners-speech.jimmaoscott.workers.dev/**', worker or (lambda r: r.abort()))
  p = await c.new_page(); errs = []; p.on("pageerror", lambda e: errs.append(str(e)))
  p.on("console", lambda m: errs.append(m.text) if m.type == "error" and not re.search("speech|worker|Failed to load resource", m.text, re.I) else None)
  await p.goto(URL, wait_until="networkidle"); await p.get_by_role("button", name=re.compile("^Yes")).first.click(); await p.wait_for_timeout(500)
  await p.evaluate("""([k, w, store, tap]) => { for (const [a, b] of Object.entries(store)) localStorage.setItem(a, b); const p = JSON.parse(localStorage.getItem(k));
    p.levelDifficultyStars = Object.fromEntries(w.map((x) => [x, { easy: 1 }])); p.levelWins = Object.fromEntries(w.map((x) => [x, 1])); p.wins = w.length; p.losses = 0; p.settings.tapOnlyMode = tap; localStorage.setItem(k, JSON.stringify(p)); }""", [KEY, wins, store, tap])
  await p.reload(wait_until="networkidle"); await p.wait_for_timeout(1200); return p, posts, errs
async def text(p): return re.sub(r"\s+", " ", await p.inner_text(SCR)) if await p.locator(SCR).count() else ""
btn = lambda p, n: p.locator(SCR).get_by_role("button", name=n, exact=True)
async def fits(p, tag):
  o = await p.evaluate("""(s) => { const d = document.querySelector(s + ' [role=dialog]'), r = d.getBoundingClientRect(); return [document.documentElement.scrollWidth <= innerWidth + 1, r.top >= 0 && r.bottom <= innerHeight + 1, d.scrollWidth <= d.clientWidth + 1]; }""", SCR)
  ck(f"{tag} fits the screen", all(o), o)
async def cogs(p): return (json.loads(await p.evaluate("localStorage.getItem('rift_runners_shop_v1')") or '{}')).get('cogs', 0)
async def part(b, k):
  p, posts, errs = await page(b, IDS[:k + 1], SNAP['stores'][k]); t = await text(p); n = k + 1
  ck(f"P{n} intro in English and Spanish, with the cogs", T['partIntro'][k] in t and T['partIntroEs'][k] in t, t); await fits(p, f"P{n} intro"); had = await cogs(p); await p.screenshot(path=f"{OUT}/p{n}_intro_{Wd}.png")
  await btn(p, "Start").click(); await p.wait_for_timeout(300); seen = []; t = await text(p)
  ck(f"P{n} no made-up note", not re.search("made up|inventad", t), t); await fits(p, f"P{n} words"); await p.screenshot(path=f"{OUT}/p{n}_word_{Wd}.png")
  while await p.get_by_test_id("scan-word").count() and len(seen) < 20:
    seen.append((await p.get_by_test_id("scan-word").inner_text()).strip()); await btn(p, "Sound 1").click(); await btn(p, "Next").click(); await p.wait_for_timeout(880)
  ck(f"P{n} its own 16 words in order", seen == SNAP['words'][k * 16:n * 16], seen); await p.wait_for_timeout(200)
  t = await text(p); ck(f"P{n} the story", "Story" in t and (k < 3 or SNAP['story']['sentences'][0] in t), t); await fits(p, f"P{n} story"); await p.screenshot(path=f"{OUT}/p{n}_story_{Wd}.png")
  if k == 3:
    box = p.get_by_test_id("scan-story-box"); await box.evaluate("(e) => { e.scrollTop = e.scrollHeight }"); await p.wait_for_timeout(200)
    s = await p.evaluate("() => { const b = document.querySelector('[data-testid=scan-story-box]').getBoundingClientRect(), l = document.querySelector('[data-testid=scan-sentence-4]').getBoundingClientRect(); return [b.top, b.bottom, l.top, l.bottom]; }")
    ck("P4 the last line of the long story can be read", s[3] <= s[1] + 1 and s[2] >= s[0] - 1, s)
  await btn(p, "Done").click(); await p.wait_for_timeout(300)
  for q in (0, 1):
    t = await text(p)
    if k == 3: ck(f"P4 question {q + 1} and its three answers", SNAP['story']['questions'][q]['q'] in t and all(c in t for c in SNAP['story']['questions'][q]['choices']), t)
    if q == 1: await fits(p, f"P{n} question"); await p.screenshot(path=f"{OUT}/p{n}_question_{Wd}.png")
    a = p.locator(SCR + " button").filter(has_text=re.compile(r"\w")).filter(has_not_text=re.compile("^Next$|End scan")); m = await a.count(); done = False
    for i in range(m - 1, -1, -1):
      if len((await a.nth(i).inner_text()).split()) >= 1 and await btn(p, "Next").is_disabled(): await a.nth(i).click(); await p.wait_for_timeout(60)
    await btn(p, "Next").click(); await p.wait_for_timeout(950)
  t = await text(p); last = k == 3
  ck(f"P{n} done screen", ("Gear calibrated" in t) if last else (f"Part {n} of 4 done" in t and T['partDoneLine'] in t), t); ck(f"P{n} cogs line", T['cogsLine'] in t, t); await fits(p, f"P{n} done")
  await btn(p, "Continue").click(); await p.wait_for_timeout(1500)
  recs = [r for r in posts if r['kind'] == 'scan']; ck(f"P{n} {'one record' if last else 'no record yet'}", len(recs) == (1 if last else 0), len(recs))
  if last and recs:
    r = recs[0]; ck("P4 record: 16 groups right of 4, four stories, four parts", len(r['groups']) == 16 and all(g == {'g': g['g'], 'real': [4, 4]} for g in r['groups']) and len(r['passages']) == 4 and [x['after'] for x in r['pieces']] == IDS, r)
    ck("P4 nothing due after it", not await p.locator(SCR).count())
  now = await cogs(p); ck(f"P{n} pays 10 cogs", now == had + 10, (had, now)); ck(f"P{n} console clean", not errs, errs[:3])
async def rest(b):
  p, _, e = await page(b, IDS + ['w1-l5', 'w4-l5'], SNAP['stores'][4]); ck("E no scan after other bosses", not await p.locator(SCR).count())
  await p.get_by_role("button", name=re.compile(r"^Settings$|Open settings", re.I)).first.click(); await p.wait_for_timeout(500)
  await p.get_by_role('button', name=re.compile('Teacher Tools')).first.click(); await p.wait_for_timeout(300); i = p.locator('input#teacher-code-input'); await i.fill('rift2026'); await i.press('Enter'); await p.wait_for_timeout(600)
  t = re.sub(r"\s+", " ", await p.inner_text("body")); ck("T teacher rows: 4 of 4", "Baseline parts done: 4 of 4" in t, t[-300:])
  p, _, e = await page(b, IDS + ['w8-l5'], SNAP['stores'][4]); t = await text(p); ck("E Heart of the Rift won: the end scan opens", T['introAgain'] in t, t)
  await btn(p, "Start").click(); await p.wait_for_timeout(300); ck("E starts at the first word", (await p.get_by_test_id("scan-word").inner_text()).strip() == SNAP['words'][0]); ck("E console clean", not e, e[:3])
async def mic(b):
  say = {}
  async def worker(route):
    h = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'content-type': 'application/json'}; u = route.request.url
    if route.request.method == 'OPTIONS': return await route.fulfill(status=204, headers=h)
    if '/check' in u: say['asked'] = u.split('ref=')[1]; return await route.fulfill(status=200, headers=h, body=json.dumps(say['answer']))
    await route.fulfill(status=200, headers=h, body=json.dumps({'ok': True, 'region': 'eastus', 'status': 200}))
  p, _, e = await page(b, IDS[:1], SNAP['stores'][0], tap=False, worker=worker); await btn(p, "Start").click(); await p.wait_for_timeout(500)
  sure = lambda w: {"ok": True, "status": "Success", "heard": w, "word": {"w": w, "accuracy": 100, "error": "None", "phonemes": [{"p": x, "score": 100, "best": [{"p": x, "score": 100}]} for x in {'nab': 'næb', 'nix': 'nɪk', 'lax': 'læk', 'biz': 'bɪz'}[w]]}}
  for w in ('nab', 'nix', 'lax', 'biz'):
    say['answer'] = sure(w); m = p.get_by_test_id("scan-mic-button"); await m.click(); await p.wait_for_timeout(1300)
    if await p.get_by_test_id("scan-word").inner_text() == w and await m.count() and 'Next' in await m.inner_text(): await m.click()
    await p.wait_for_timeout(2200)
  now = (await p.get_by_test_id("scan-word").inner_text()).strip(); ck("M a sure answer moves on, no tap choices", now == 'jog' and say.get('asked') == 'biz', (now, say.get('asked')))
  say['answer'] = DOUBT; m = p.get_by_test_id("scan-mic-button"); await m.click(); await p.wait_for_timeout(1300)
  if await m.count() and 'Next' in await m.inner_text(): await m.click()
  await p.wait_for_timeout(1500); ck("M an unsure answer: the same word with its three sound buttons", (await p.get_by_test_id("scan-word").inner_text()).strip() == 'jog' and await btn(p, "Sound 1").count() == 1, await text(p)); await p.screenshot(path=f"{OUT}/mic_unsure_{Wd}.png"); ck("M console clean", not e, e[:3])
async def main():
  async with async_playwright() as pw:
    b = await pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream", "--mute-audio"])
    res = await asyncio.gather(*[part(b, k) for k in range(4)], rest(b), *([mic(b)] if DOUBT else []), return_exceptions=True)
    for x in res:
      if isinstance(x, Exception): ck("a page stopped", False, repr(x))
    await b.close()
  print(f"{sum(R)} of {len(R)} passed at {Wd} x {Ht}"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
