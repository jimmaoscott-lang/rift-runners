"""S-56/57/58 engine checks on W3-L2. Usage: python3 -I s56_58_engine.py W H TAG [reduced]"""
import asyncio, json, sys
sys.path.insert(0,'/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
W,H,TAG=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; RED=len(sys.argv)>4
SETUP = r"""() => { const e=window.__eng; e.setPaused(true); e.tutorialFreeze=false; e.phase='wave'; e.spawnQueue=[]; e.creatures=[]; e.projectiles=[]; e.crystals=99999; return true; }"""
GRID = r"""() => { const e=window.__eng; const out=[]; for(let v=0.02; v<0.99; v+=0.02) for(let u=0.01; u<0.99; u+=0.015){ const r=e.evaluateFreePlacement(u*1600,v*900,'archer'); out.push([u,v,r.valid?1:0,r.reason||'']); } return out; }"""
TRAIL = r"""() => { const e=window.__eng; const pts=e.level.pathUv; const out=[]; for(let i=0;i<pts.length-1;i++) for(let t=0;t<1;t+=0.25){ const u=pts[i][0]+(pts[i+1][0]-pts[i][0])*t, v=pts[i][1]+(pts[i+1][1]-pts[i][1])*t; const r=e.evaluateFreePlacement(u*1600,v*900,'spike'); out.push([+u.toFixed(3),+v.toFixed(3),r.valid?1:0,r.reason||'']); } return out; }"""
MECH = r"""() => { const e=window.__eng; const R={};
  const spawn=(t)=>{ const n=e.creatures.length; e.spawnCreature(t,1,0.5); return e.creatures[e.creatures.length-1]; };
  const hit=(cr,d,o)=>{ const h=cr.hp; e.damageCreature(cr,d,o); return +(h-cr.hp).toFixed(2); };
  // armor and shred
  for (const t of ['shieldbearer','shellback','cragtroll']) {
    e.creatures=[]; const c=spawn(t); c.hp=c.maxHp=1e6;
    const r={maxHpReal: null};
    r.archer20=hit(c,20,{damageType:'arrow'}); r.ember20=hit(c,20,{damageType:'fire'}); r.tesla20=hit(c,20,{damageType:'electric'}); r.rail20=hit(c,20,{damageType:'rail',armorPierce:true});
    c.burnTimer=0;
    r.acid6=hit(c,6,{damageType:'acid',armorShred:2.5,corrode:2.5}); r.shred=c.armorShredTimer; r.corrode=c.corrodeTimer;
    r.archer20_shred=hit(c,20,{damageType:'arrow'}); r.ember20_shred=hit(c,20,{damageType:'fire'});
    R[t]=r; }
  // real HP on this level (Normal)
  e.creatures=[]; R.hp={}; for (const t of ['cragtroll','shellback','shieldbearer']) { R.hp[t]=+spawn(t).maxHp.toFixed(1); }
  // regen: troll at 50%, 1 s steps
  e.creatures=[]; const tr=spawn('cragtroll'); tr.speed=0; const m=tr.maxHp; tr.hp=m*0.5; const reg=[];
  const run=(sec)=>{ for(let i=0;i<sec*60;i++){ tr.s=0.5; e.stepSimulation(1/60);} };
  run(1); reg.push(['1s free', +(tr.hp/m).toFixed(3)]);
  e.damageCreature(tr,1,{damageType:'fire'}); const a=tr.hp; run(1.9); reg.push(['1.9s after fire hit', +((tr.hp-a)/m).toFixed(4)]); run(0.5); reg.push(['2.4s after fire', +(tr.hp/m).toFixed(3)]);
  e.damageCreature(tr,1,{damageType:'acid',corrode:2.5,armorShred:2.5}); const b=tr.hp; run(2.4); reg.push(['2.4s after acid', +((tr.hp-b)/m).toFixed(4)]); run(0.5); reg.push(['2.9s after acid', +(tr.hp/m).toFixed(3)]);
  tr.hp=m-1; run(1); reg.push(['cap at max', tr.hp<=m]);
  R.regen=reg;
  // acid sprayer vs fliers and ground
  e.creatures=[]; e.projectiles=[]; e.defenders=[];
  const pts=e.level.pathUv; const mid=pts[12]; const pad={id:'t1',kind:'tower',x:mid[0]*1600+0,y:mid[1]*900-70,s:0,def:null};
  e.placeDefender(pad,'acid'); const d=e.defenders[e.defenders.length-1];
  const sh=spawn('shrieker'); sh.s=e.path.nearestPoint(mid[0]*1600,mid[1]*900).s; sh.speed=0; sh.hp=sh.maxHp=1e6;
  let acidProj=0; for(let i=0;i<180;i++){ e.stepSimulation(1/60); acidProj+=e.projectiles.filter(p=>p.kind==='acid').length; }
  R.flierOnly={projectileFrames:acidProj, flierHpLost: 1e6-sh.hp};
  const gr=spawn('shieldbearer'); gr.s=sh.s; gr.speed=0; gr.hp=gr.maxHp=1e6; let shots=0, tint=0;
  for(let i=0;i<180;i++){ const n=e.projectiles.filter(p=>p.kind==='acid').length; e.stepSimulation(1/60); if(gr.corrodeTimer>0) tint++; }
  R.withGround={groundHpLost:+(1e6-gr.hp).toFixed(1), flierHpLost:+(1e6-sh.hp).toFixed(1), framesCorroded:tint, shred:+gr.armorShredTimer.toFixed(2)};
  // specialties
  for (const sp of ['a','b']) { e.crystals=99999; d.level=3; d.spec=null; try { e.selectedDefId=d.id; } catch(_){} 
    R['spec_'+sp+'_cost']=(window.__RR_DEF||null); }
  e.creatures=[]; e.projectiles=[];
  return R; }"""
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await open_level(b,W,H,reduced=RED)
    lid=await pg.evaluate("()=>window.__eng.level.id"); assert lid=='w3-l2', lid
    await pg.evaluate(SETUP)
    out={"size":f"{W}x{H}"}
    grid=await pg.evaluate(GRID); trail=await pg.evaluate(TRAIL)
    out["trail_invalid"]=[t for t in trail if not t[2]]
    out["trail_points"]=len(trail)
    img=Image.open('/home/claude/rift-runners-studio/src/assets/images/map_w3_l2_stonewatch_pass_1796265861378.jpg').convert('RGB'); d=ImageDraw.Draw(img); IW,IH=img.size
    for u,v,ok,_ in grid: d.ellipse([u*IW-3,v*IH-3,u*IW+3,v*IH+3],fill=(0,220,0) if ok else (230,0,0))
    for u,v,ok,_ in trail: d.rectangle([u*IW-5,v*IH-5,u*IW+5,v*IH+5],fill=(0,200,255) if ok else (255,0,255))
    img.save(f'shots/s56_place_{TAG}.png')
    reasons={}
    for u,v,ok,r in grid:
      if not ok: reasons[r]=reasons.get(r,0)+1
    out["grid_valid_share"]=round(sum(g[2] for g in grid)/len(grid),3); out["blocked_reasons"]=reasons
    out["mech"]=await pg.evaluate(MECH)
    # spawn walk: one creature from rift to anchor, sample positions
    walk=await pg.evaluate(r"""() => { const e=window.__eng; e.creatures=[]; e.defenders=[]; e.spawnCreature('brute',1,0); const c=e.creatures[0]; c.hp=c.maxHp=1e9; const tr=[]; for(let i=0;i<60*120 && c.alive && e.creatures.includes(c);i++){ e.stepSimulation(1/60); if(i%30==0) tr.push([+(c.x/1600).toFixed(3),+(c.y/900).toFixed(3)]); } return tr; }""")
    img=Image.open(f'shots/s56_place_{TAG}.png'); d=ImageDraw.Draw(img)
    for u,v in walk: d.ellipse([u*IW-4,v*IH-4,u*IW+4,v*IH+4],fill=(255,255,0))
    img.save(f'shots/s56_place_{TAG}.png'); out["walk_samples"]=len(walk)
    # screenshot with troll + shellback + acid placed, unpaused, for the look
    await pg.evaluate(r"""() => { const e=window.__eng; e.creatures=[]; e.projectiles=[]; e.defenders=[]; const p=e.level.pathUv;
      for (const [t,s] of [['cragtroll',0.45],['shellback',0.5],['shieldbearer',0.55]]) { e.spawnCreature(t,1,s); const c=e.creatures[e.creatures.length-1]; c.hp=c.maxHp*0.6; c.speedMult=0; }
      const q=e.path.pointAt? null:null; const m=p[13]; e.placeDefender({id:'z1',kind:'tower',x:m[0]*1600,y:m[1]*900+80,s:0,def:null},'acid'); e.setPaused(false); }""")
    await pg.wait_for_timeout(2500)
    await pg.screenshot(path=f'shots/s57_look_{TAG}.png')
    out["errors"]=[x for x in pg._errs if 'Failed to load resource' not in x]
    print(json.dumps(out,indent=1))
    await b.close()
asyncio.run(main())
