"""S-432 and S-433 end to end (Claude, Dec 24). Fake mic plus saved checker replies. Serve the built Studio on port 8765
(PORT in the environment for another). Run: python3 -I s432_433_e2e.py [OUT_DIR]. Three sizes.
A "auction" for action lights the ac tile. B the lit tile goes off when the mic opens again, so a Sound check on the next try
shows no lit tile. C three misses the mic placed before the ending do not open the mic check. D a Battle Order waits while a
word is in the middle of a try, then opens once the word is forged. E with no try under way the order opens at once."""
import asyncio, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE)]
from playwright.async_api import async_playwright
import w3l2_open as W
import s128_tapcheck_e2e as E
if os.environ.get('PORT'): W.URL = f"http://localhost:{os.environ['PORT']}/rift-runners-studio/"
OUT = sys.argv[1] if len(sys.argv) > 1 else None
V = os.path.join(HERE, '..', '..', 'robot-voice-test')
rows = [json.loads(l) for f in ('w7l4-first-part/replies-first-part.jsonl', 'w7l4-r-vowel/replies-r-vowel.jsonl') for l in open(os.path.join(V, f), encoding='utf-8')]
json_rows = rows + [json.loads(l) for l in open(os.path.join(V, 'w7l4-first-part', 'replies-first-part.jsonl'), encoding='utf-8')]
def reply(target, said, voice): return next(r for r in rows if r['target'] == target and r['said'] == said and r['voice'] == voice)
THIS = 'You got the ending. Check this part, then read the word again.'
LOOK = r"""() => ({ card: Boolean(document.getElementById('sound-rule-title')), lit: [...document.querySelectorAll('[data-check-tile="true"]')].map((e) => e.innerText.trim()),
  body: document.body.innerText, micCheck: /Quick Sound Check/i.test(document.body.innerText),
  order: [...document.querySelectorAll('[data-testid="battle-order-card"]')].some((e) => e.offsetParent) })"""
GAP = "() => { const e = window.__eng; e.creatures.length = 0; e.wave = 2; e.phase = 'between'; e.wordsUntilWave = 0; e.autoWaveTimer = 0; e.setPaused(false); e.emitSnapshot(); }"
bad = 0
def ck(name, cond, got=''):
    global bad; bad += (not cond); print(('  ok   ' if cond else '  FAIL ') + name + (f'  [{str(got)[:200]}]' if not cond else ''))
async def say(pg):
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); await pg.wait_for_timeout(1500)
    for _ in range(50):
        await pg.wait_for_timeout(300)
        if not re.search(r'Speak now|Opening mic|Checking|Listening', await pg.evaluate('() => document.body.innerText')): break
    await pg.wait_for_timeout(700)
async def word(pg, w):
    for _ in range(8):
        await pg.evaluate(E.SWAP, w); await pg.wait_for_timeout(600)
        if await pg.evaluate(E.WORD) == w: return
async def page(b, W_, H, hold):
    async def route(rt):
        u = rt.request.url
        if u.endswith('/health'): await rt.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await rt.fulfill(status=200, content_type='application/json', body=json.dumps(hold['r']['json']))
        else: await rt.continue_()
    pg = await E.open_level_with(b, W_, H, 7, 4, False, route); await pg.wait_for_timeout(1500); return pg
async def done(pg, name, W_, H):
    if OUT: await pg.screenshot(path=os.path.join(OUT, f's432_{name}_{W_}x{H}.png'))
    errs = [e for e in pg._errs if 'favicon' not in e and '404' not in e]
    ck('no console errors', not errs, errs[:2]); await pg.context.close()
async def size(b, W_, H):
    print(f'--- {W_} x {H}')
    # A
    hold = {'r': reply('action', 'auction', 'libri12')}; pg = await page(b, W_, H, hold); await word(pg, 'action'); await say(pg); st = await pg.evaluate(LOOK)
    ck('A "auction": the line, the ac tile lit, the card closed', THIS in st['body'] and st['lit'] == ['ac'] and not st['card'], (st['lit'], st['card'], st['body'][-200:]))
    await done(pg, 'A', W_, H)
    # B
    hold = {'r': reply('expansion', 'espansion', 'libri12')}; pg = await page(b, W_, H, hold); await word(pg, 'expansion'); await say(pg); st = await pg.evaluate(LOOK)
    ck('B first try: the ex tile is lit', st['lit'] == ['ex'], st['lit'])
    hold['r'] = reply('expansion', 'espansion', 'libri203'); await say(pg); st = await pg.evaluate(LOOK)
    ck('B second try is a Sound check and no tile is lit', 'The mic could not tell those sounds apart' in st['body'] and st['lit'] == [], (st['lit'], st['body'][-200:]))
    await done(pg, 'B', W_, H)
    # C
    hold = {'r': reply('expansion', 'espansion', 'libri12')}; pg = await page(b, W_, H, hold); await word(pg, 'expansion'); await say(pg); await say(pg)
    hold['r'] = reply('extension', 'estension', 'libri12'); await word(pg, 'extension'); await say(pg); st = await pg.evaluate(LOOK)
    ck('C three misses placed before the ending: no mic check opens, no "Mic trouble" offer', not st['micCheck'] and 'Mic trouble' not in st['body'], st['body'][-200:])
    await done(pg, 'C', W_, H)
    # D
    hold = {'r': reply('expansion', 'espansion', 'libri12')}; pg = await page(b, W_, H, hold); await word(pg, 'expansion'); await say(pg)
    await pg.evaluate(GAP.replace('e.wordsUntilWave = 0', 'e.wordsUntilWave = 3')); await pg.wait_for_timeout(2500); st = await pg.evaluate(LOOK)  # 3 words left in the gap: with 0 the forged word starts the wave and the order is owed to the next gap
    ck('D the gap came while the word was missed once: no Battle Order yet, the word and its lit tile still show', not st['order'] and st['lit'] == ['ex'], (st['order'], st['lit']))
    hold['r'] = next(r for r in json_rows if r['target'] == 'expansion' and r['said'] == 'expansion' and r['voice'] == 'libri87')
    await say(pg); await pg.wait_for_timeout(2500); st = await pg.evaluate(LOOK)
    ck('D after the word is forged the Battle Order opens', st['order'], st['body'][-200:])
    await done(pg, 'D', W_, H)
    # E
    hold = {'r': reply('expansion', 'espansion', 'libri12')}; pg = await page(b, W_, H, hold); await pg.evaluate(GAP); await pg.wait_for_timeout(2000); st = await pg.evaluate(LOOK)
    ck('E no try under way: the Battle Order opens at once', st['order'], st['body'][-200:])
    await done(pg, 'E', W_, H)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for (W_, H) in [(1366, 768), (1093, 614), (1093, 500)]: await size(b, W_, H)
        await b.close()
    print('FAILED' if bad else 'ALL PASS', bad)
asyncio.run(main())
