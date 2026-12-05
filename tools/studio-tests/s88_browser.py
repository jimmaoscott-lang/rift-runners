import asyncio
from playwright.async_api import async_playwright
from w3l2_open import open_level, btns
JS = r"""() => {
 const e=window.__eng, out={level:e.level.id, diff:e.difficulty, spawned:{}, errors:[]};
 const keep=e.creatures.slice();
 const mk=(t,n)=>{const a=[]; for(let i=0;i<n;i++){e.spawnCreature(t,1,0.2); const c=e.creatures[e.creatures.length-1]; a.push([c.hp,c.maxHp])} return a};
 const types = e.level.id==='w1-l1' ? ['wisp','splitter','thornking','ironwarden'] : ['rimehound','splitter','thornking','ironwarden'];
 for(const t of types){ const a=mk(t, 200); const m=a.map(x=>x[1]); const mean=m.reduce((p,q)=>p+q)/m.length;
   out.spawned[t]={min:Math.min(...m),max:Math.max(...m),mean:+mean.toFixed(1),distinct:new Set(m).size,full:a.every(x=>x[0]===x[1]),first20:m.slice(0,20)}; }
 // split children
 e.creatures.length=0; const kids=[];
 for(let i=0;i<6;i++){ e.spawnCreature('splitter',1,0.3); const p=e.creatures[e.creatures.length-1]; const n=e.creatures.length;
   e.damageCreature(p,1e7,{damageType:'true'}); const c=e.creatures.slice(n); kids.push({parent:p.maxHp,alive:p.alive,children:c.map(k=>k.type+':'+k.maxHp)}); }
 out.kids=kids;
 e.creatures.length=0; e.creatures.push(...keep);
 return out; }"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for lv,(w,l) in (("w1l1",(1,1)),("w3l3",(3,3))):
      for W,H in ((1366,768),(1093,614)):
        pg=await open_level(b,W,H,w,l,'Normal')
        await pg.wait_for_timeout(1500)
        for n in ("Yes, skip","Skip tutorial","Yes, skip"):
          x=pg.get_by_role("button",name=n,exact=True)
          try:
            if await x.count() and await x.first.is_visible(): await x.first.click(timeout=3000); await pg.wait_for_timeout(700)
          except Exception as ex: pass
        await pg.screenshot(path=f"shots/s88_{lv}_{W}_start.png"); print("buttons",await btns(pg))
        r=await pg.evaluate(JS); print(lv,W,pg._picked,r)
        # natural wave
        await pg.evaluate("()=>window.__eng.callWave()"); await pg.wait_for_timeout(7000)
        print("wave creatures",await pg.evaluate("()=>window.__eng.creatures.filter(c=>c.alive).map(c=>[c.type,c.hp,c.maxHp])"))
        await pg.screenshot(path=f"shots/s88_{lv}_{W}.png")
        # damage one, to show a part bar beside full bars
        await pg.evaluate("()=>{const c=window.__eng.creatures.find(c=>c.alive); if(c) window.__eng.damageCreature(c,c.maxHp*0.5,{damageType:'true'})}"); await pg.wait_for_timeout(600)
        await pg.screenshot(path=f"shots/s88_{lv}_{W}_hit.png")
        print("errors",pg._errs[:6]); await pg.context.close()
    await b.close()
asyncio.run(main())
