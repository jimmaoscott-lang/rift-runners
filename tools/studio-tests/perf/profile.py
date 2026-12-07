import asyncio, json, sys, collections
from playwright.async_api import async_playwright
from w3l2_open import open_level
from measure import SETUP, START, STOP, stats
WRAP = r"""() => { const e=window.__eng; window.__t={sim:0,fx:0,render:0,snap:0,n:0};
 const w=(name,key)=>{const o=e[name].bind(e); e[name]=function(...a){const t=performance.now(); const r=o(...a); window.__t[key]+=performance.now()-t; return r;}};
 w('stepSimulation','sim'); w('stepEffects','fx'); w('render','render'); w('emitSnapshot','snap');
 // also time sub-draws
 window.__d={};
 for (const n of ['drawPads','drawDepthSortedEntities','drawCreatureSprite','drawProjectiles','drawLightningArcs','drawExplosions','drawRings','drawParticles','drawFloatingTexts','drawLandmarkBadges','drawRiftPortal','drawCampSanctuary','drawRiverShimmer','drawCraters']) {
   const o=e[n].bind(e); window.__d[n]=0; e[n]=function(...a){const t=performance.now(); const r=o(...a); window.__d[n]+=performance.now()-t; return r;}
 }
 return 1; }"""
async def main(rate, sc, secs, prof):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await open_level(b,1366,768,3,4,'Expert')
        cdp = await pg.context.new_cdp_session(pg)
        await pg.evaluate(SETUP); await pg.wait_for_timeout(1500)
        await pg.evaluate(WRAP)
        if rate>1: await cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate})
        if prof:
            await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{'interval':500}); await cdp.send('Profiler.start')
        await pg.evaluate(START, sc)
        for _ in range(secs):
            await pg.wait_for_timeout(1000)
            if await pg.evaluate("()=>window.__eng.phase")!='wave': break
        res = await pg.evaluate(STOP)
        t = await pg.evaluate("()=>[window.__t,window.__d]")
        fr=res['frames'][2:]
        print('frames',json.dumps(stats(fr)))
        n=len(fr); print('per-frame ms (avg over rAF frames): ', {k:round(v/n,2) for k,v in t[0].items() if k!='n'}, 'draw parts', {k:round(v/n,2) for k,v in t[1].items()})
        if prof:
            pr=(await cdp.send('Profiler.stop'))['profile']
            self_t=collections.Counter(); nodes={x['id']:x for x in pr['nodes']}
            dts=pr['timeDeltas']; samples=pr['samples']
            for s,dt in zip(samples,dts):
                cf=nodes[s]['callFrame']; self_t[(cf['functionName'] or '(anon)')+' '+cf['url'].split('/')[-1]+':'+str(cf['lineNumber']+1)]+=dt
            tot=sum(self_t.values())
            print('TOP SELF')
            for k,v in self_t.most_common(25): print(f'{v/1000:9.0f} ms {100*v/tot:5.1f}%  {k}')
        await b.close()
asyncio.run(main(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),len(sys.argv)>4))
