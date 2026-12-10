"""S-157 / S-158 check: boss titles, Wyrm size, World 3 creature drawn heights. Usage: python3 -I s157_158.py W H"""
import asyncio, sys, os, json
sys.path.insert(0,'/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd,Ht=int(sys.argv[1]),int(sys.argv[2]); OUT='/home/claude/tests/s157'; R=[]
def ck(n,ok,d=""): R.append(ok); print(("PASS " if ok else "FAIL ")+n+("  "+str(d)[:300] if d else ""))
HOOK=r"""() => { window.__txt=new Set(); window.__img={};
 const f=CanvasRenderingContext2D.prototype.fillText; CanvasRenderingContext2D.prototype.fillText=function(t,...a){window.__txt.add(String(t)+'|'+this.fillStyle);return f.call(this,t,...a)};
 const d=CanvasRenderingContext2D.prototype.drawImage; CanvasRenderingContext2D.prototype.drawImage=function(im,...a){ if(im&&im.src&&a.length>=4){const k=im.src.split('/').pop(); const h=a.length===4?a[3]:a[7]; window.__img[k]=Math.max(window.__img[k]||0,h)} return d.call(this,im,...a)}; }"""
SPAWN=r"""(types) => { const e=window.__eng; e.creatures.length=0; let s=0.15; for(const t of types){ e.spawnCreature(t,1,s); s+=0.12; } e.setPaused(false); return e.creatures.map(c=>c.type); }"""
async def boss(b,world,level,typ,title,color):
    pg=await W.open_level(b,Wd,Ht,world=world,level=level,diff='Easy',extra_settings={"seenKillCapTip":True})
    await pg.evaluate(HOOK); sp=await pg.evaluate(SPAWN,[typ]); await pg.wait_for_timeout(2500)
    t=await pg.evaluate("()=>[...window.__txt]")
    hit=[x for x in t if x.split('|')[0] in ('THORNKING','IRON WARDEN','FROSTFANG WYRM','THORN KING')]
    ck(f"W{world}-L{level} {typ} title {title} in {color}", f"{title}|{color}" in hit, hit)
    await pg.screenshot(path=f"{OUT}/{typ}_{Wd}.png"); await pg.context.close()
async def heights(b,world,level,types,shot):
    pg=await W.open_level(b,Wd,Ht,world=world,level=level,diff='Easy',extra_settings={"seenKillCapTip":True})
    await pg.evaluate(HOOK); sp=await pg.evaluate(SPAWN,types); await pg.wait_for_timeout(2500)
    im=await pg.evaluate("()=>window.__img"); print(json.dumps({k:round(v) for k,v in im.items() if 'sprite_' in k}))
    await pg.screenshot(path=f"{OUT}/{shot}_{Wd}.png"); errs=pg._errs; await pg.context.close(); return im,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        await boss(b,1,5,'thornking','THORNKING','#fbbf24')
        await boss(b,2,5,'ironwarden','IRON WARDEN','#fb923c')
        await boss(b,3,6,'frostwyrm','FROSTFANG WYRM','#7dd3fc')
        im,e1=await heights(b,3,6,['frostwyrm','ironwarden','frostwitch','icegargoyle','stormhawk'],'keep')
        im2,e2=await heights(b,3,4,['miststalker','avalancheram','rimehound','shieldbearer'],'mist')
        print('console errors', [x for x in e1+e2 if x.startswith('404')])
        await b.close()
    print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
