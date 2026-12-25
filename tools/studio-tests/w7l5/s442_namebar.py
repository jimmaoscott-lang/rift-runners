import asyncio,sys
import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
w,h=int(sys.argv[1]),int(sys.argv[2]); W.URL=f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await W.open_level(b,w,h,world=7,level=5,diff='Normal'); await pg.wait_for_timeout(4500)
    for i,s in enumerate((.02,.09,.16,.24)):
      ys=await pg.evaluate("""async (s) => { const e=window.__eng; e.creatures=[]; e.spawnQueue=[{at:1e9,type:'wisp',hpMult:1,path:0}]; e.phase='wave'; e.defenders=[]; e.spawnCreature('vaultkeeper',1,s,0,false,0); const c=e.creatures[0]; c.speed=0; c.hp=c.maxHp*.8; c.summonsUsed=2; await new Promise(r=>setTimeout(r,500));
        const P=CanvasRenderingContext2D.prototype,o=P.fillText; const ys=[]; P.fillText=function(t,x,y){ if(t==='VAULT KEEPER'){const m=this.getTransform(); const q=this.canvas.getBoundingClientRect(); ys.push(Math.round(((y-13)*m.d+m.f)*q.height/this.canvas.height+q.top));} return o.apply(this,arguments);}; await new Promise(r=>setTimeout(r,400)); P.fillText=o; return [Math.min(...ys),Math.max(...ys)]; }""",s)
      print(w,h,'spot',s,'name top px',ys,'OK' if ys[0]>=41 else 'HIDDEN'); await pg.screenshot(path=f'{os.environ.get('SHOTS','/tmp')}/bar_{w}x{h}_{i}.png')
    await b.close()
asyncio.run(main())
