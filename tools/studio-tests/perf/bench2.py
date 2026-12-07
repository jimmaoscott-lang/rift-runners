import asyncio, json, sys
from playwright.async_api import async_playwright
from w3l2_open import open_level
from measure import SETUP, START
FREEZE = r"""async () => {
  const e=window.__eng;
  // wait for peak
  for (let i=0;i<400;i++){ if(e.creatures.length>=30 && e.explosions.length>=15) break; await new Promise(r=>setTimeout(r,100)); }
  e.stepSimulation=()=>{}; e.stepEffects=()=>{};
  const c=e.ctx; const st={cr:e.creatures.length,ex:e.explosions.length,pa:e.particles.length,ri:e.rings.length,la:e.lightningArcs.length,ft:e.floatingTexts.length,
    slowed:e.creatures.filter(x=>x.slowTimer>0).length, frozen:e.creatures.filter(x=>x.freezeTimer>0).length, hit:e.creatures.filter(x=>x.hitFlash>0).length, camoFaint:e.creatures.filter(x=>!e.canTarget(x)).length};
  window.__orig={}; for(const n of ['drawParticles','drawFloatingTexts','drawRings','drawLightningArcs','drawExplosions','drawCreatureSprite','drawPads','drawDepthSortedEntities','drawRiftPortal','drawCampSanctuary']) window.__orig[n]=e[n];
  window.__bench=(name,fn)=>{ // fn(e,c) applies variant; returns undo
    const undo=fn?fn(e,c):null;
    const N=40; const ts=[];
    for(let i=0;i<N+5;i++){ const t=performance.now(); e.render(); c.getImageData(0,0,1,1); const d=performance.now()-t; if(i>=5) ts.push(d); }
    if(undo) undo(); ts.sort((a,b)=>a-b); return {name, med:ts[N>>1], mean:ts.reduce((a,b)=>a+b)/N};
  };
  return st;
}"""
def nul(pref):
    return "(e,c)=>{const d=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'filter');Object.defineProperty(c,'filter',{set(v){d.set.call(c,String(v).startsWith('%s')?'none':v)},get(){return d.get.call(c)},configurable:true});return ()=>delete c.filter}" % pref
VARIANTS = {
 'baseline': None,
 'no_filter_all': nul(''),
 'no_filter_frozen(hue-rotate(155)': nul('hue-rotate(155'),
 'no_filter_slowed(hue-rotate(115)': nul('hue-rotate(115'),
 'no_filter_hitflash(brightness(1.85)': nul('brightness(1.85'),
 'no_filter_corrode(sepia': nul('sepia'),
 'no_filter_dash(brightness(1.28)': nul('brightness(1.28'),
}
async def main(rate, sc):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await open_level(b,1366,768,3,4,'Expert')
        cdp = await pg.context.new_cdp_session(pg)
        await pg.evaluate(SETUP); await pg.wait_for_timeout(1000)
        if rate>1: await cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate})
        await pg.evaluate(START, sc)
        print('state', await pg.evaluate(FREEZE))
        print('canvas', await pg.evaluate("()=>[window.__eng.canvas.width,window.__eng.canvas.height,window.devicePixelRatio]"))
        for name,js in VARIANTS.items():
            r = await pg.evaluate("([n,js])=>window.__bench(n, js? eval(js):null)", [name, js])
            print(f"{name:28s} median {r['med']:7.1f} ms  mean {r['mean']:7.1f} ms")
        await b.close()
asyncio.run(main(int(sys.argv[1]), sys.argv[2]))
