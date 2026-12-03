import asyncio, json, sys
sys.path.insert(0,'/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
async def run(b, red):
  pg=await open_level(b,1093,614,reduced=red)
  r=await pg.evaluate(r"""() => new Promise(res => { const e=window.__eng; e.tutorialFreeze=false; e.phase='wave'; e.spawnQueue=[]; e.creatures=[]; e.defenders=[];
    e.spawnCreature('cragtroll',1,0.45); const c=e.creatures[0]; c.hp=c.maxHp*0.3; c.speed=0;
    let plus=0, drip=0; const t0=performance.now();
    const id=setInterval(()=>{ c.s=0.45; plus=Math.max(plus,e.particles.filter(p=>p.kind==='plus').length); if(performance.now()-t0>1500){ clearInterval(id); res({calm:e.isCalmMotion(), maxPlus:plus, hpShare:+(c.hp/c.maxHp).toFixed(2)}); } },50); })""")
  await pg.screenshot(path=f"shots/s58_small_{'calm' if red else 'full'}.png")
  r["errors"]=[x for x in pg._errs if 'Failed to load resource' not in x]
  return r
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    print(json.dumps({"full":await run(b,False),"calm":await run(b,True)},indent=1))
asyncio.run(main())
