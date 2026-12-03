import asyncio, json, sys
sys.path.insert(0,'/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    out={}
    for sp in ['a','b']:
      pg=await open_level(b,1366,768)
      out[sp]=await pg.evaluate(r"""(sp) => { const e=window.__eng; e.setPaused(true); e.tutorialFreeze=false; e.phase='wave'; e.spawnQueue=[]; e.creatures=[]; e.crystals=9999;
        const m=e.level.pathUv[12]; e.placeDefender({id:'q',kind:'tower',x:m[0]*1600,y:m[1]*900-70,s:0,def:null},'acid'); const d=e.defenders[e.defenders.length-1];
        const key='selectedDef'; e.selectedDef=d; 
        const c0=e.crystals; e.upgradeSelected(); e.upgradeSelected(); const lv=d.level; e.upgradeSelected(sp); 
        const cost=c0-e.crystals;
        // fire test vs a pack of 3 ground creatures
        const s=e.path.nearestPoint(m[0]*1600,m[1]*900).s; const cs=[];
        for (let i=0;i<3;i++){ e.spawnCreature('shieldbearer',1,s+i*0.004); const c=e.creatures[e.creatures.length-1]; c.speed=0; c.hp=c.maxHp=1e6; cs.push(c);}
        for(let i=0;i<240;i++){ cs.forEach(c=>c.s=c.s); e.stepSimulation(1/60);} 
        return {key, levelBeforeSpec:lv, spec:d.spec, spent:cost, hitPerCreature:cs.map(c=>+(1e6-c.hp).toFixed(1)), shred:cs.map(c=>+c.armorShredTimer.toFixed(1))}; }""", sp)
      out[sp]["errors"]=[x for x in pg._errs if 'Failed to load' not in x]
      await pg.context.close()
    print(json.dumps(out,indent=1))
asyncio.run(main())
