"""S-130 check: teacher support snapshot behind Teacher Mode, new note wording, tap check counts.
Serve the built Studio under /rift-runners-studio/ on port 8765 first. Run: python3 -I s130_teacher_note.py
W2-L1 with the Spanish voice fit on: ship said as "chip" (saved Azure reply) gives a tap check; the right tap is
forged; the battle ends; then the results screen and Settings are checked as a student and as a teacher, at
1366 x 768 and 1093 x 614. OUT (env) saves screenshots."""
import asyncio, json, re, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from w3l2_open import open_level
HERE = os.path.dirname(os.path.abspath(__file__))
BODY = None
for f in glob.glob(os.path.join(HERE, 'mic-fixtures', '*.json')):
    for t in json.load(open(f))['tries']:
        if (t['word'], t.get('myNote')) == ('ship', 'chip') and t.get('azure', {}).get('body'): BODY = t['azure']['body']
RES = {}
def ck(name, ok, detail=''):
    RES[name] = ok
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  ' + str(detail)[:400]))

SWAP = r"""(w) => { const lv = window.__eng.level; const entry = [...lv.realWords, ...lv.runes].find(e => e.w === w);
  for (const el of document.querySelectorAll('*')) { const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k]; while (f) { let h = f.memoizedState, n = 0; while (h && n < 200) { const v = h.memoizedState;
      if (v && typeof v === 'object' && !Array.isArray(v) && typeof v.w === 'string' && Array.isArray(v.options) && h.queue && h.queue.dispatch) { h.queue.dispatch(Object.assign({}, entry)); return 'ok'; }
      h = h.next; n++; } f = f.return; } } return 'no hook'; }"""
WORD = r"""() => {for (const el of document.querySelectorAll('*')){const k=Object.keys(el).find(k=>k.startsWith('__reactFiber'));if(!k)continue;let f=el[k];while(f){let h=f.memoizedState,n=0;while(h&&n<200){const v=h.memoizedState;if(v&&typeof v==='object'&&!Array.isArray(v)&&typeof v.w==='string'&&Array.isArray(v.options)&&h.queue)return v.w;h=h.next;n++}f=f.return}} return null}"""
CHOICES = r"""() => { for (const el of document.querySelectorAll('button[aria-label^="Sound "]')) { const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); let f = el[k];
    while (f) { let h = f.memoizedState, n = 0; while (h && n < 200) { const v = h.memoizedState;
      if (Array.isArray(v) && (v.length === 2 || v.length === 3) && v.every(x => typeof x === 'string')) return v; h = h.next; n++; } f = f.return; } } return null; }"""
CLEAR = r"""() => { const e = window.__eng; e.tutorialFreeze = false; e.phase = 'wave'; e.spawnQueue = []; e.finalWave = true; e.creatures = e.creatures.slice(0, 1); if (e.creatures[0]) e.creatures[0].hp = 0.01; return true; }"""
STUDENT_BAD = re.compile(r'Support Snapshot|Copy Teacher Note|Used in battle|Teacher Progress|Copy Progress Note|\bIEP\b|\bELL\b|(?<!W\d-)\bL1\b|LPAC|ARD|[Aa]ccommodation|emergent bilingual|Sound checks')

async def body(pg): return await pg.inner_text('body')

async def run(b, W, H):
    tag = f'{W}x{H}'
    async def route(r):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(BODY))
        else: await r.continue_()
    orig = b.new_context
    async def nc(**kw):
        ctx = await orig(**kw); await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
        await ctx.grant_permissions(['clipboard-read', 'clipboard-write'], origin='http://localhost:8765'); return ctx
    b.new_context = nc
    try:
        pg = await open_level(b, W, H, 2, 1, 'Normal', extra_settings={'spanishL1Voice': True, 'speakFirst': 1, 'showLevelReport': False})
    finally:
        b.new_context = orig
    await pg.wait_for_timeout(1500)
    for _ in range(8):
        await pg.evaluate(SWAP, 'ship'); await pg.wait_for_timeout(600)
        if await pg.evaluate(WORD) == 'ship': break
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click()
    ch = None
    for _ in range(30):
        await pg.wait_for_timeout(300); ch = await pg.evaluate(CHOICES)
        if ch and len(ch) == 2: break
    ck(f'{tag} tap check opened (2 sounds)', bool(ch) and len(ch) == 2, ch)
    if ch:
        await pg.locator(f'button[aria-label="Sound {ch.index("ship")+1}"]').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(900)
    # end the battle with a win (same way as s90_92_report.py), then skip the victory scene
    await pg.evaluate("()=>{const e=window.__eng; e.tutorialFreeze=false; e.grantCrystals && e.grantCrystals(0); e.callWave()}")
    await pg.wait_for_timeout(1500)
    await pg.evaluate(CLEAR)
    seal = pg.get_by_role('button', name='Seal the Rift', exact=False)
    for _ in range(60):
        if await seal.count() and await seal.first.is_visible(): break
        st = await pg.evaluate("()=>window.__eng.phase")
        if st == 'milestone': await pg.evaluate("()=>window.__eng.acceptVictoryAndFinish()")
        await pg.wait_for_timeout(300)
    if await seal.count(): await seal.first.click()
    for _ in range(60):
        if 'Back to Title' in await body(pg): break
        for name in ['Skip', 'Continue']:
            l = pg.get_by_role('button', name=name, exact=True)
            if await l.count() and await l.first.is_visible():
                try: await l.first.click(timeout=800)
                except Exception: pass
        await pg.wait_for_timeout(400)
    t = await body(pg)
    ck(f'{tag} results screen reached', 'Back to Title' in t, t[:200])
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f's130_results_student_{tag}.png'), full_page=True)
    m = STUDENT_BAD.search(t)
    ck(f'{tag} student results: no teacher box or labels', not m, m.group(0) if m else '')
    tn = pg.get_by_role('button', name='Teacher note', exact=True)
    ck(f'{tag} student results: Teacher note button only', await tn.count() == 1 and await tn.first.is_visible(), '')
    bb = await tn.first.bounding_box() if await tn.count() else None
    ck(f'{tag} Teacher note button 44 px tall', bool(bb) and bb['height'] >= 44, bb)
    # Settings as a student, opened from the Teacher note button
    await tn.first.click(); await pg.wait_for_timeout(700)
    t = await body(pg)
    m = STUDENT_BAD.search(t)
    ck(f'{tag} student Settings: no Teacher Progress section or labels', not m, m.group(0) if m else '')
    # Teacher Mode
    tt = pg.get_by_role('button', name=re.compile('Teacher Tools'))
    if await tt.count(): await tt.first.click()
    inp = pg.locator('input#teacher-code-input'); await inp.fill('rift2026'); await inp.press('Enter'); await pg.wait_for_timeout(700)
    t = await body(pg)
    ck(f'{tag} teacher Settings: section shows', 'Teacher Progress & Support Snapshot' in t and 'for IEP, ARD or LPAC notes' in t, '')
    ck(f'{tag} teacher Settings: Spanish help 1 of 5', re.search(r'Spanish help on:\s*1 of 5', t) is not None, '')
    ck(f'{tag} teacher Settings: no ELL or L1', not re.search(r'\bELL\b|\bL1\b|Active ELL', t), '')
    await pg.get_by_role('button', name=re.compile('Copy Progress Note')).first.click(); await pg.wait_for_timeout(400)
    clip = await pg.evaluate('navigator.clipboard.readText()')
    ck(f'{tag} progress note: new title, Spanish help, sound checks, caution',
       clip.startswith('Rift Runners Progress & Support Snapshot') and 'Current Spanish help on (emergent bilingual supports): Spanish voice fit' in clip
       and 'Sound checks 1/1 right' in clip and clip.rstrip().endswith('Use these counts with other classroom evidence.') and not re.search(r'\bELL\b|\bL1\b', clip), clip)
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    for name in ['Done', 'Close settings']:
        l = pg.get_by_role('button', name=name, exact=True)
        if await l.count() and await l.first.is_visible():
            try: await l.first.click(timeout=800)
            except Exception: pass
    await pg.wait_for_timeout(500)
    t = await body(pg)
    ck(f'{tag} teacher results: box shows, button gone', 'Support Snapshot (teacher note)' in t and 'Copy Teacher Note' in t and await pg.get_by_role('button', name='Teacher note', exact=True).count() == 0, '')
    ck(f'{tag} teacher results: Spanish help names', 'Spanish help:' in t and 'Spanish voice fit' in t and 'Spanish L1' not in t, '')
    ck(f'{tag} teacher results: used line has sound checks', 'Sound checks: 1 right of 1' in t, '')
    btn = pg.get_by_role('button', name=re.compile('Copy Teacher Note'))
    await btn.first.scroll_into_view_if_needed(); await btn.first.click(); await pg.wait_for_timeout(400)
    clip = await pg.evaluate('navigator.clipboard.readText()')
    lines = clip.split('\n')
    ck(f'{tag} battle note lines', 'Spanish help on (emergent bilingual supports): Spanish voice fit' in lines and any(l.startswith('Support use in session:') and 'Sound checks: 1 right of 1' in l for l in lines)
       and any(l.startswith('Sound check: when the mic') for l in lines) and lines[-1].startswith('Caution: speech checking') and not re.search(r'\bELL\b|\bL1\b', clip), clip)
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f's130_results_teacher_{tag}.png'), full_page=True)
    errs = [e for e in pg._errs if 'favicon' not in e and '404' not in e and 'rift-runners-speech' not in e and 'ERR_TUNNEL' not in e]
    ck(f'{tag} no console errors', not errs, errs[:3])
    await pg.context.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for W, H in [(1366, 768), (1093, 614)]: await run(b, W, H)
        await b.close()
    print(f"{sum(RES.values())} of {len(RES)} checks pass")
asyncio.run(main())
