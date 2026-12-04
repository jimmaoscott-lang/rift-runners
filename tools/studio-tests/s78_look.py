"""S-78: crystal close-ups, Loadout card in English/Spanish, 4th Rail toast. Usage: python3 -I s78_look.py W H TAG REDUCED(0|1)"""
import asyncio, json, re, sys
sys.path.insert(0, '/home/claude/rift-runners/tools/studio-tests')
from w3l2_open import *
from playwright.async_api import async_playwright
W,H,TAG,RED=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]=='1'
OUT='/home/claude/tests/shots'
SET=r"""(spec)=>{ const e=window.__eng; e.tutorialFreeze=false; e.phase='wave'; e.spawnQueue=[]; e.creatures=[]; e.projectiles=[]; e.defenders=[]; e.crystals=99999; e.setPaused(true);
 const at=(f)=>{e.spawnCreature('brute',1,f); const c=e.creatures.pop(); return {x:c.x,y:c.y}};
 const list=['brute','wisp','rimehound','cragtroll']; const F=[0.50,0.56,0.62,0.68];
 list.forEach((t,i)=>{e.spawnCreature(t,1,F[i]); const c=e.creatures[e.creatures.length-1]; c.speed=0; c.hp=c.maxHp=1e6; c.foamTimer=30; c.foamSlow=0.5; c.foamBurnDps=spec?10:0; c.foamAge=0;});
 const p=at(0.45); e.placeDefender({id:'x',kind:'tower',x:p.x,y:p.y-110,s:0,def:null},'foam'); const d=e.defenders[0]; d.level=3; d.spec=spec; d.cd=999;
 return e.creatures.map(c=>[Math.round(c.x),Math.round(c.y)]) }"""
async def shot(pg,name,pts):
  box=await pg.evaluate("()=>{const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0]; const r=c.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}")
  await pg.screenshot(path=f'{OUT}/{name}.png')
  from PIL import Image
  im=Image.open(f'{OUT}/{name}.png'); x,y,w,h=box; s=max(w/1600,h/900)
  ox=x+(w-1600*s)/2; oy=y+(h-900*s)/2
  xs=[ox+p[0]*s for p in pts]; ys=[oy+p[1]*s for p in pts]
  cr=im.crop((int(max(0,min(xs)-70)),int(max(0,min(ys)-100)),int(min(W,max(xs)+70)),int(min(H,max(ys)+50))))
  cr.resize((cr.width*3,cr.height*3)).save(f'{OUT}/{name}_crop.png')
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await open_level(b,W,H,world=3,level=3,reduced=RED,extra_settings={"reducedMotion":RED})
    for spec in [None,'a']:
      pts=await pg.evaluate(SET,spec); n=spec or 'plain'
      await pg.evaluate("()=>{const e=window.__eng; e.setPaused(false)}"); await pg.wait_for_timeout(900)
      await shot(pg,f's78_{n}_early_{TAG}',pts)
      await pg.wait_for_timeout(2200); await shot(pg,f's78_{n}_late_{TAG}',pts)
      print(n,await pg.evaluate("()=>window.__eng.creatures.map(c=>[c.type,+c.foamAge.toFixed(1),+c.foamTimer.toFixed(1)])"))
    # live shots from a Crystal Bloom tower
    pts=await pg.evaluate(SET,'b')
    await pg.evaluate("()=>{const e=window.__eng; e.creatures.forEach(c=>{c.foamTimer=0}); e.defenders[0].cd=0; e.setPaused(false)}")
    for i in range(40):
      await pg.wait_for_timeout(60)
      if await pg.evaluate("()=>window.__eng.creatures.some(c=>c.foamTimer>0)"): break
    await pg.wait_for_timeout(60); await shot(pg,f's78_bloom_{TAG}',pts)
    print('bloom coated',await pg.evaluate("()=>window.__eng.creatures.filter(c=>c.foamTimer>0).length"))
    # Loadout card
    await pg.evaluate("()=>{const e=window.__eng; e.creatures=[]; e.defenders=[]; e.phase='build'; e.setPaused(true)}")
    lo=pg.get_by_role("button",name=re.compile("Loadout")).first
    if await lo.count():
      await lo.click(); await pg.wait_for_timeout(700); await pg.screenshot(path=f'{OUT}/s78_loadout_{TAG}.png')
      t=await pg.inner_text('body'); print('loadout has name',"Rift Crystal Launcher" in t,'old name',"Foam" in t)
    print('errors',[x for x in pg._errs if 'Failed to load' not in x and 'fonts.g' not in x][:5]); await b.close()
    # Spike, Golem, Rail limits with the toast
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await open_level(b,W,H,world=3,level=3,diff='Expert')
    r=await pg.evaluate(r"""()=>{ const e=window.__eng; e.tutorialFreeze=false; e.crystals=99999; const R={};
      const toasts=[]; const o=e.callbacks.onToast; e.callbacks.onToast=(m)=>{toasts.push(m); o(m)};
      const spots=[]; for(let v=0.1;v<0.9;v+=0.03) for(let u=0.1;u<0.9;u+=0.02){ const q=e.evaluateFreePlacement(u*1600,v*900,'rail'); if(q.valid && !spots.some(s=>Math.hypot(s[0]-u*1600,s[1]-v*900)<110)) spots.push([u*1600,v*900]); }
      const put=(i)=>{ const q=e.evaluateFreePlacement(spots[i][0],spots[i][1],'rail'); const n=e.defenders.length; e.placeDefender({id:'r'+i+Math.random(),kind:'tower',x:spots[i][0],y:spots[i][1],s:0,def:null},'rail'); return e.defenders.length>n };
      R.spots=spots.length; R.builds=[0,1,2,3].map(put); R.toast=toasts.slice(-1)[0]; R.count=e.defenders.filter(d=>d.type==='rail').length;
      window.__spots=spots; return R }""")
    print(r)
    # real clicks: pick Rail in the bar and click a free spot
    await pg.evaluate("()=>{const e=window.__eng; e.defenders=[]; e.crystals=99999}")
    box=await pg.evaluate("()=>{const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0]; const r=c.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]}")
    spots=await pg.evaluate("()=>window.__spots")
    s=min(box[2]/1600,box[3]/900); ox=box[0]+(box[2]-1600*s)/2; oy=box[1]+(box[3]-900*s)/2
    built=[]
    sel=pg.locator("[data-tut='defender-bar'] button",has_text=re.compile("Rail"))
    print('rail in bar',await sel.count())
    if await sel.count():
      for sp in spots:
        if await pg.evaluate("()=>window.__eng.defenders.length")>=3 and len(built)>=4: break
        if await pg.evaluate("()=>window.__eng.buildSel")!='rail': await sel.first.click(); await pg.wait_for_timeout(150)
        n=await pg.evaluate("()=>window.__eng.defenders.length")
        await pg.mouse.click(ox+sp[0]*s,oy+sp[1]*s); await pg.wait_for_timeout(250)
        m=await pg.evaluate("()=>window.__eng.defenders.length")
        if m>n: built.append(sp)
        if n==3:
          await pg.screenshot(path=f'{OUT}/s79_toast_{TAG}.png'); t=await pg.inner_text('body'); print('4th click: count',m,'toast shown','You can have 3 Rail Turrets at a time. Sell one to move it.' in t); break
      sold=await pg.evaluate("()=>{const e=window.__eng; const d=e.defenders[0]; const f=e.sellDefender||e.sellSelected; e.selectedDefender=d; if(e.sellDefender) e.sellDefender(d.id); else if(e.sellSelected) e.sellSelected(); return [typeof e.sellDefender, typeof e.sellSelected, e.defenders.length]}"); print('after sell',sold)
    r=await pg.evaluate(r"""()=>{const e=window.__eng; const spots=window.__spots; const R={}; let k=spots.length-1; const n0=e.defenders.filter(d=>d.type==='rail').length; while(k>=0){const n=e.defenders.length; e.placeDefender({id:'z'+k,kind:'tower',x:spots[k][0],y:spots[k][1],s:0,def:null},'rail'); k--; if(e.defenders.length>n) break;} R.railsBefore=n0; R.railsAfter=e.defenders.filter(d=>d.type==='rail').length;
      for(const t of ['golem','spike']){ let c=0; for(let i=2;i<e.level.pathUv.length*20;i++){ const idx=i/(e.level.pathUv.length*20); const f=0.3+idx*0.65; if(f>0.95)break; e.spawnCreature('brute',1,f); const cr=e.creatures.pop(); const n=e.defenders.length; e.placeDefender({id:t+i,kind:'trail',x:cr.x,y:cr.y,s:f,def:null},t); if(e.defenders.length>n){c++; i+=6} } R[t]=c } return R}""")
    print('after sell rebuild, golem/spike max',r)
    print('errors',[x for x in pg._errs if 'Failed to load' not in x and 'fonts.g' not in x][:5]); await b.close()
asyncio.run(main())
