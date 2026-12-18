import asyncio, sys
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
Wd,Ht=int(sys.argv[1]),int(sys.argv[2])
R=[]
def ck(n,ok,d=""): R.append(ok); print(("PASS " if ok else "FAIL ")+n+("  "+str(d)[:300] if d else ""),flush=True)
PLACE = """(a) => { const e = window.__eng; const [type, s] = a; const t = e.paths[0].pointAt(s); let best = null;
  for (let r = 50; r < 320 && !best; r += 8) for (let g = 0; g < 6.3 && !best; g += 0.25) { const x = t.x + r * Math.cos(g), y = t.y + r * Math.sin(g); if (e.evaluateFreePlacement(x, y, type).valid) best = { x, y }; }
  if (!best) return null; const q = { id: 'q' + Math.random(), kind: 'tower', x: best.x, y: best.y, s: 0, def: null }; e.pads.push(q); e.placeDefender(q, type); const d = e.defenders[e.defenders.length - 1]; window.__d = d; return d ? {type:d.type} : null; }"""
SHOT = """(a) => { const [spec, n] = a; const e = window.__eng; e.defenders=[]; e.creatures=[]; e.spawnQueue=[]; e.projectiles=[]; e.phase='wave'; e.crystals=99999;
  return null; }"""
async def run(pg, spec, n, level):
    await pg.evaluate("()=>{const e=window.__eng; e.defenders=[];e.creatures=[];e.spawnQueue=[];e.projectiles=[];e.phase='wave';e.crystals=99999;}")
    await pg.evaluate(PLACE,['rocket',0.45])
    await pg.evaluate("([spec,n,lv])=>{const e=window.__eng; const d=window.__d; d.spec=spec; d.level=lv; d.cd=0; for(let i=0;i<n;i++){e.spawnCreature('hoverbot',1,0.43+i*0.02,0,false,0);} e.creatures.forEach(c=>{c.speed=0;c.maxHp=c.hp=100000;});}",[spec,n,level])
    seen=await pg.evaluate("""()=>new Promise(res=>{const e=window.__eng; const got=[]; const t0=performance.now(); const tick=()=>{ for(const p of e.projectiles) if(p.kind==='rocket'&&!got.includes(p)) got.push(p); if(performance.now()-t0<700) requestAnimationFrame(tick); else res({n:got.length, targets:new Set(got.map(p=>p.target&&p.target.id)).size, distinctObjs:new Set(got.map(p=>p.target)).size}); }; requestAnimationFrame(tick); })""")
    return seen
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await W.open_level(b,Wd,Ht,world=6,level=1,diff='Normal')
        # first volley only: cd resets to 1/0.6 s so 700 ms catches one volley
        r=await run(pg,'a',5,3); ck("Swarm Rockets, 5 creatures: first volley is 3 rockets at 3 different creatures", r['n']==3 and r['distinctObjs']==3, r)
        r=await run(pg,'a',2,3); ck("Swarm Rockets, 2 creatures: 2 rockets at 2 different creatures", r['n']==2 and r['distinctObjs']==2, r)
        r=await run(pg,'a',1,3); ck("Swarm Rockets, 1 creature: 1 rocket", r['n']==1, r)
        r=await run(pg,None,5,3); ck("plain Rocket Launcher level 3: 1 rocket", r['n']==1, r)
        r=await run(pg,'b',5,3); ck("Bunker Buster: 1 rocket", r['n']==1, r)
        errs=[x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
        ck("console clean", not errs, errs[:2])
        print(sum(R),'of',len(R),'passed'); await b.close()
asyncio.run(main())
