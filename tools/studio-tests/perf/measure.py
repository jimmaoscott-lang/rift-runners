import asyncio, json, sys
from playwright.async_api import async_playwright
from w3l2_open import open_level

SETUP = r"""() => {
  const e = window.__eng;
  const mk = (type,x,y,lvl,spec)=>{
    const pad={id:'t'+Math.random(),kind:'tower',x,y,s:0,def:null};
    e.pads.push(pad); e.crystals=99999; e.placeDefender(pad,type);
    const d=pad.def; if(!d){window.__fail=(window.__fail||[]).concat(type);return;} d.level=lvl; if(spec) d.spec=spec;
    const st=e.getDefenderStats(d); if(st.hp){d.maxHp=st.hp;d.hp=st.hp;}
  };
  const L=[['rail',800,395,3,'a'],['rail',600,495,3,'b'],['rail',420,515,3,'a'],
   ['frost',900,385,3,'a'],['frost',650,480,3,'a'],['tesla',1000,335,3,'a'],['tesla',500,505,3,'a'],
   ['acid',350,505,3,'a'],['archer',1150,325,3,'a'],['lens',700,455,3,'a'],['gravity',560,600,2,null]];
  for(const a of L) mk(...a);
  e.anchor=1e7; e.crystals=99999; e.setSpeed(2,true);
  return (window.__fail||[]).join()+'|'+e.defenders.map(d=>d.type+d.level).join(',');
}"""
START = r"""(sc) => {
  const e = window.__eng;
  e.phase='between'; e.autoWaveTimer=0;
  if(sc==='mid'){ e.wave=3; e.bonusActive=false; }
  if(sc==='last'){ e.wave=6; e.bonusActive=false; }
  if(sc==='bonus1'){ e.wave=7; e.bonusActive=true; e.bonusWave=0; }
  if(sc==='bonus3'){ e.wave=9; e.bonusActive=true; e.bonusWave=2; }
  window.__frames=[]; window.__counts=[]; window.__snaps=0; window.__reset=true;
  const cb=e.callbacks; if(!cb.__w){const o=cb.onSnapshot; cb.onSnapshot=(s)=>{window.__snaps++; return o(s)}; cb.__w=1;}
  let last=performance.now();
  const tick=(t)=>{ if(window.__reset||true){window.__frames.push(t-last);} last=t; if(!window.__stop) requestAnimationFrame(tick)};
  window.__stop=false; requestAnimationFrame(tick);
  window.__ci=setInterval(()=>{window.__counts.push({t:performance.now(),cr:e.creatures.length,pr:e.projectiles.length,pa:e.particles.length,ri:e.rings.length,ex:e.explosions.length,ft:e.floatingTexts.length,la:e.lightningArcs.length,cra:e.craters.length,cd:e.crystalDecals.length,bs:e.bloomShards.length,me:e.meteors.length,sq:e.spawnQueue.length,phase:e.phase,wave:e.wave,snaps:window.__snaps})},500);
  e.callWave();
  return e.phase+' wave'+e.wave+' q'+e.spawnQueue.length;
}"""
STOP = r"""() => { window.__stop=true; clearInterval(window.__ci); return {frames:window.__frames, counts:window.__counts}; }"""

def stats(fr):
    fr=sorted(fr); n=len(fr)
    return dict(n=n, median=fr[n//2], p95=fr[int(n*.95)], p99=fr[int(n*.99)], over33=sum(1 for x in fr if x>33.5), over50=sum(1 for x in fr if x>50), max=fr[-1], mean=sum(fr)/n)

async def run(rate, sc, secs, tag=''):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await open_level(b,1366,768,3,4,'Expert')
        cdp = await pg.context.new_cdp_session(pg)
        print(await pg.evaluate(SETUP))
        await pg.wait_for_timeout(1500)
        if rate>1: await cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate})
        print(await pg.evaluate(START, sc))
        for _ in range(secs):
            await pg.wait_for_timeout(1000)
            ph = await pg.evaluate("()=>window.__eng.phase")
            if ph!='wave': break
        res = await pg.evaluate(STOP)
        fr=res['frames'][2:]; c=res['counts']
        st=stats(fr)
        mx={k:max(x[k] for x in c) for k in ['cr','pr','pa','ri','ex','ft','la','cra','cd','bs','me']}
        dur=(c[-1]['t']-c[0]['t'])/1000 if len(c)>1 else 1
        snaps=(c[-1]['snaps']-c[0]['snaps'])/dur if len(c)>1 else 0
        out=dict(rate=rate,sc=sc,stats=st,maxcounts=mx,snaps_per_s=snaps,dur=dur,errs=pg._errs[:3])
        print(json.dumps(out))
        json.dump(dict(out=out,counts=c),open(f'res_{sc}_{rate}{tag}.json','w'))
        await b.close()
if __name__=='__main__':
    asyncio.run(run(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv)>4 else ''))
