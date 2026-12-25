"""Plays saved checker answers through the built mic-test.html in headless Chrome, at both sizes. Usage:
  STUDIO=<Studio folder> tsx check_cases.mts CASES.json     (picks the cases and prints the verdict to expect; edit its word list)
  python3 -I tools/studio-tests/range_server.py <this repo> 8767 &
  PYTHONPATH=tools/studio-tests/pyshim python3 tools/mic-test/check_page.py CASES.json
"""
import asyncio, json, sys
from playwright.async_api import async_playwright
cur={}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    for w,h in ((1366,768),(1093,614)):
      cx=await b.new_context(viewport={'width':w,'height':h},permissions=['microphone']); pg=await cx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e)))
      async def route(r):
        u=r.request.url
        if '/check?ref=' in u: await r.fulfill(json=cur['body'],headers={'access-control-allow-origin':'*'})
        elif '/hear' in u: await r.fulfill(json={'ok':True,'guesses':['x']},headers={'access-control-allow-origin':'*'})
        else: await r.fulfill(json={'ok':True,'azure':True,'available':True,'configured':True},headers={'access-control-allow-origin':'*'})
      await pg.route('**/api/speech/**',route); await pg.route('**workers.dev/**',route)
      await pg.goto('http://localhost:8767/mic-test.html'); await pg.wait_for_timeout(800)
      print(w,h,'top of the Level box:', await pg.eval_on_selector('#level','e=>[...e.options].slice(0,2).map(o=>o.text)'))
      for word,said,body in CASES:
        cur['body']=body
        await pg.fill('#find',word); await pg.wait_for_timeout(100)
        assert (await pg.inner_text('#word')).lower()==word
        await pg.click('#say'); await pg.wait_for_timeout(1500)
        try: await pg.wait_for_function("()=>!document.getElementById('result').hidden && document.getElementById('verdict').textContent",timeout=9000)
        except Exception: await pg.click('#say'); await pg.wait_for_timeout(2500)
        print('  ',word,'said',said,'->',await pg.inner_text('#verdict'))
      print('   page errors',errs); await cx.close()
    await b.close()
CASES=json.load(open(sys.argv[1]))
asyncio.run(main())
