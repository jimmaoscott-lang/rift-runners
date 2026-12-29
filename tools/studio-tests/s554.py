"""S-554: the first scan and the end scan, three parts each, in headless Chrome (tap path).
Usage: python3 -I s554.py WIDTH HEIGHT PORT SNAP.json OUT_FOLDER [CLIPS]
Serve dist under /rift-runners-studio/ first (range_server.py). SNAP.json: run studio-code/S-554/s554.test.mts in the Studio copy with SNAP=1
(the saved game after 0 to 6 parts, so every part is its own page). CLIPS (any word) also checks that the three part lines have clips (after S-555).
Math.random is fixed, so the first sound button is always the word."""
import asyncio, json, re, sys
from playwright.async_api import async_playwright
Wd, Ht, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; SNAP = json.load(open(sys.argv[4])); OUT = sys.argv[5]; CLIPS = len(sys.argv) > 6
URL, KEY, SCR = f"http://localhost:{PORT}/rift-runners-studio/", 'rift_runners_gemini_w1l1_v1', "[data-testid=rift-scan-screen]"
ONE, END, R, T = ['w1-l1', 'w1-l2', 'w1-l3'], ['w8-l1', 'w8-l2', 'w8-l3'], [], SNAP['text']
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: {n}" + (f"  {str(d)[:260]}" if d and not ok else ""))
async def page(b, wins, store, battles=None):
  c = await b.new_context(viewport={"width": Wd, "height": Ht}); posts = []
  await c.add_init_script("Math.random = () => 0.999;")
  async def sheet(route, req):
    body = json.loads(req.post_data) if req.method == 'POST' else {'records': []}; posts.extend(body['records'])
    await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'}, body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
  await c.route('https://script.google.com/**', sheet); await c.route('https://rift-runners-speech.jimmaoscott.workers.dev/**', lambda r: r.abort())
  p = await c.new_page(); errs = []; p.on("pageerror", lambda e: errs.append(str(e)))
  p.on("console", lambda m: errs.append(m.text) if m.type == "error" and not re.search("speech|worker|Failed to load resource", m.text, re.I) else None)
  await p.goto(URL, wait_until="networkidle"); await p.get_by_role("button", name=re.compile("^Yes")).first.click(); await p.wait_for_timeout(500)
  await p.evaluate("""([k, w, store, n]) => { for (const [a, b] of Object.entries(store)) localStorage.setItem(a, b); const p = JSON.parse(localStorage.getItem(k));
    p.levelDifficultyStars = Object.fromEntries(w.map((x) => [x, { easy: 1 }])); p.levelWins = Object.fromEntries(w.map((x) => [x, 1])); p.wins = n; p.losses = 0; p.settings.tapOnlyMode = true; localStorage.setItem(k, JSON.stringify(p)); }""", [KEY, wins, store, battles or 90])
  await p.reload(wait_until="networkidle"); await p.wait_for_timeout(1200); return p, posts, errs
async def text(p): return re.sub(r"\s+", " ", await p.inner_text(SCR)) if await p.locator(SCR).count() else ""
btn = lambda p, n: p.locator(SCR).get_by_role("button", name=n, exact=True)
async def fits(p, tag):
  o = await p.evaluate("""(s) => { const d = document.querySelector(s + ' [role=dialog]'), r = d.getBoundingClientRect(); return [document.documentElement.scrollWidth <= innerWidth + 1, r.top >= 0 && r.bottom <= innerHeight + 1, d.scrollWidth <= d.clientWidth + 1]; }""", SCR)
  ck(f"{tag} fits the screen", all(o), o)
async def cogs(p): return (json.loads(await p.evaluate("localStorage.getItem('rift_runners_shop_v1')") or '{}')).get('cogs', 0)
async def part(b, i):
  end, k = i >= 3, i % 3; n = k + 1; tag = f"{'End' if end else 'First'} part {n}"; f = f"{OUT}/{'end' if end else 'first'}{n}"
  p, posts, errs = await page(b, ONE + END[:n] if end else ONE[:n], SNAP['stores'][i]); t = await text(p)
  ck(f"{tag}: opens by itself with its line in English and Spanish", T['partIntro'][k] in t and T['partIntroEs'][k] in t, t); await fits(p, f"{tag} intro"); had = await cogs(p); await p.screenshot(path=f"{f}_intro_{Wd}.png")
  await btn(p, "Start").click(); await p.wait_for_timeout(300); seen = []; await fits(p, f"{tag} words")
  while await p.get_by_test_id("scan-word").count() and len(seen) < 20:
    seen.append((await p.get_by_test_id("scan-word").inner_text()).strip()); await btn(p, "Sound 1").click(); await btn(p, "Next").click(); await p.wait_for_timeout(880)
  ck(f"{tag}: its own 16 words in order", seen == SNAP['words'][k * 16:n * 16], seen); await p.wait_for_timeout(200)
  t = await text(p); ck(f"{tag}: its story", SNAP['stories'][k] in t, t); await btn(p, "Done").click(); await p.wait_for_timeout(300)
  for q in (0, 1):
    a = p.locator(SCR + " button").filter(has_text=re.compile(r"\w")).filter(has_not_text=re.compile("^Next$|End scan")); m = await a.count()
    for j in range(m - 1, -1, -1):
      if (await a.nth(j).inner_text()).split() and await btn(p, "Next").is_disabled(): await a.nth(j).click(); await p.wait_for_timeout(60)
    await btn(p, "Next").click(); await p.wait_for_timeout(950)
  t = await text(p); last = k == 2
  ck(f"{tag}: done screen", ("Gear calibrated" in t) if last else (f"Part {n} of 3 done" in t and T['partDoneLine'] in t), t); ck(f"{tag}: cogs line", T['cogsLine'] in t, t); await fits(p, f"{tag} done"); await p.screenshot(path=f"{f}_done_{Wd}.png")
  await btn(p, "Continue").click(); await p.wait_for_timeout(1500)
  recs = [r for r in posts if r['kind'] == 'scan' and (r['reason'] != 'start') == end]; # the saved game also sends its waiting first record
  ck(f"{tag}: {'one record' if last else 'no record yet'}", len(recs) == (1 if last else 0), len(recs))
  if last and recs:
    r = recs[0]; ck(f"{tag}: the record", r['reason'] == ('end' if end else 'start') and len(r['groups']) == 12 and len(r['passages']) == 3 and [x['after'] for x in r['pieces']] == (END if end else ONE), r)
  ck(f"{tag}: back to the title, nothing due", not await p.locator(SCR).count()); now = await cogs(p); ck(f"{tag}: pays 10 cogs", now == had + 10, (had, now)); ck(f"{tag}: console clean", not errs, errs[:3])
async def rest(b):
  p, _, e = await page(b, ONE + ['w1-l5', 'w4-l5', 'w7-l5'], SNAP['stores'][3]); ck("No scan before World 8", not await p.locator(SCR).count())
  p, _, e = await page(b, ONE + END + ['w8-l4'], SNAP['stores'][6]); ck("Nothing left before the final boss", not await p.locator(SCR).count()); ck("Its console is clean", not e, e[:3])
  p, _, e = await page(b, ONE + END[:1], SNAP['stores'][3]); await p.locator(SCR).get_by_role("button", name=re.compile("Read|Hear", re.I)).first.click(); await p.wait_for_timeout(300); ck("The speaker on the part line gives no error", not e, e[:3])
  if CLIPS:
    m = await p.evaluate("fetch('assets/audio/ui/manifest.json').then((r) => r.json())"); ck("The three part lines have clips", all(f"scan.part{i}of3" in m['en'] for i in (1, 2, 3)))
async def main():
  async with async_playwright() as pw:
    b = await pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required", "--mute-audio"])
    res = await asyncio.gather(*[part(b, i) for i in range(6)], rest(b), return_exceptions=True)
    for x in res:
      if isinstance(x, Exception): ck("a page stopped", False, repr(x))
    await b.close()
  print(f"{sum(R)} of {len(R)} passed at {Wd} x {Ht}"); sys.exit(0 if all(R) else 1)
asyncio.run(main())
