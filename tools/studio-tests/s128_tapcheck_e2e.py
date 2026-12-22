import asyncio, json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
from w3l2_open import open_level, FIND
# S-128 end to end: fake mic plus a faked speech worker reply (Mr. Scott's saved ship-said-chip and peg-said-pig tries).
# Serve the built Studio on port 8765 first (see README). Run: python3 -I s128_tapcheck_e2e.py
# Runs at 1366 x 768 and 1093 x 614 (Test 66). OUT (env) saves screenshots.
# Expected: ship/chip and peg/pig show 2 sound buttons and the tap check line; right pays 18; wrong brings back
# three choices and the Sound Rule card; with the fit off, a normal miss (3 choices, no tap check line).
import glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
BODY = {}
for f in glob.glob(os.path.join(HERE, 'mic-fixtures', '*.json')):
    for t in json.load(open(f))['tries']:
        if (t['word'], t.get('myNote')) in (('ship', 'chip'), ('peg', 'pig')) and t.get('azure', {}).get('body'):
            BODY[t['word']] = t['azure']['body']

SWAP = r"""(w) => {
  const lv = window.__eng.level; const entry = [...lv.realWords, ...lv.runes].find(e => e.w === w);
  if (!entry) return 'no entry';
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
    let f = el[k];
    while (f) { let h = f.memoizedState, n = 0;
      while (h && n < 200) { const v = h.memoizedState;
        if (v && typeof v === 'object' && !Array.isArray(v) && typeof v.w === 'string' && Array.isArray(v.options) && h.queue && h.queue.dispatch) {
          h.queue.dispatch(Object.assign({}, entry)); return 'ok'; }
        h = h.next; n++; }
      f = f.return; } }
  return 'no hook'; }"""
WORD = r"""() => {for (const el of document.querySelectorAll('*')){const k=Object.keys(el).find(k=>k.startsWith('__reactFiber'));if(!k)continue;let f=el[k];while(f){let h=f.memoizedState,n=0;while(h&&n<200){const v=h.memoizedState;if(v&&typeof v==='object'&&!Array.isArray(v)&&typeof v.w==='string'&&Array.isArray(v.options)&&h.queue)return v.w;h=h.next;n++}f=f.return}} return null}"""
CHOICES = r"""() => {
  for (const el of document.querySelectorAll('button[aria-label^="Sound "]')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); let f = el[k];
    while (f) { let h = f.memoizedState, n = 0;
      while (h && n < 200) { const v = h.memoizedState;
        if (Array.isArray(v) && (v.length === 2 || v.length === 3) && v.every(x => typeof x === 'string')) return v;
        h = h.next; n++; }
      f = f.return; } }
  return null; }"""
STATE = r"""() => ({ crystals: window.__eng.state ? window.__eng.state.crystals : null,
  sounds: [...document.querySelectorAll('button[aria-label^="Sound "]')].filter(e=>e.offsetParent).length,
  text: document.body.innerText.includes('The mic could not tell those sounds apart'),
  label: [...document.querySelectorAll('div')].some(e=>e.offsetParent && e.innerText.trim()==='Sound check'),
  sayOff: (()=>{const b=[...document.querySelectorAll('button')].find(e=>/SAY IT/.test(e.innerText)); return b ? b.disabled : null})(),
  choicesOnScreen: [...document.querySelectorAll('button[aria-label^="Sound "]')].filter(e=>e.offsetParent).every(e=>{const r=e.getBoundingClientRect(); return r.bottom<=innerHeight && r.right<=innerWidth && r.top>=0}),
  rule: /Sound Rule|Rule/.test([...document.querySelectorAll('[role=dialog]')].map(e=>e.innerText).join(' ')) })"""

async def crystals(pg):
    return await pg.evaluate("()=>{const e=window.__eng; for (const k of ['crystals','gold']) { if (e.state && typeof e.state[k]==='number') return e.state[k]; if (typeof e[k]==='number') return e[k]; } return null}")

async def run(b, world, level, word, spanish, pick, W=1366, H=768):
    pg = None
    async def route(r):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(BODY[word]))
        else: await r.continue_()
    extra = {}
    pg = await open_level(b, W, H, world, level, 'Normal')
    await pg.context.route(re.compile(r'.*rift-runners-speech.*'), route)
    if spanish:
        await pg.evaluate("()=>localStorage.setItem('rift_runners_spanish_l1_v1','1')")
    await pg.reload(wait_until='networkidle')
    # reopen after reload
    await pg.context.close()
    ctx_pg = await open_level_with(b, W, H, world, level, spanish, route)
    pg = ctx_pg
    await pg.wait_for_timeout(1500)
    for _try in range(8):
        r = await pg.evaluate(SWAP, word); await pg.wait_for_timeout(600)
        if await pg.evaluate(WORD) == word: break
    print('  swap', r, 'word now', await pg.evaluate(WORD), 'tries', _try + 1)
    await pg.wait_for_timeout(300)
    c0 = await crystals(pg)
    say = pg.get_by_role('button', name=re.compile('SAY IT'))
    await say.first.click(); await pg.wait_for_timeout(1500)
    if os.environ.get('TWO_PRESS'): await say.first.click() if await say.count() else None
    for _ in range(30):
        await pg.wait_for_timeout(300)
        st = await pg.evaluate(STATE)
        if st['sounds'] or st['text']: break
    ch = await pg.evaluate(CHOICES)
    fb = st
    print('  after speak: choices', ch, 'tapcheck line shown', st['text'], 'sound buttons', st['sounds'], 'label', st['label'], 'SAY IT off', st['sayOff'], 'on screen', st['choicesOnScreen'])
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f'{word}_{W}_{int(spanish)}_{pick}.png'))
    if pick and ch:
        idx = ch.index(word) if pick == 'right' else [i for i, x in enumerate(ch) if x != word][0]
        await pg.locator(f'button[aria-label="Sound {idx+1}"]').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(800)
        c1 = await crystals(pg)
        ch2 = await pg.evaluate(CHOICES)
        st2 = await pg.evaluate(STATE)
        print('  pick', pick, 'crystals', c0, '->', c1, 'choices now', ch2, 'dialog text:', await pg.evaluate("()=>[...document.querySelectorAll('[role=dialog]')].map(e=>e.innerText.slice(0,60))"))
    print('  console errors', [e for e in pg._errs if 'favicon' not in e][:3])
    await pg.context.close()

async def open_level_with(b, W, H, world, level, spanish, route):
    import w3l2_open as O
    orig = b.new_context
    async def nc(**kw):
        ctx = await orig(**kw)
        await ctx.route(re.compile(r'.*rift-runners-speech.*'), route)
        return ctx
    b.new_context = nc
    try:
        return await open_level(b, W, H, world, level, 'Normal', extra_settings={'spanishL1Voice': bool(spanish), 'speakFirst': 1})
    finally:
        b.new_context = orig

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for (world, level, word, spanish, pick) in [(2,1,'ship',True,'right'), (2,1,'ship',True,'wrong'), (2,1,'ship',False,None), (1,3,'peg',True,'right')]:
          for (W, H) in [(1366, 768), (1093, 614)]:
            print(f'W{world}-L{level} {word} spanish={spanish} pick={pick} {W}x{H}')
            await run(b, world, level, word, spanish, pick, W, H)
        await b.close()
if __name__ == '__main__': asyncio.run(main())
