"""S-488 end to end (Claude, Dec 27). Fake mic plus Mr. Scott's own saved checker replies for blast (mic-fixtures/2026-12-27b.json).
Serve the built Studio (with S-488) on port 8765. Run: python3 -I s488_e2e.py [OUT_DIR]. Three sizes.
Expected: a right reading of blast that was refused before S-488 (short b, clean rest) shows the Sound check with three sound
buttons; the right tap pays as a spoken read; a wrong tap is a miss. A clean reading forges at once with no Sound check."""
import asyncio, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE)]
from playwright.async_api import async_playwright
import s128_tapcheck_e2e as E
OUT = sys.argv[1] if len(sys.argv) > 1 else None
tries = json.load(open(os.path.join(HERE, '..', 'mic-fixtures', '2026-12-27b.json'), encoding='utf-8'))['tries']
def reply(word, outcome, n=0): t = [x for x in tries if x['word'] == word and x['outcome'] == outcome and x['said'] == word][n]; return {'target': word, 'level': 'w2-l5', 'json': t['azure']['body']}
CASES = [('blast short b, right tap', reply('blast', 'miss'), 'right'), ('blast short b, wrong tap', reply('blast', 'miss', 1), 'wrong'), ('blast clean pass', reply('blast', 'match'), None),
         ('blend short b, right tap', reply('blend', 'miss'), 'right')]
bad = 0
def ck(name, cond, got=''):
    global bad; bad += (not cond); print(('  ok   ' if cond else '  FAIL ') + name + (f'  [{got}]' if not cond else ''))
async def one(b, W, H, name, r, pick):
    world, level = int(r['level'][1]), int(r['level'].split('l')[1])
    async def route(rt):
        u = rt.request.url
        if u.endswith('/health'): await rt.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await rt.fulfill(status=200, content_type='application/json', body=json.dumps(r['json']))
        else: await rt.continue_()
    pg = await E.open_level_with(b, W, H, world, level, False, route); await pg.wait_for_timeout(1500)
    for _ in range(8):
        await pg.evaluate(E.SWAP, r['target']); await pg.wait_for_timeout(600)
        if await pg.evaluate(E.WORD) == r['target']: break
    c0 = await E.crystals(pg)
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); await pg.wait_for_timeout(1500)
    for _ in range(30):
        await pg.wait_for_timeout(300); st = await pg.evaluate(E.STATE); c1 = await E.crystals(pg)
        if st['text'] or c1 != c0: break
    ch = await pg.evaluate(E.CHOICES)
    print(f'{name} {W}x{H}: choices {ch} crystals {c0}->{c1}')
    if OUT: await pg.screenshot(path=os.path.join(OUT, f's488_{name.replace(",", "").replace(" ", "_")}_{W}x{H}.png'))
    if pick is None:
        ck('forged at once, no Sound check', c1 > c0 and not st['text'], (c0, c1, st))
    else:
        ck('Sound check line and label show', st['text'] and st['label'], st)
        ck('three sound buttons, the word among them, all on screen', st['sounds'] == 3 and ch and r['target'] in ch and st['choicesOnScreen'], (st, ch))
        ck('SAY IT is off during the check', st['sayOff'] is True, st['sayOff'])
        ck('no crystals yet', c1 == c0, (c0, c1))
        idx = ch.index(r['target']) if pick == 'right' else [i for i, x in enumerate(ch) if x != r['target']][0]
        await pg.locator(f'button[aria-label="Sound {idx+1}"]').click(); await pg.wait_for_timeout(300)
        await pg.get_by_role('button', name=re.compile('^Forge')).first.click(); await pg.wait_for_timeout(900)
        c2 = await E.crystals(pg); st2 = await pg.evaluate(E.STATE); w2 = await pg.evaluate(E.WORD)
        if pick == 'right': ck('right tap pays and the next word comes', c2 > c0 and not st2['text'], (c0, c2, w2))
        else: ck('wrong tap: no pay, same word, three choices, no Sound check line', c2 == c0 and w2 == r['target'] and st2['sounds'] == 3 and not st2['label'], (c0, c2, w2, st2))
    errs = [e for e in pg._errs if 'favicon' not in e and '404' not in e]
    ck('no console errors', not errs, errs[:2])
    await pg.context.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for (W, H) in [tuple(map(int, x.split('x'))) for x in os.environ.get('SIZES', '1366x768,1093x614,1093x500').split(',')]:  # SIZES=1093x500 runs one, so three can go side by side
            for name, r, pick in CASES: await one(b, W, H, name, r, pick)
        await b.close()
    print('FAILED' if bad else 'ALL PASS', bad)
asyncio.run(main())
