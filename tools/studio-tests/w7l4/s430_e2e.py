"""S-430 end to end (Claude, Dec 24). Fake mic plus a saved checker reply. Serve the built Studio (with S-430) on port 8765.
Run: python3 -I s430_e2e.py [OUT_DIR]. Three sizes. Expected: "espansion" for expansion leaves the ending card closed, shows
"You got the ending. Check this part...", and lights the ex tile; a miss with no sure tile says "the first part" and lights
nothing; a wrong ending (protector for protection) opens the card as before; "esport" for export says "You got the root";
a second miss shows the word as before; a right read forges."""
import asyncio, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE)]
from playwright.async_api import async_playwright
import s128_tapcheck_e2e as E
OUT = sys.argv[1] if len(sys.argv) > 1 else None
V = os.path.join(HERE, '..', '..', 'robot-voice-test')
rows = [json.loads(l) for l in open(os.path.join(V, 'w7l4-first-part', 'replies-first-part.jsonl'), encoding='utf-8')]
def reply(target, said, voice): return next(r for r in rows if r['target'] == target and r['said'] == said and r['voice'] == voice)
# name, reply, what should show: (line, lit tile or None, card open)
THIS = 'Check this part, then read the word again.'
CASES = [
 ('espansion', reply('expansion', 'espansion', 'libri12'), ('You got the ending. ' + THIS, 'ex', False)),
 ('no sure tile', reply('information', 'informahtion', 'libri12'), ('You got the ending. Check the first part, then read the word again.', None, False)),
 ('wrong ending', reply('protection', 'protector', 'libri12'), ("Let's check the ending of the word, then read it again.", None, True)),
 ('root word', reply('export', 'esport', 'libri12'), ('You got the root. ' + THIS, 'ex', False)),
 ('right read', reply('expansion', 'expansion', 'libri87'), None),
]
LOOK = r"""() => { const vis = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth; };
  const lit = [...document.querySelectorAll('[data-check-tile="true"]')];
  const tiles = [...document.querySelectorAll('button[title="Tap to hear this part"]')];
  return { card: Boolean(document.getElementById('sound-rule-title')), lit: lit.map((e) => e.innerText.trim()), litOnScreen: lit.every(vis),
    tiles: tiles.map((e) => e.innerText.trim()), tilesOnScreen: tiles.every(vis), body: document.body.innerText,
    lineOnScreen: (t) => null, sounds: [...document.querySelectorAll('button[aria-label^="Sound "]')].filter(e=>e.offsetParent).length }; }"""
LINE_VIS = r"""(t) => { const e = [...document.querySelectorAll('div')].filter((d) => d.innerText.trim() === t).pop(); if (!e) return false; const r = e.getBoundingClientRect(); return r.width > 0 && r.top >= 0 && r.bottom <= innerHeight && r.right <= innerWidth; }"""
bad = 0
def ck(name, cond, got=''):
    global bad; bad += (not cond); print(('  ok   ' if cond else '  FAIL ') + name + (f'  [{got}]' if not cond else ''))
async def say(pg):
    await pg.get_by_role('button', name=re.compile('SAY IT')).first.click(); await pg.wait_for_timeout(1500)
    for _ in range(50):  # the fake mic listens for a few seconds, then the saved reply comes back
        await pg.wait_for_timeout(300)
        if not re.search(r'Speak now|Opening mic|Checking|Listening', await pg.evaluate('() => document.body.innerText')): break
    await pg.wait_for_timeout(700)
async def one(b, W, H, name, r, want):
    async def route(rt):
        u = rt.request.url
        if u.endswith('/health'): await rt.fulfill(status=200, content_type='application/json', body=json.dumps({'ok': True, 'region': 'test'}))
        elif '/check' in u: await rt.fulfill(status=200, content_type='application/json', body=json.dumps(r['json']))
        else: await rt.continue_()
    pg = await E.open_level_with(b, W, H, 7, 4, False, route); await pg.wait_for_timeout(1500)
    for _ in range(8):
        await pg.evaluate(E.SWAP, r['target']); await pg.wait_for_timeout(600)
        if await pg.evaluate(E.WORD) == r['target']: break
    c0 = await E.crystals(pg); await say(pg); c1 = await E.crystals(pg); st = await pg.evaluate(LOOK)
    print(f'{name} {W}x{H}: lit {st["lit"]} tiles {st["tiles"]} card {st["card"]} crystals {c0}->{c1}')
    if OUT: await pg.screenshot(path=os.path.join(OUT, f's430_{name.replace(" ", "_")}_{W}x{H}.png'))
    if want is None:
        ck('a right read forges at once: no card, no lit tile', c1 > c0 and not st['card'] and not st['lit'], (c0, c1, st['card'], st['lit']))
    else:
        line, tile, card = want
        ck('the line shows' + ('' if card else ' and is on screen'), line in st['body'] and (card or await pg.evaluate(LINE_VIS, line)), st['body'][-300:])
        ck('the card is ' + ('open' if card else 'closed'), st['card'] == card, st['card'])
        ck('lit tile: ' + str(tile), st['lit'] == ([tile] if tile else []) and st['litOnScreen'], st['lit'])
        ck('no crystals, same word', c1 == c0 and await pg.evaluate(E.WORD) == r['target'], (c0, c1))
        if not card:
            ck('every tile shows and is on screen; three choices stay', len(st['tiles']) >= 2 and st['tilesOnScreen'] and st['sounds'] == 3, (st['tiles'], st['sounds']))
            await say(pg); st2 = await pg.evaluate(LOOK)
            ck('second miss: the word is shown the old way, no lit tile, no card', 'Listen to the word, then say it or tap Forge.' in st2['body'] and not st2['lit'] and not st2['card'], (st2['lit'], st2['card']))
    errs = [e for e in pg._errs if 'favicon' not in e and '404' not in e]
    ck('no console errors', not errs, errs[:2])
    await pg.context.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'])
        for (W, H) in [(1366, 768), (1093, 614), (1093, 500)]:
            for name, r, want in CASES: await one(b, W, H, name, r, want)
        await b.close()
    print('FAILED' if bad else 'ALL PASS', bad)
asyncio.run(main())
