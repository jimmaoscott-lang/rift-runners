"""S-301 Quick Voice Check ending in the Forge (Claude, Dec 19). Usage: python3 s301_forge.py WIDTH HEIGHT [PORT]
W1-L3 with a faked checker that returns a recorded vowel miss for rip (said rop), three times, which opens the Quick Voice Check."""
import asyncio, json, re, sys, os, glob
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
BODY = None
for f in glob.glob('/home/claude/tests/mic-fixtures/*.json'):
    for t in json.load(open(f))['tries']:
        if (t['word'], t.get('myNote')) == ('rip', 'rop') and t.get('azure', {}).get('body'): BODY = t['azure']['body']
_src = open('/home/claude/tests/s130_teacher_note.py').read()
_ns = {}
exec(_src[_src.index('SWAP = r"""'):_src.index('async def run(')].split('HERE =')[0].replace('RES = {}', ''), {'__builtins__': __builtins__, 're': re, 'json': json, 'os': os, 'glob': glob}, _ns)
SWAP = _ns['SWAP']; WORD = _ns['WORD']
FEED = "() => { const d = [...document.querySelectorAll('div')].filter(e => e.offsetParent && /^(Voice check|Read the word|Opening mic|Speak now|The checker|Let's|Listen)/.test(e.innerText.trim()) && e.children.length === 0 && /rounded-xl/.test(e.parentElement.className)); const e = d[0]; return e ? { text: e.innerText.trim(), cls: e.parentElement.className } : null; }"

async def open_forge(b):
    async def route(r):
        u = r.request.url
        if u.endswith('/health'): await r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await r.fulfill(status=200, content_type='application/json', body=json.dumps(BODY))
        else: await r.continue_()
    orig = b.new_context
    async def nc(**kw):
        ctx = await orig(**kw); await ctx.route(re.compile(r'.*rift-runners-speech.*'), route); return ctx
    b.new_context = nc
    try: pg = await W.open_level(b, Wd, Ht, 1, 3, 'Normal', extra_settings={})
    finally: b.new_context = orig
    await pg.wait_for_timeout(1500)
    sk = pg.get_by_role('button', name='Skip tutorial')
    if await sk.count():
        await sk.first.click(); await pg.wait_for_timeout(500)
        y = pg.get_by_role('button', name='Yes, skip')
        if await y.count(): await y.first.click()
        await pg.wait_for_timeout(700)
    return pg
async def got_it(pg):
    g = pg.locator('button:has-text("Got it")')
    if await g.count():
        for _ in range(80):
            if await g.first.is_enabled(): break
            await pg.wait_for_timeout(250)
        await g.first.click(); await pg.wait_for_timeout(600)
async def to_modal(pg):
    for i in range(3):
        for _ in range(8):
            await pg.evaluate(SWAP, 'rip'); await pg.wait_for_timeout(500)
            if await pg.evaluate(WORD) == 'rip': break
        await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(timeout=8000)
        await pg.wait_for_timeout(1800)
        await pg.get_by_role('button', name=re.compile('SPEAK NOW')).first.click(); await pg.wait_for_timeout(3500)
        await got_it(pg)
    return 'quick-voice-check-title' in await pg.content()
async def modal_done_text(pg):
    return (await pg.locator('button:has-text("Done: try the word again"), button:has-text("Back to Battle")').first.inner_text()).strip()
async def banner(pg):
    return await pg.evaluate(r"""() => { const d = [...document.querySelectorAll('div')].filter(e => e.offsetParent && e.children.length === 1 && e.firstElementChild.tagName === 'DIV' && /rounded-xl border/.test(e.className) && /leading-snug/.test(e.className)); const e = d[d.length - 1]; return e ? { text: e.innerText.trim(), cls: e.className } : null; }""")

async def scen(b, kind):
    pg = await open_forge(b)
    ok = await to_modal(pg)
    ck(f"{kind}: the Quick Voice Check opens after three misses", ok)
    if not ok: await pg.context.close(); return
    if kind == 'saved':
        await pg.get_by_role('button', name=re.compile('SAY "RIP"')).first.click(); await pg.wait_for_timeout(1800)
        await pg.screenshot(path=f"{OUT}/s301_saved_{Wd}_listening.png")
        print('NOTE modal buttons while listening:', await pg.eval_on_selector_all('button', "els => els.filter(e => e.offsetParent).map(e => e.innerText.trim().replace(/\\s+/g,' ')).filter(Boolean)"))
        sub = pg.locator('[role=dialog] button:has-text("tap"), [role=dialog] button:has-text("Tap"), [role=dialog] button:has-text("SEND"), [role=dialog] button:has-text("Listening")')
        if await sub.count(): await sub.first.click()
        await pg.wait_for_timeout(3500)
        await pg.screenshot(path=f"{OUT}/s301_saved_{Wd}_aftertry.png")
        await pg.get_by_role('button', name=re.compile('Turn On')).first.click(timeout=5000); await pg.wait_for_timeout(500)
    await pg.screenshot(path=f"{OUT}/s301_{kind}_{Wd}_modal.png")
    txt = await modal_done_text(pg)
    ck(f"{kind}: footer button reads 'Done: try the word again' (no 'Back to Battle')", txt == 'Done: try the word again', txt)
    sw = await pg.evaluate("() => [...document.querySelectorAll('button')].filter(b => b.offsetParent).map(b => b.innerText.trim()).filter(t => /Back to Battle/.test(t))")
    ck(f"{kind}: 'Back to Battle' is gone", not sw, sw)
    a0 = await pg.evaluate("() => window.__sfxCount || 0")
    if kind == 'x':
        await pg.get_by_role('button', name='Close Quick Sound Check').click()
    else:
        await pg.locator('button:has-text("Done: try the word again")').first.click()
    await pg.wait_for_timeout(700)
    ck(f"{kind}: the modal is closed", 'quick-voice-check-title' not in await pg.content())
    t = await pg.inner_text('body')
    word_shown = await pg.evaluate(WORD)
    bn = await banner(pg)
    print("NOTE banner:", bn)
    if kind == 'saved':
        want = f"Voice check done. Your voice is saved. Now say {word_shown} again."
        ck("saved: green line with the real word", bn and bn['text'] == want and 'emerald' in bn['cls'], bn)
    else:
        want = f"Voice check closed. Say {word_shown} again, or use Listen & Pick."
        ck(f"{kind}: amber line with the real word", bn and bn['text'] == want and 'amber' in bn['cls'] and 'red' not in bn['cls'] and 'rose' not in bn['cls'], bn)
    ck(f"{kind}: the word on screen did not change", word_shown == 'rip', word_shown)
    await pg.screenshot(path=f"{OUT}/s301_{kind}_{Wd}_after.png")
    f = await pg.evaluate("() => { const e = document.querySelector('body'); return { sw: document.documentElement.scrollWidth, vw: innerWidth }; }")
    # miss counter: saved resets so the Sound Check offer goes; closed keeps it
    offer = 'Mic trouble with' in t
    if kind == 'saved': ck("saved: miss counter reset (the Mic trouble offer is gone)", not offer, offer)
    else: ck(f"{kind}: miss counter not reset (offer still shows)", offer, offer)
    # next try clears the message
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); await pg.wait_for_timeout(900)
    bn2 = await banner(pg)
    ck(f"{kind}: SAY IT clears the message", bn2 and bn2['text'] != want and 'emerald' not in bn2['cls'] and 'amber' not in bn2['cls'].replace('amber-', 'x-') or (bn2 and bn2['text'] != want), bn2)
    if kind != 'x':
        await pg.get_by_role('button', name=re.compile('SPEAK NOW')).first.click(); await pg.wait_for_timeout(3000)
        await got_it(pg)
        # an extra miss counts like any other try
        s = await pg.inner_text('body')
        ck(f"{kind}: the try counted like any other (a miss line shows)", re.search("Let's check|Listen to the word|checker missed|quick mic check", s) is not None, s[-300:])
    ck(f"{kind}: console clean", not [e for e in pg._errs if 'Failed to load resource' not in e], pg._errs[:3])
    await pg.context.close()

async def scen_listen(b):
    pg = await open_forge(b); await to_modal(pg)
    await pg.locator('button:has-text("Done: try the word again")').first.click(); await pg.wait_for_timeout(600)
    bn = await banner(pg); ok1 = bn and 'Voice check closed' in bn['text']
    # tap a sound choice: clears
    await pg.locator('button[aria-label="Sound 1"]').click(); await pg.wait_for_timeout(500)
    bn2 = await banner(pg)
    ck("closed: tapping a Listen & Pick sound clears the message", ok1 and bn2 and 'Voice check' not in bn2['text'], (bn, bn2))
    await pg.context.close()

async def scen_settings(b):
    ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
    await ctx.route(re.compile(r'.*rift-runners-speech.*'), lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'})))
    await ctx.add_init_script(f"localStorage.setItem('{W.KEY}', JSON.stringify({{settings:{{\"languageAsked\":true}}}}));")
    pg = await ctx.new_page(); pg._errs = []; await pg.goto(W.URL, wait_until="networkidle"); await pg.wait_for_timeout(1500)
    s = pg.get_by_role("button", name="I don't have a code")
    if await s.count(): await s.first.click(); await pg.wait_for_timeout(400)
    await pg.screenshot(path=f"{OUT}/s301_title_{Wd}.png")
    print('NOTE title buttons:', await pg.eval_on_selector_all('button', "els => els.filter(e => e.offsetParent).map(e => (e.innerText.trim() || e.getAttribute('aria-label') || '').replace(/\\s+/g, ' ')).slice(0, 14)"))
    await pg.get_by_role('button', name=re.compile('Settings')).first.click(); await pg.wait_for_timeout(600)
    b2 = pg.get_by_role('button', name=re.compile('^Check '))
    n = await b2.count(); print("NOTE settings buttons:", n, [await b2.nth(i).inner_text() for i in range(min(n, 4))])
    opened = False
    for i in range(n):
        try:
            await b2.nth(i).click(timeout=1500); await pg.wait_for_timeout(500)
            if 'quick-voice-check-title' in await pg.content(): opened = True; break
        except Exception: pass
    ck("Settings: the Quick Sound Check opens", opened)
    if opened:
        tx = await pg.evaluate("() => [...document.querySelectorAll('button')].filter(b => b.offsetParent).map(b => b.innerText.trim())")
        ck("Settings: footer button still says 'Done' and no new wording", 'Done' in tx and 'Done: try the word again' not in tx and 'Back to Battle' not in tx, tx)
    await ctx.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
        for name, fn in [('closed', lambda: scen(b, 'closed')), ('saved', lambda: scen(b, 'saved')), ('x', lambda: scen(b, 'x')), ('listen', lambda: scen_listen(b)), ('settings', lambda: scen_settings(b))]:
            try: await fn()
            except Exception as ex: ck(f"{name} ran to the end", False, repr(ex)[:400])
        await b.close()
    print(f"{sum(ok for _, ok in R)} of {len(R)} passed at {Wd}x{Ht}")
asyncio.run(main())
