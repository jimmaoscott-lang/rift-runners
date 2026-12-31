"""S-600 in headless Chrome, with a pretend Sheet and speech checker: the mic is off until the Sheet says on for the code, comes on without a reload,
is remembered offline, goes off again, and Teacher Mode shows and changes it. Usage: python3 s600_play.py WIDTH HEIGHT PORT   (env SHOTS)"""
import asyncio, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht, PORT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; URL = f'http://localhost:{PORT}/rift-runners-studio/'; R = []; OUT = os.environ.get('SHOTS', '')
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + f'{Wd}x{Ht}: {n}' + (f'  {str(d)[:240]}' if d != '' else ''))
K = W.KEY; st = {'mic': 'off', 'up': True}; hits = {'health': 0, 'ask': []}
HOOK = f"window.__asks = 0; navigator.mediaDevices.getUserMedia = async () => {{ window.__asks++; throw new Error('no mic in this test'); }}; if (!localStorage.getItem('{K}')) {{ localStorage.setItem('{K}', JSON.stringify({{ settings: {{ unlockAllLevels: true, languageAsked: true }} }})); localStorage.setItem('{K}_runes_speak_v2', '1'); }}"
async def main():
  async def speech(r): hits['health'] += 1; await r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body='{"ok":true,"region":"test"}')
  async def sheet(r):
    u = r.request.url
    if not st['up']: return await r.abort()
    if '?mic=' in u: hits['ask'].append(u.split('?mic=')[1]); b = {'ok': True, 'script': 'x', 'version': 2} if st['mic'] == 'old' else {'ok': True, 'code': u.split('?mic=')[1], 'mic': st['mic'], 'version': 3}
    else: b = {'ok': True, 'got': []}
    await r.fulfill(status=200, headers={'access-control-allow-origin': '*'}, content_type='application/json', body=json.dumps(b))
  async with async_playwright() as p:
    b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width': Wd, 'height': Ht}); await ctx.add_init_script(HOOK); await ctx.route(re.compile('.*rift-runners-speech.*'), speech); await ctx.route('https://script.google.com/**', sheet)
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    async def battle():
      await pg.get_by_role('button', name='Jump Straight to Battle').click()
      for _ in range(40):
        await pg.wait_for_timeout(300)
        for n in ('Yes, skip', 'Skip tutorial', 'Skip', 'Start'):
          l = pg.get_by_role('button', name=n, exact=True)
          if await l.count() and await l.first.is_visible(): await l.first.click(); break
        if await pg.get_by_role('button', name='Sound 1').count() and await pg.evaluate(W.FIND): break
      await pg.wait_for_timeout(900)
    say = lambda: pg.get_by_role('button', name=re.compile('SAY IT')).count()
    async def title(): await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1200)
    async def settings(): await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(500)
    async def shut(): await pg.get_by_role('button', name='Close settings').click(); await pg.wait_for_timeout(300)
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(800); ck('nothing is asked before there is a code, and the speech checker is not called', not hits['ask'] and hits['health'] == 0, hits)
    await pg.locator('[role=dialog] input').fill('RR-BCRH'); await pg.get_by_role('button', name=re.compile('Save code')).first.click(); await pg.wait_for_timeout(2500); ck('the Sheet is asked once, with the code only', hits['ask'] == ['RR-BCRH'], hits['ask'])
    await pg.evaluate("(K) => { const P = JSON.parse(localStorage.getItem(K)); P.levelDifficultyStars = { 'w1-l1': { normal: 3 } }; localStorage.setItem(K, JSON.stringify(P)); localStorage.setItem('rift_runners_scan_v1', JSON.stringify({ bossesDone: [], teacherAsked: false, doneCodes: ['RR-BCRH'], skippedCodes: [], parts: {} })); }", K)
    await title(); await settings(); ck('off: Settings shows a student no Microphone section', not await pg.locator('[data-testid=settings-mic]').count()); await shut()
    await battle(); ck('off: no SAY IT, the three sound choices are there', not await say() and await pg.get_by_role('button', name='Sound 3').count()); ck('off: the speech checker was never called and the mic never asked for', hits['health'] == 0 and await pg.evaluate('window.__asks') == 0, hits['health'])
    if OUT: await pg.screenshot(path=f'{OUT}/mic_off_{Wd}.png')
    st['mic'] = 'on'; await title(); ck('ticked: on after the game opens again, and the speech checker is asked if it is awake', hits['health'] >= 1, hits['health']); await battle(); ck('on: SAY IT shows', await say())
    if OUT: await pg.screenshot(path=f'{OUT}/mic_on_{Wd}.png')
    st['up'] = False; await title(); await battle(); ck('the Sheet cannot be reached: still on', await say())
    st.update(up=True, mic='old'); await title(); await battle(); ck('a Sheet with the older script: nothing changes', await say())
    st['mic'] = 'off'; await title(); await battle(); ck('unticked: SAY IT is gone', not await say())
    st['up'] = False; await title(); await settings(); await pg.get_by_role('button', name=re.compile('Teacher')).last.click(); await pg.wait_for_timeout(300); box = pg.locator('[role=dialog] input[type=password], [role=dialog] input[type=text]').last; await box.fill('rift2026'); await box.press('Enter'); await pg.wait_for_timeout(500)
    row = pg.locator('[data-testid=setting-mic-permission]'); t = await row.inner_text(); ck('Teacher Mode: the row names the code, the state and who said so', 'Microphone for RR-BCRH: Off' in t and 'Your Sheet said off' in t, t); await row.scroll_into_view_if_needed()
    if OUT: await pg.screenshot(path=f'{OUT}/mic_teacher_{Wd}.png')
    fit = await row.evaluate("e => e.scrollWidth <= e.clientWidth + 1 && [...e.querySelectorAll('button')].every(b => b.scrollWidth <= b.clientWidth + 2)"); ck('the row fits', fit)
    await row.get_by_role('button', name='Check the Sheet now').click(); await pg.wait_for_timeout(600); ck('no answer is said plainly', 'did not answer' in await row.inner_text())
    await row.get_by_role('button', name='Allow the mic on this computer').click(); await pg.wait_for_timeout(500); t = await row.inner_text(); ck('allowed here: on at once', ': On' in t and 'Set on this computer: on' in t, t[:60]); await shut(); await battle(); ck('allowed here: SAY IT shows', await say())
    st['up'] = True; await title(); await battle(); ck("the Sheet's next answer (off) wins", not await say())
    sv = await pg.evaluate("(K) => JSON.parse(localStorage.getItem(K)).settings.tapOnlyMode", K); ck('the saved Tap only setting was never touched', sv is not True, sv)
    st['mic'] = 'on'; await pg.evaluate("(K) => { const P = JSON.parse(localStorage.getItem(K)); P.settings.tapOnlyMode = true; localStorage.setItem(K, JSON.stringify(P)); }", K); h = hits['health']; await title(); await battle(); ck('Tap only mode still beats a tick in the Sheet', not await say() and hits['health'] == h)
    ck('no page errors', not errs, errs[:2]); print(f'{sum(R)} of {len(R)}'); await b.close()
asyncio.run(main())
