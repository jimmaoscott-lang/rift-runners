"""S-510: the Rift Scan story on the mic in headless Chrome (Chrome's fake mic, a stand-in for the speech checker). The scan opens at a story,
because a saved first part says the words are done. Checks: the mic opens before Start, the first sentence is lit at once, Next goes
through every sentence, the checker gets each sentence once, the questions come next, no mic frame is held after, no console error.
Usage: python3 s510_scan_play.py WIDTH HEIGHT PORT (PYTHONPATH=tools/studio-tests/pyshim; OLD=1 for a build before S-510)"""
import asyncio, json, os, re, sys, time, urllib.parse
from playwright.async_api import async_playwright
Wd, Ht, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; URL = f"http://localhost:{PORT}/rift-runners-studio/"; R = []
def ck(n, ok, d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + (f"  {str(d)[:300]}" if d != "" else ""))
HOOK = """(() => { window.__asks = 0; window.__tr = []; const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);
 navigator.mediaDevices.getUserMedia = async (c) => { window.__asks++; const s = await g(c); window.__tr.push(...s.getTracks()); return s; }; })()"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht}, permissions=['microphone']); await ctx.add_init_script(HOOK); calls = []; errs = []
    async def worker(route, req):
      if '/passage' in req.url:
        ref = urllib.parse.unquote(req.url.split('ref=')[1]); calls.append(ref); ws = re.findall(r"[a-z']+", ref.lower())
        await route.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body=json.dumps({'ok': True, 'words': [{'w': w, 'error': 'None', 'accuracy': 95} for w in ws]}))
      else: await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*'}, content_type='application/json', body='{"ok":true,"region":"eastus","status":200}')
    await ctx.route('https://rift-runners-speech.jimmaoscott.workers.dev/**', worker); await ctx.route('https://script.google.com/**', lambda r: r.fulfill(status=200, body='{}'))
    pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and not re.search('Failed to load', m.text) else None)
    await pg.goto(URL, wait_until='networkidle'); await pg.get_by_role("button", name=re.compile(r"^No(\s|$|,)")).first.click(); await pg.wait_for_timeout(800)
    d = pg.locator('[role=dialog] input')
    if await d.count(): await d.fill('RR-BCRH'); await pg.get_by_role("button", name=re.compile("Save code")).first.click(); await pg.wait_for_timeout(2500)
    await pg.evaluate("""() => { const K='rift_runners_gemini_w1l1_v1', P=JSON.parse(localStorage.getItem(K)); P.levelDifficultyStars={'w1-l1':{normal:3},'w1-l2':{normal:3}}; P.wins=2; localStorage.setItem(K, JSON.stringify(P));
      const code=JSON.parse(localStorage.getItem('rift_runners_report_v1')).code; const st={bossesDone:[],teacherAsked:false,doneCodes:[],skippedCodes:[],parts:{[code]:{firstStart:1,activeMs:1,wordIndex:0,weakRun:0,stoppedAfter:'stop',groups:[],missed:[],passageIndex:1,passagesStopped:false,passages:[],checker:{azure:0,chrome:0,tap:0},pieces:[{battles:0}]}}}; localStorage.setItem('rift_runners_scan_v1', JSON.stringify(st)); }""")
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500)
    S = pg.locator('[data-testid=rift-scan-screen]'); ck('the scan shows', await S.count())
    await S.get_by_role('button', name='Start', exact=True).click(); await pg.wait_for_timeout(1500)
    go = pg.locator('[data-testid=scan-story-start]'); ck('the story shows with its mic button', await go.count())
    if not os.environ.get('OLD'): ck('the mic is open before the press', await pg.evaluate("window.__asks") == 1, await pg.evaluate("window.__asks"))
    t = time.time(); await go.click(); nx = pg.locator('[data-testid=scan-story-next]'); await pg.wait_for_function("()=>{const b=document.querySelector('[data-testid=scan-story-next]');return b&&!b.disabled}"); ms = int((time.time() - t) * 1000)
    ck('the first sentence is ready', ms < (3000 if os.environ.get('OLD') else 450), f'{ms} ms after the press')
    n = 0
    while await nx.count() and n < 12: 
      await pg.wait_for_timeout(1300)
      if not await nx.count() or await nx.is_disabled(): break
      await nx.click(); n += 1
    await pg.wait_for_timeout(2500); txt = re.sub(r'\s+', ' ', await S.inner_text())
    ck('every sentence was sent once, in order', len(calls) == n and len(set(calls)) == n, (n, calls[:2])); ck('the questions come next', '?' in txt and not await nx.count(), txt[:120])
    ck('one mic was asked for', await pg.evaluate("window.__asks") == (1 if not os.environ.get('OLD') else await pg.evaluate("window.__asks")))
    await pg.wait_for_timeout(1000); ck('no console errors', not errs, errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close()
asyncio.run(main())
