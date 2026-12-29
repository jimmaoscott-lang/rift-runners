import asyncio,json,sys
src=open('s540_tip.py').read(); sys.argv=['tip.py','8771','1366','768','mic']
exec(src[:src.index('async def scene')])
async def mic(b):
    ctx=await ns['new_ctx'](b); await ctx.add_init_script(INIT); ns['URL']='http://localhost:5199/'; pg=await ns['open_level'](ctx,2,2)
    await pg.evaluate("async()=>{window.__s=(await import('/src/lib/audio.ts')).sound; window.__s.duck(2)}"); await pg.evaluate(FULL); await pg.wait_for_timeout(15000); a=await pg.evaluate(TIPON)
    await pg.evaluate("window.__s.duck(0)"); t=0
    while t<4000 and not await pg.evaluate(TIPON): await pg.wait_for_timeout(100); t+=100
    print('MIC open 15 s, tip open:',a,'| after mic closes, ms:',t,await pg.evaluate(TIPON))
async def tut(b):
    await asyncio.sleep(6); ctx=await ns['new_ctx'](b); await ctx.add_init_script(INIT); ns['URL']='http://localhost:8771/rift-runners-studio/'; pg=await ns['open_level'](ctx,1,1,'Normal',False); await pg.wait_for_timeout(500)
    step=await pg.evaluate("()=>window.__eng.tutorialFreeze"); await pg.evaluate(FULL); await pg.wait_for_timeout(3000); a=await pg.evaluate(TIPON); print('TUT freeze',step,'tip during tutorial:',a,await pg.evaluate("()=>[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/skip/i.test(b.innerText)).map(b=>b.innerText)"))
async def full(b):
    ctx=await ns['new_ctx'](b,None,{'seenKillCapTip':True}); await ctx.add_init_script(INIT)
    async def man(r):
        x=await r.fetch(); j=await x.json(); d=j['en']['rule.softc.v1']; j['en'].update({'hud.killFull.v1':[d[0],1.2]}); await r.fulfill(json=j)
    await ctx.route('**/audio/ui/manifest.json*',man); ns['URL']='http://localhost:8771/rift-runners-studio/'; pg=await ns['open_level'](ctx,2,2); await pg.evaluate(FULL); await pg.wait_for_timeout(5000)
    n=await pg.evaluate('window.__v.length'); g=pg.locator('[data-testid=kill-crystal-gauge]'); l=await g.inner_text(); await g.click(); await pg.wait_for_timeout(900); print('FULL gauge',repr(l),await pg.evaluate(f"window.__v.slice({n}).map(x=>[x.k,Math.round(x.d||0)])"),'tip again:',await pg.evaluate(TIPON))
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def f2(): await asyncio.sleep(14); await full(b)
        print(await asyncio.gather(mic(b),tut(b),f2(),return_exceptions=True)); await b.close()
asyncio.run(m())
