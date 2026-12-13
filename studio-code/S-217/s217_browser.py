# S-217 browser check: a forced battle end makes a level record and sends it to the (faked) Sheet script.
import asyncio, json, sys
sys.path.insert(0, '/home/user/rift-runners/tools/studio-tests')
from w3l2_open import open_level, FIND
from playwright.async_api import async_playwright
CODE = sys.argv[1]
ADDR = 'https://script.google.com/macros/s/AKfycbTESTTESTTESTTESTTEST123/exec'
async def run(W, H):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        posts = []
        res = {}
        async def handle(route, req):
            if req.method == 'POST':
                body = json.loads(req.post_data); posts.append(body)
                await route.fulfill(status=200, headers={'access-control-allow-origin': '*', 'content-type': 'application/json'},
                                    body=json.dumps({'ok': True, 'got': [r['id'] for r in body['records']]}))
            else:
                await route.fulfill(status=200, body='{}')
        # open_level makes its own context; patch the browser context creation to add the route and the store
        orig = b.new_context
        async def nc(**kw):
            ctx = await orig(**kw)
            await ctx.route('https://script.google.com/**', handle)
            await ctx.add_init_script("if(!localStorage.getItem('rift_runners_report_v1'))localStorage.setItem('rift_runners_report_v1', JSON.stringify({code:'%s', testAddress:'%s'}));" % (CODE, ADDR))
            return ctx
        b.new_context = nc
        pg = await open_level(b, W, H, world=2, level=1, diff='Normal')
        res['level'] = await pg.evaluate("()=>window.__eng && window.__eng.level.id")
        await pg.evaluate("() => { const e=window.__eng; e.tutorialFreeze=false; e.callWave(); }")
        await pg.wait_for_timeout(1500)
        await pg.evaluate("() => { const e=window.__eng; e.anchor = 1; e.creatures.forEach(c => { c.s = 0.999; }); }")
        for _ in range(40):
            await pg.wait_for_timeout(500)
            if posts: break
        await pg.wait_for_timeout(1000)
        store = json.loads(await pg.evaluate("()=>localStorage.getItem('rift_runners_report_v1')"))
        res['posts'] = len(posts)
        rec = posts[0]['records'][0] if posts else None
        res['record'] = {k: rec[k] for k in ('kind', 'code', 'level', 'diff', 'win', 'words', 'minutes', 'checker')} if rec else None
        res['queue_after'] = len(store['queue']); res['sent_log'] = len(store['sent'])
        res['errors'] = [e for e in pg._errs if 'speech' not in e.lower() and 'workers.dev' not in e and 'ERR_' not in e][:5]
        await b.close()
        return res
for W, H in [(1366, 768), (1093, 614)]:
    print(W, H, json.dumps(asyncio.run(run(W, H))))
