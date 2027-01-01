"""S-604 to S-607 in headless Chrome: the crash screen, the save warning, keyboard focus in windows, and the tab name.
Usage: python3 s604_play.py WIDTH HEIGHT PORT   (env SHOTS = picture folder)"""
import asyncio, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; W.URL = U = f'http://localhost:{PORT}/rift-runners-studio/'; K = W.KEY; R = []; OUT = os.environ.get('SHOTS', '')
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + f'{Wd}x{Ht}: {n}' + (f'  {str(d)[:220]}' if d != '' else ''))
SAVE = lambda s={}: f"if (!sessionStorage.getItem('t')) {{ sessionStorage.setItem('t', '1'); localStorage.setItem('{K}', JSON.stringify({{ settings: {json.dumps({'unlockAllLevels': True, 'languageAsked': True, **s})} }})); localStorage.setItem('rift_runners_report_v1', JSON.stringify({{ asked: true, dev: 'ABCDEF' }})); }}"
IN = "() => { const d = [...document.querySelectorAll('[role=dialog][aria-modal=true],[role=alertdialog][aria-modal=true]')].pop(); return d ? d.contains(document.activeElement) : null; }"
ME = "() => (document.activeElement.getAttribute('aria-label') || document.activeElement.innerText || document.activeElement.tagName).slice(0, 40)"
FIT = "(s) => { const r = document.querySelector(s).getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth; }"
async def tabs(pg, n, key='Tab'):
  ok = 0
  for _ in range(n): await pg.keyboard.press(key); ok += bool(await pg.evaluate(IN))
  return ok
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    async def page(init):
      c = await b.new_context(viewport={'width': Wd, 'height': Ht}); await c.add_init_script(init); await c.route(re.compile('.*rift-runners-speech.*'), lambda r: r.abort()); pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); await pg.goto(U, wait_until='networkidle'); await pg.wait_for_timeout(900); return pg
    # ---- crash screen ----
    for es in (False, True):
      pg = await page(SAVE({'spanishCaptions': es})); ck('the tab says Rift Runners', await pg.title() == 'Rift Runners') if not es else None
      await pg.evaluate("() => { window.__map = Array.prototype.map; Array.prototype.map = function () { throw new Error('test break'); }; }"); await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(600); await pg.evaluate("() => { Array.prototype.map = window.__map; }")
      s = pg.locator('[data-testid=crash-screen]'); t = await s.inner_text() if await s.count() else ''; ck(f"a break shows the crash screen{' in both languages' if es else ''}", 'The game stopped.' in t and 'You did nothing wrong' in t and 'test break' in t and ('El juego se detuvo' in t) == es, t[:90]); ck('it fits, and the button has focus', await pg.evaluate(FIT, '[data-testid=crash-screen]') and 'Open the game again' in await pg.evaluate(ME))
      if OUT: await pg.screenshot(path=f'{OUT}/crash_{Wd}_{"es" if es else "en"}.png')
    await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2500); ck('the button opens the game again', not await pg.locator('[data-testid=crash-screen]').count() and await pg.get_by_role('button', name='Jump Straight to Battle').count())
    await pg.evaluate("() => { window.__map = Array.prototype.map; Array.prototype.map = function () { throw new Error('test break'); }; }"); await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(600); await pg.evaluate("() => { Array.prototype.map = window.__map; }"); ck('a second break soon after sends the student to the teacher', 'Tell your teacher' in await pg.locator('[data-testid=crash-screen]').inner_text()); await pg.context.close()
    c = await b.new_context(viewport={'width': Wd, 'height': Ht}); await c.route(re.compile(r'.*/assets/index-.*\.js'), lambda r: r.abort()); pg = await c.new_page(); await pg.goto(U); await pg.wait_for_timeout(500); ck('if the game file never arrives, the page says to reload', 'reload the page' in await pg.evaluate('document.body.innerText')); await c.close()
    # ---- save warning ----
    for name, js in (('blocked', "Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('denied', 'SecurityError'); } });"), ('full', "Storage.prototype.setItem = function () { throw new DOMException('full', 'QuotaExceededError'); };")):
      pg = await page(js); w = pg.locator('[data-testid=save-warning]'); ck(f'storage {name}: the warning shows, and it fits', await w.count() and await pg.evaluate(FIT, '[data-testid=save-warning]')); top = await pg.evaluate("() => !!document.elementFromPoint(innerWidth / 2, innerHeight / 2).closest('[data-testid=save-warning]')"); ck(f'storage {name}: it stands on top, focus is on Play anyway', top and 'Play anyway' in await pg.evaluate(ME))
      if OUT: await pg.screenshot(path=f'{OUT}/save_{name}_{Wd}.png')
      await pg.keyboard.press('Enter'); await pg.wait_for_timeout(500); ck(f'storage {name}: Play anyway closes it, no page errors', not await w.count() and not pg.errs, pg.errs[:1]); await pg.context.close()
    pg = await page(SAVE()); ck('a normal computer sees no warning and keeps no test entry', not await pg.locator('[data-testid=save-warning]').count() and await pg.evaluate("localStorage.getItem('rift_runners_save_test')") is None)
    await pg.evaluate("() => { Storage.prototype.setItem = function () { throw new DOMException('full', 'QuotaExceededError'); }; }"); await pg.get_by_role('button', name=re.compile('^Hard')).first.click(); await pg.wait_for_timeout(500); ck('storage that fills up later: the first failed save warns', await pg.locator('[data-testid=save-warning]').count()); await pg.context.close()
    # ---- keyboard focus ----
    pg = await page(SAVE()); o = pg.get_by_role('button', name=re.compile('Settings')).first; await o.focus(); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400); ck('Settings: focus moves in', await pg.evaluate(IN)); n = await tabs(pg, 45); m = await tabs(pg, 45, 'Shift+Tab'); ck('Settings: 45 Tabs and 45 Shift+Tabs stay inside', n == 45 and m == 45, [n, m])
    L = [await x.get_attribute('aria-label') for x in await pg.locator('input[type=range]').all()]; ck('the three sliders have names', L == ['Voice and words', 'Background sound', 'Battle effects'], L); await pg.locator('input[type=range]').first.focus(); v = await pg.locator('input[type=range]').first.input_value(); await pg.keyboard.press('ArrowLeft'); ck('the arrow keys move a slider', await pg.locator('input[type=range]').first.input_value() == str(int(v) - 1))
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300); ck('Escape closes Settings and focus goes back to the Settings button', not await pg.locator('#settings-title').count() and 'Settings' in await pg.evaluate(ME), await pg.evaluate(ME)); ck('no page errors', not pg.errs, pg.errs[:1]); await pg.context.close()
    c = await b.new_context(viewport={'width': Wd, 'height': Ht}); pg = await c.new_page(); await pg.goto(U, wait_until='networkidle'); await pg.wait_for_timeout(900); ck('the runner code card keeps its own first stop, the code box', await pg.evaluate("document.activeElement.tagName") == 'INPUT' or await pg.evaluate(IN), await pg.evaluate(ME)); n = await tabs(pg, 12); ck('a first-visit card keeps Tab inside', n == 12, n); await c.close()
    pg = await W.open_level(b, Wd, Ht, world=8, level=5, diff='Normal', extra_settings={'seenKillCapTip': True}); await pg.wait_for_timeout(600); x = pg.get_by_role('button', name=re.compile('Loadout')).first; await x.focus(); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(400); n = await tabs(pg, 30); ck('the Loadout window is a window now: focus inside for 30 Tabs', n == 30, n); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300); ck('Escape closes it, focus back on Loadout', 'Loadout' in await pg.evaluate(ME), await pg.evaluate(ME)); bad = [e for e in pg._errs if 'Failed to load' not in e and 'speech' not in e.lower()]; ck('no console errors in the battle', not bad, bad[:2])
    print(f'{sum(R)} of {len(R)}'); await b.close()
asyncio.run(main())
