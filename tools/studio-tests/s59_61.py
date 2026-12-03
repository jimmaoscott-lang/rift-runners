"""S-59 to S-61 checks. Screens of W3-L2, W3-L1, W1-L1 at two sizes; Wave 1 and 2 spawn order on W3-L2."""
import asyncio, json, sys
sys.path.insert(0,'/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    for W,H in [(1366,768),(1093,614)]:
      for wd,lv in [(3,2),(3,1),(1,1)]:
        pg=await open_level(b,W,H,world=wd,level=lv)
        await pg.wait_for_timeout(1500)
        tag=f"w{wd}l{lv}_{W}"
        info=await pg.evaluate("()=>{const e=window.__eng;return [e.level.id,e.riftPos.x,e.riftPos.y,e.riftPos.y-62<130]}")
        await pg.screenshot(path=f"shots/{tag}.png")
        print(tag,info,await btns(pg))
        if lv==2:
          lo=pg.get_by_role("button",name="Loadout",exact=False)
          await lo.first.click(); await pg.wait_for_timeout(500)
          for k in range(8):
            if await pg.locator("button",has_text="Acid Sprayer").filter(has_text="Select").count(): break
            await pg.locator("button").filter(has_text="Select").first.click(); await pg.wait_for_timeout(300)
            await lo.first.click(); await pg.wait_for_timeout(400)
          await pg.screenshot(path=f"shots/{tag}_loadout.png")
          await pg.get_by_role("button",name="Close",exact=True).first.click(); await pg.wait_for_timeout(300)
          print("imgs w/o src or broken:",await pg.evaluate("()=>[...document.images].filter(i=>i.offsetParent&&!i.naturalWidth).length"))
          if W==1366:
            for n in (0,1):
              r=await pg.evaluate("""(n)=>{const e=window.__eng;e.setPaused(true);e.tutorialFreeze=false;e.creatures=[];e.defenders=[];e.spawnQueue=[];e.wave=n;e.phase='build';
                 e.startNextWave();const q=e.spawnQueue.map(s=>[s.type,s.at??s.time??s.t]);const seen=[];e.anchor=999;
                 for(let i=0;i<60*40;i++){e.stepSimulation(1/60);for(const c of e.creatures)if(!c.__s){c.__s=1;seen.push([c.type??c.def?.id,+(i/60).toFixed(1)])}}
                 return {wave:e.wave,seen:seen.filter(s=>['cragtroll','shellback'].includes(s[0])),total:seen.length}}""",n)
              print("wave",n+1,r)
        print([x for x in pg._errs if 'Failed to load' not in x])
        await pg.context.close()
asyncio.run(main())
