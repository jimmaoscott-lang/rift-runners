"""S-414 in headless Chrome: every Rift Seal question of all four Seals at every length, on the tap path.
Usage: STUDIO=<built Studio copy> python3 s414_play.py WIDTH HEIGHT [PORT]   (PYTHONPATH=tools/studio-tests/pyshim here)"""
import asyncio, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2]); ST = os.path.abspath(os.environ['STUDIO'])
W.URL = f"http://localhost:{sys.argv[3] if len(sys.argv) > 3 else 8765}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/s414_shots'); os.makedirs(OUT, exist_ok=True)
js = "globalThis.localStorage={getItem:()=>null,setItem(){},removeItem(){}};import('%s/src/data/riftSeal.ts').then(m=>{console.log(JSON.stringify(m.RIFT_SEALS));process.exit(0)})" % ST
SEALS = json.loads(subprocess.run([ST + '/node_modules/.bin/tsx', '-e', js], capture_output=True, text=True, cwd=ST, check=True).stdout)
R = []
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  ' + str(d)[:300]), flush=True)
ws = lambda s: re.findall('[a-z]+', s.lower())
async def vis(pg, t):
  l = pg.locator(f'[data-testid="{t}"]'); return await l.count() > 0 and await l.first.is_visible()
async def click(pg, t): await pg.locator(f'[data-testid="{t}"]').first.click(); await pg.wait_for_timeout(350)
async def clear_cards(pg):   # a battle order or scout report may be due in the same gap and comes first
  for _ in range(8):
    if await vis(pg, 'rift-seal-open'): return
    for kind in ('battle-order', 'scout-report'):
      if not await vis(pg, kind + '-card'): continue
      for t in ('ready', 'hide', 'keep'):
        if await vis(pg, f'{kind}-{t}'): await click(pg, f'{kind}-{t}')
      for _ in range(3):
        c = pg.locator(f'[data-testid^="{kind}-choice-"]:not([disabled])')
        if await c.count(): await c.first.click(); await pg.wait_for_timeout(400)
      if await vis(pg, kind + '-got-it'): await click(pg, kind + '-got-it')
    await pg.evaluate("() => window.__eng.setPaused(false)"); await pg.wait_for_timeout(900)
async def one(b, lv, ln):
  tag = f'{lv} {ln}'; s = SEALS[lv]; checks = s['checks'][ln]; sen = s['sentences'][ln]
  pg = await W.open_level(b, Wd, Ht, world=int(lv[1]), level=int(lv[4]), diff='Normal', extra_settings={'sealLength': ln, 'seenKillCapTip': True})
  await pg.wait_for_timeout(500)
  await pg.evaluate("""() => { const e = window.__eng; e.creatures.length = 0; e.wave = e.level.minWaves - 1; e.phase = 'between'; e.setLocksReady(true);
    e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }"""); await pg.wait_for_timeout(700)
  await clear_cards(pg)
  if not await vis(pg, 'rift-seal-open'): ck(tag + ' Seal opens', False); await pg.context.close(); return
  await click(pg, 'rift-seal-open'); await click(pg, 'rift-seal-done')
  for i, c in enumerate(checks):
    want = ws(sen[c['sentence']]); want.remove(c['key'])
    got = ws(await pg.locator('[data-testid="rift-seal-check-sentence"]').inner_text()); scr = ws(await pg.locator('[data-testid="rift-seal-screen"] header').inner_text())
    ck(f'{tag} Q{i+1} right sentence, one blank', got == want and await pg.locator('[data-testid="rift-seal-blank"]').count() == 1, (got, want))
    ck(f'{tag} Q{i+1} answer "{c["key"]}" not in the sentence or title', c['key'] not in got + scr)
    ch = sorted([(await x.get_attribute('data-testid')).split('-')[-1] for x in await pg.locator('[data-testid^="rift-seal-choice-"]').all()])
    ck(f'{tag} Q{i+1} choices {ch}', ch == sorted([c['key'], *c['others']]), c)
    if i == 0:
      fit = await pg.evaluate("() => { const e = document.querySelector('[data-testid=\"rift-seal-screen\"]'); return [...e.querySelectorAll('*')].filter(x => ['auto','scroll'].includes(getComputedStyle(x).overflowY) && x.scrollHeight > x.clientHeight + 2).length === 0 && [...e.querySelectorAll('button')].every(x => x.getBoundingClientRect().bottom <= innerHeight + 1 && x.scrollWidth <= x.clientWidth + 1); }")
      ck(f'{tag} fits, no scrolling', fit); await pg.screenshot(path=f'{OUT}/{lv}_{ln}_{Wd}.png')
    await click(pg, 'rift-seal-choice-' + c['key']); await click(pg, 'rift-seal-tap-next')
  t = await pg.locator('[data-testid="rift-seal-screen"]').inner_text()
  ck(f'{tag} all right and paid', f'{len(checks)} of {len(checks)} right' in t and re.search(r'\+\d+', t), t[-200:])
  await click(pg, 'rift-seal-continue'); ck(f'{tag} Continue closes the Seal', not await vis(pg, 'rift-seal-screen'))
  e = [x for x in pg._errs if not re.search('speech|worker|Failed to load resource', x, re.I)]; ck(f'{tag} console clean', not e, e[:3])
  await pg.context.close()
async def main():
  jobs = [(lv, ln) for lv in SEALS for ln in ('short', 'normal', 'long')]
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for k in range(0, len(jobs), 3): await asyncio.gather(*(one(b, *j) for j in jobs[k:k + 3]))
    await b.close()
  print(f'{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
