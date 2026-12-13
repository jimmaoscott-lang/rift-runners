# S-195 browser check: Furnace Core (W2-L5) in Tap only mode at 1366x768 and 1093x614.
# Easy: locks read x/5; a missed word comes back as the 4th word after it; most words come from open locks.
# Normal: locks read x/6 (the level's own 6 of 7). Serve the built Studio on port 8765. Run: python3 -I s195_play.py
import asyncio, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 's130_teacher_note.py')).read()
ns = {}; exec(src[src.index('WORD ='):src.index('CLEAR =')], ns)
WORD, CHOICES = ns['WORD'], ns['CHOICES']
from playwright.async_api import async_playwright
from w3l2_open import open_level
R = []
def ck(n, ok, d=''): R.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('  ' + str(d)[:300] if d else ''))
LOCKS = "()=>[...document.body.innerText.matchAll(/(\\d+)\\/(\\d+)/g)].map(m=>m[0])"
PAT = "(w)=>{const lv=window.__eng.level; const e=[...lv.realWords,...lv.runes].find(x=>x.w===w); return e ? (e.pattern||'') : null}"
MODAL_BTNS = "()=>{const m=[...document.querySelectorAll('div.fixed.inset-0')].filter(e=>e.offsetParent!==null||getComputedStyle(e).display!=='none'); return m.length? [...m[m.length-1].querySelectorAll('button')].map(b=>(b.innerText.trim()||b.getAttribute('aria-label')||'')):null}"
CLICK_MODAL = "()=>{const m=[...document.querySelectorAll('div.fixed.inset-0')]; if(!m.length) return 'none'; const bs=[...m[m.length-1].querySelectorAll('button')]; const b=bs.find(x=>!x.disabled && /^(got it|close|continue|ok|keep going|done)$/i.test(x.innerText.trim())); if(b){b.click(); return 'clicked '+b.innerText.trim()} return 'wait'}"
async def dismiss(pg):
    for _ in range(80):
        r = await pg.evaluate(CLICK_MODAL)
        if r == 'none': return
        if r.startswith('clicked'): pg._seen = getattr(pg, '_seen', set()) | {r}
        await pg.wait_for_timeout(300)
async def answer(pg, right):
    w = await pg.evaluate(WORD); ch = await pg.evaluate(CHOICES)
    if not ch: return w, False
    order = [ch.index(w)] if right else [i for i, x in enumerate(ch) if x != w][:1] + [ch.index(w)]
    for i in order:
        await pg.locator(f'button[aria-label="Sound {i+1}"]').click(); await pg.wait_for_timeout(150)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(450)
        await dismiss(pg)
    for _ in range(20):
        await pg.wait_for_timeout(250)
        if await pg.evaluate(WORD) != w: break
    return w, True
async def run(b, W, H, diff, need):
    tag = f'{W}x{H} {diff}'
    pg = await open_level(b, W, H, 2, 5, diff, extra_settings={'tapOnlyMode': True})
    await pg.wait_for_timeout(1200)
    await pg.evaluate("()=>{const e=window.__eng; e.tutorialFreeze=false;}")
    locks = await pg.evaluate(LOCKS)
    ck(f'{tag} lock counters read x/{need}', any(x.endswith('/' + str(need)) for x in locks), locks)
    if diff == 'Easy':
        seq = []
        w0, ok = await answer(pg, False); seq.append(w0)
        for _ in range(7):
            w, ok = await answer(pg, True); seq.append(w)
        ck(f'{tag} missed word "{w0}" comes back as the 4th word after it', len(seq) > 4 and seq[4] == w0, seq)
        pats = [await pg.evaluate(PAT, w) for w in seq]
        ck(f'{tag} words carry lock patterns', sum(1 for p in pats if p) >= 6, pats)
    errs = [e for e in pg._errs if 'workers.dev' not in e and 'ERR_' not in e and '403' not in e and '404' not in e]
    ck(f'{tag} no console errors', not errs, errs[:3])
    print('  modals seen:', getattr(pg, '_seen', None))
    if os.environ.get('OUT'): await pg.screenshot(path=os.path.join(os.environ['OUT'], f's195_{W}_{diff}.png'))
    await pg.context.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in [(1366, 768), (1093, 614)]:
            await run(b, W, H, 'Easy', 5); await run(b, W, H, 'Normal', 6)
        await b.close()
    print(f'{sum(R)} of {len(R)} checks pass')
asyncio.run(main())
