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
VARIANTS = {
 'baseline': None,
 'no_filter': "(e,c)=>{Object.defineProperty(c,'filter',{set(v){},get(){return 'none'},configurable:true});return ()=>delete c.filter}",
 'no_shadowBlur': "(e,c)=>{Object.defineProperty(c,'shadowBlur',{set(v){},get(){return 0},configurable:true});return ()=>delete c.shadowBlur}",
 'no_lighter': "(e,c)=>{const d=Object.getOwnPropertyDescriptor(CanvasRenderingContext2D.prototype,'globalCompositeOperation');Object.defineProperty(c,'globalCompositeOperation',{set(v){d.set.call(c,v==='lighter'?'source-over':v)},get(){return d.get.call(c)},configurable:true});return ()=>delete c.globalCompositeOperation}",
 'skip_explosions': "(e,c)=>{const o=e.drawExplosions;e.drawExplosions=()=>{};return ()=>e.drawExplosions=o}",
 'skip_particles': "(e,c)=>{const o=e.drawParticles;e.drawParticles=()=>{};return ()=>e.drawParticles=o}",
 'skip_floatingTexts': "(e,c)=>{const o=e.drawFloatingTexts;e.drawFloatingTexts=()=>{};return ()=>e.drawFloatingTexts=o}",
 'skip_rings': "(e,c)=>{const o=e.drawRings;e.drawRings=()=>{};return ()=>e.drawRings=o}",
 'skip_lightningArcs': "(e,c)=>{const o=e.drawLightningArcs;e.drawLightningArcs=()=>{};return ()=>e.drawLightningArcs=o}",
 'skip_creatures': "(e,c)=>{const o=e.drawCreatureSprite;e.drawCreatureSprite=()=>{};return ()=>e.drawCreatureSprite=o}",
 'skip_pads(lens ring)': "(e,c)=>{const o=e.drawPads;e.drawPads=()=>{};return ()=>e.drawPads=o}",
 'skip_portal_camp': "(e,c)=>{const a=e.drawRiftPortal,b=e.drawCampSanctuary;e.drawRiftPortal=()=>{};e.drawCampSanctuary=()=>{};return ()=>{e.drawRiftPortal=a;e.drawCampSanctuary=b}}",
 'skip_all_fx': "(e,c)=>{const o=['drawExplosions','drawParticles','drawFloatingTexts','drawRings','drawLightningArcs'].map(n=>[n,e[n]]);o.forEach(([n])=>e[n]=()=>{});return ()=>o.forEach(([n,f])=>e[n]=f)}",
 'skip_everything_but_map': "(e,c)=>{const o=['drawExplosions','drawParticles','drawFloatingTexts','drawRings','drawLightningArcs','drawCreatureSprite','drawPads','drawDepthSortedEntities','drawRiftPortal','drawCampSanctuary','drawProjectiles','drawLandmarkBadges'].map(n=>[n,e[n]]);o.forEach(([n])=>e[n]=()=>{});return ()=>o.forEach(([n,f])=>e[n]=f)}",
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
