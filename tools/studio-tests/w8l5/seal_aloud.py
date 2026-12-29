"""seal_aloud.py PORT OUT LEVEL LENGTH WIDTH HEIGHT: reads the last Seal aloud with a stand-in checker; is the lit sentence and the Next button on
the screen for every sentence? LEVEL like 8:5."""
import asyncio, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from playwright.async_api import async_playwright
import w3l2_open as W
port, out, lvl, length, wd, ht = sys.argv[1:7]; W.URL = f'http://localhost:{port}/rift-runners-studio/'; w, l = map(int, lvl.split(':'))
DUE = "() => { const e = window.__eng; e.creatures.length = 0; e.spawnQueue = []; e.wave = 6; e.phase = 'between'; e.setLocksReady(true); e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }"
SEE = """(i) => { const v = (s) => { const q = document.querySelector(s); if (!q) return null; const r = q.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom), r.top >= 0 && r.bottom <= innerHeight - 10]; }; return { s: v(`[data-testid="rift-seal-sentence-${i}"]`), next: v('[data-testid="rift-seal-next"]') }; }"""
async def route(r):
  u = r.request.url
  if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
  elif '/passage' in u:
    import urllib.parse; ref = urllib.parse.unquote(u.split('ref=')[1]); await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'words': [dict(w=x, accuracy=95, error='None', phonemes=[]) for x in re.findall('[a-z]+', ref.lower())]}))
  else: await r.continue_()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    async def bg(ctx): await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
    pg = await W.open_level(b, int(wd), int(ht), world=w, level=l, diff='Normal', extra_settings={'sealLength': length, 'seenKillCapTip': True}, before_goto=bg); await pg.wait_for_timeout(600); await pg.evaluate(DUE); await pg.wait_for_timeout(800)
    o = pg.locator('[data-testid="rift-seal-open"]')
    for _ in range(20):
      if await o.count(): break
      await pg.wait_for_timeout(1000)
      for s in ('battle-order-ready', 'scout-report-ready', 'scout-report-hide', 'battle-order-got-it', 'scout-report-got-it'):
        x = pg.locator(f'[data-testid="{s}"]')
        if await x.count() and await x.first.is_enabled(): await x.first.click(); await pg.wait_for_timeout(250)
      for s in ('battle-order-choice-', 'scout-report-choice-'):
        x = pg.locator(f'[data-testid^="{s}"]')
        if await x.count() and await x.first.is_enabled(): await x.first.click()
    await o.click(); await pg.wait_for_timeout(700); await pg.locator('[data-testid="rift-seal-read-aloud"]').click(); bad = 0; n = await pg.locator('[data-testid^="rift-seal-sentence-"]').count()
    for i in range(n):
      await pg.wait_for_timeout(900); s = await pg.evaluate(SEE, i); ok = s['s'] and s['s'][2] and s['next'] and s['next'][2]; bad += not ok; print('ok  ' if ok else 'HIDDEN', lvl, length, f'{wd}x{ht}', 'sentence', i + 1, 'of', n, s)
      if i in (0, n - 1): await pg.screenshot(path=f'{out}/seal_aloud_{w}{l}_{length}_{wd}x{ht}_{i}.png')
      nx = pg.locator('[data-testid="rift-seal-next"]')
      if await nx.count(): await nx.first.click()
    print(f'{lvl} {length} {wd}x{ht}: {n - bad} of {n} sentences with the text and the button on the screen'); await b.close()
asyncio.run(main())
