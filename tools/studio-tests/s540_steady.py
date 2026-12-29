import asyncio,json,sys
src=open('s540_tip.py').read(); sys.argv=['tip.py',sys.argv[1],'1366','768','steady']
exec(src[:src.index('async def scene')])
CUR="""()=>{const p=[...document.querySelectorAll('aside')]; for(const el of document.querySelectorAll('aside,aside *')){const k=Object.keys(el).find(k=>k.startsWith('__reactFiber')); let f=k&&el[k]; while(f){let h=f.memoizedState,n=0; while(h&&n<60){const v=h.memoizedState; if(v&&typeof v==='object'&&v.w&&Array.isArray(v.tiles)&&Array.isArray(v.options)) return v.w; h=h.next;n++} f=f.return}} return null}"""
CHO=r"""(w)=>{for(const el of document.querySelectorAll('aside,aside *')){const k=Object.keys(el).find(k=>k.startsWith('__reactFiber')); let f=k&&el[k]; while(f){let h=f.memoizedState,n=0; while(h&&n<200){for(const v of [h.memoizedState,Array.isArray(h.memoizedState)?h.memoizedState[0]:null]) if(Array.isArray(v)&&v.length===3&&v.every(x=>typeof x==='string')&&v.includes(w)) return v.indexOf(w); h=h.next;n++} f=f.return}} return null}"""
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx=await ns['new_ctx'](b,{'tapOnlyMode':True}); await ctx.add_init_script(INIT); pg=await ns['open_level'](ctx,2,2); await pg.wait_for_timeout(1000)
        async def forge():
            w=await pg.evaluate(CUR); i=await pg.evaluate(CHO,w)
            if i is None: return (w,None)
            await pg.locator(f'button[aria-label="Sound {i+1}"]').click(timeout=1500); await pg.wait_for_timeout(200)
            await pg.locator('aside button').filter(has_text=re.compile('^Forge')).last.click(timeout=1500); await pg.wait_for_timeout(80); return (w,i,await pg.evaluate(CUR))
        log=[]; 
        for i in range(3): log.append(await forge()); await pg.wait_for_timeout(1500)
        await pg.evaluate(FULL); t0=await pg.evaluate('performance.now()'); forged=0
        for i in range(12):
            if await pg.evaluate(TIPON): break
            try: log.append(await forge()); forged+=1
            except Exception as e: log.append('blocked:'+str(e)[:60]); 
            for _ in range(15):
                await pg.wait_for_timeout(100)
                if await pg.evaluate(TIPON): break
        print('tip open',await pg.evaluate(TIPON),'after words',forged,'ms',round(await pg.evaluate('performance.now()')-t0),'log',log); v=await pg.evaluate('window.__v'); print('overlap',over(v)); await pg.screenshot(path='steady.png'); await b.close()
asyncio.run(m())
