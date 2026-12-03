"""S-69, S-70, S-71 checks on W3-L3 Skyreach Bridge. Usage: python3 -I s69_71.py W H TAG
Placement grid and trail snap on the new map, a creature walk, Fire Foam (fliers, maxHits, foamTimer,
lingering slow, Wildfire burn vs Crag Troll regen, Mega Splatter), frostproof Rime Hound (Frost ring,
Glacier freeze, Time Freeze, Spike Pit, foam), Spire Wyvern untouched by ground-only defenders."""
import asyncio, json, sys
sys.path.insert(0, '/home/claude/rift-runners/tools/studio-tests')
from w3l2_open import *
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
W, H, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
MAP = '/home/claude/rift-runners-studio/src/assets/images/map_w3_l3_skyreach_bridge_1796326740614.jpg'
SETUP = r"""() => { const e=window.__eng; e.setPaused(true); e.tutorialFreeze=false; e.phase='wave'; e.spawnQueue=[]; e.creatures=[]; e.projectiles=[]; e.defenders=[]; e.crystals=99999; return e.level.id; }"""
GRID = r"""() => { const e=window.__eng; const out=[]; for(let v=0.02; v<0.99; v+=0.02) for(let u=0.01; u<0.99; u+=0.015){ const r=e.evaluateFreePlacement(u*1600,v*900,'archer'); out.push([u,v,r.valid?1:0,r.reason||'']); } return out; }"""
TRAIL = r"""() => { const e=window.__eng; const pts=e.level.pathUv; const out=[]; for(let i=0;i<pts.length-1;i++) for(let t=0;t<1;t+=0.25){ const u=pts[i][0]+(pts[i+1][0]-pts[i][0])*t, v=pts[i][1]+(pts[i+1][1]-pts[i][1])*t; const r=e.evaluateFreePlacement(u*1600,v*900,'spike'); out.push([+u.toFixed(3),+v.toFixed(3),r.valid?1:0,r.reason||'']); } return out; }"""
MECH = r"""() => { const e=window.__eng; const R={};
  const step=(sec)=>{ for(let i=0;i<Math.round(sec*60);i++) e.stepSimulation(1/60); };
  const reset=()=>{ e.creatures=[]; e.projectiles=[]; e.defenders=[]; e.floatingTexts=[]; e.freezeTimer=0; e.frostproofShown=false; };
  const spawnAt=(t,f)=>{ e.spawnCreature(t,1,f); const c=e.creatures[e.creatures.length-1]; c.speed=0; c.hp=c.maxHp=1e6; return c; };
  const posAt=(f)=>{ const c=spawnAt('brute',f); const p={x:c.x,y:c.y}; e.creatures.pop(); return p; };
  const tower=(type,f,dy,level,spec)=>{ const p=posAt(f); e.placeDefender({id:'t'+Math.random(),kind:'tower',x:p.x,y:p.y+dy,s:0,def:null},type); const d=e.defenders[e.defenders.length-1]; d.level=level||1; d.spec=spec||null; d.cd=0; return d; };
  const trailDef=(type,f)=>{ const p=posAt(f); e.placeDefender({id:'r'+Math.random(),kind:'trail',x:p.x,y:p.y,s:f,def:null},type); const d=e.defenders[e.defenders.length-1]; return d && (d.type===type) ? d : null; };
  const F=0.55;
  // 1. Foam never shoots fliers
  reset(); tower('foam',F,-90); const sh=spawnAt('shrieker',F); const wy=spawnAt('wyvern',F);
  let shots=0; for(let i=0;i<240;i++){ e.stepSimulation(1/60); shots+=e.projectiles.filter(p=>p.kind==='foam').length>0?1:0; }
  R.foam_vs_fliers={frames_with_foam_projectile:shots, shrieker_hp_lost:1e6-shrieker_hp(sh), wyvern_hp_lost:1e6-wy.hp, wyvern_foam:wy.foamTimer};
  function shrieker_hp(c){return c.hp;}
  // 2. maxHits (Level 1 = 3) and foamTimer with and without slowResist
  reset(); const d1=tower('foam',F,-90); const pack=[]; for(let k=0;k<6;k++) pack.push(spawnAt('brute',F)); const shb=spawnAt('shellback',F);
  let first=-1; for(let i=0;i<180;i++){ e.stepSimulation(1/60); const n=e.creatures.filter(c=>c.foamTimer>0).length; if(n>0 && first<0){ first=i; R.foamed_after_first_glob=n; R.timers=e.creatures.filter(c=>c.foamTimer>0).map(c=>[c.type,+c.foamTimer.toFixed(2),+c.slowMult.toFixed(3)]); break; } }
  // 3. lingering slow after leaving range: remove tower, watch one brute
  reset(); const d3=tower('foam',F,-90); const b=spawnAt('brute',F); for(let i=0;i<120 && b.foamTimer<=0;i++) e.stepSimulation(1/60);
  const t0=b.foamTimer; e.defenders=[]; const linger=[]; for(const s of [0.5,1.0,1.5,2.0,2.6]){ step(s - (linger.length? [0.5,1.0,1.5,2.0,2.6][linger.length-1]:0)); linger.push([s,+b.foamTimer.toFixed(2),+b.slowMult.toFixed(3)]); }
  R.linger={foamTimer_at_hit:+t0.toFixed(2), after:linger};
  // 4. Wildfire vs Crag Troll regen
  reset(); const tr=spawnAt('cragtroll',F); tr.hp=tr.maxHp=1000; tr.hp=500; step(1); const healFree=tr.hp-500;
  const dW=tower('foam',F,-90,3,'a'); let foamedAt=-1; const hpLog=[]; for(let i=0;i<360;i++){ e.stepSimulation(1/60); if(foamedAt<0 && tr.foamTimer>0) foamedAt=i; if(i%60==59) hpLog.push([+(tr.hp).toFixed(1), +tr.burnTimer.toFixed(2), +tr.foamTimer.toFixed(2), tr.foamBurnDps]); }
  R.wildfire={heal_1s_without_fire:+healFree.toFixed(1), per_second:hpLog};
  // troll heals only after foam and burn end: remove tower, track
  e.defenders=[]; const h0=tr.hp; step(2.0); const h2=tr.hp; step(3.0); R.wildfire.after_tower_removed={hp0:+h0.toFixed(1), at2s:+h2.toFixed(1), at5s:+tr.hp.toFixed(1)};
  // 5. Mega Splatter vs 15 brutes
  reset(); tower('foam',F,-90,3,'b'); for(let k=0;k<15;k++) spawnAt('brute',F); for(let i=0;i<200;i++){ e.stepSimulation(1/60); const n=e.creatures.filter(c=>c.foamTimer>0).length; if(n>0){ R.mega_splatter_first_glob=n; break; } }
  // 6. Frostproof: Frost ring
  reset(); tower('frost',F,-70,3,null); const hd=spawnAt('rimehound',F); const br=spawnAt('brute',F); step(1.0);
  R.frost_ring={hound_slowMult:+hd.slowMult.toFixed(3), hound_slowTimer:+hd.slowTimer.toFixed(2), brute_slowMult:+br.slowMult.toFixed(3), frostproof_texts:e.floatingTexts.filter(t=>t.text==='Frostproof!').length};
  step(3.0); R.frost_ring.frostproof_texts_after_4s=e.floatingTexts.filter(t=>t.text==='Frostproof!').length;
  // Glacier freeze
  reset(); const g=tower('frost',F,-70,3,'a'); g.freezeCd=0; const hd2=spawnAt('rimehound',F); const br2=spawnAt('brute',F); let hf=0,bf=0; for(let i=0;i<120;i++){ e.stepSimulation(1/60); if(hd2.freezeTimer>0) hf++; if(br2.freezeTimer>0) bf++; }
  R.glacier={hound_frozen_frames:hf, brute_frozen_frames:bf, hound_slowMult:+hd2.slowMult.toFixed(3)};
  // Blizzard damage still hurts
  reset(); tower('frost',F,-70,3,'b'); const hd3=spawnAt('rimehound',F); step(2.0); R.blizzard={hound_hp_lost:+(1e6-hd3.hp).toFixed(1), hound_slowMult:+hd3.slowMult.toFixed(3)};
  // Time Freeze
  reset(); const hd4=spawnAt('rimehound',F); const br4=spawnAt('brute',F); e.powers.freeze=999; e.castHeroPower('freeze'); step(0.2);
  R.time_freeze={hound_freezeTimer:+hd4.freezeTimer.toFixed(2), brute_freezeTimer:+br4.freezeTimer.toFixed(2), global:+e.freezeTimer.toFixed(2)};
  e.freezeTimer=0;
  // Spike Pit slow on hound
  reset(); const sp=trailDef('spike',F); const hd5=spawnAt('rimehound',F); step(0.6); R.spike_on_hound={slowMult:+hd5.slowMult.toFixed(3), hp_lost:+(1e6-hd5.hp).toFixed(1), spike_valid: !!sp};
  // Foam on hound
  reset(); tower('foam',F,-90); const hd6=spawnAt('rimehound',F); for(let i=0;i<180 && hd6.foamTimer<=0;i++) e.stepSimulation(1/60); R.foam_on_hound={foamTimer:+hd6.foamTimer.toFixed(2), slowMult:+hd6.slowMult.toFixed(3)};
  // 7. Wyvern: ground-only defenders never touch it; archer does
  const W={};
  for (const t of ['foam','acid']) { reset(); tower(t,F,-90,3,null); const w=spawnAt('wyvern',F); step(4); W[t]=+(1e6-w.hp).toFixed(1); }
  for (const t of ['spike','golem']) { reset(); trailDef(t,F); const w=spawnAt('wyvern',F); step(4); W[t]=+(1e6-w.hp).toFixed(1); }
  for (const t of ['archer','tesla','rail']) { reset(); tower(t,F,-90,1,null); const w=spawnAt('wyvern',F); step(4); W[t]=+(1e6-w.hp).toFixed(1); }
  R.wyvern_hp_lost_4s=W;
  // armor check: 20 arrow damage
  reset(); const w2=spawnAt('wyvern',F); const hb=w2.hp; e.damageCreature(w2,20,{damageType:'arrow'}); R.wyvern_arrow20=+(hb-w2.hp).toFixed(2);
  // real stats on this level
  reset(); R.hp_normal={}; for(const t of ['rimehound','wyvern']){ e.spawnCreature(t,1,0.5); const c=e.creatures[e.creatures.length-1]; R.hp_normal[t]=[+c.maxHp.toFixed(1), c.speed]; }
  reset(); return R; }"""
WALK = r"""(t) => { const e=window.__eng; e.creatures=[]; e.defenders=[]; e.spawnCreature(t,1,0); const c=e.creatures[0]; c.hp=c.maxHp=1e9; const tr=[]; let i=0; for(;i<60*200 && c.alive && e.creatures.includes(c);i++){ e.stepSimulation(1/60); if(i%20==0) tr.push([+(c.x/1600).toFixed(3),+(c.y/900).toFixed(3)]); } return {pts:tr, seconds:+(i/60).toFixed(1)}; }"""
async def main():
  async with async_playwright() as pw:
    b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = await open_level(b, W, H, world=3, level=3)
    lid = await pg.evaluate(SETUP); assert lid == 'w3-l3', lid
    out = {"size": f"{W}x{H}"}
    grid = await pg.evaluate(GRID); trail = await pg.evaluate(TRAIL)
    out["trail_invalid"] = [t for t in trail if not t[2]]; out["trail_points"] = len(trail)
    img = Image.open(MAP).convert('RGB'); d = ImageDraw.Draw(img); IW, IH = img.size
    for u, v, ok, _ in grid: d.ellipse([u*IW-3, v*IH-3, u*IW+3, v*IH+3], fill=(0, 220, 0) if ok else (230, 0, 0))
    for u, v, ok, _ in trail: d.rectangle([u*IW-5, v*IH-5, u*IW+5, v*IH+5], fill=(0, 200, 255) if ok else (255, 0, 255))
    reasons = {}
    for u, v, ok, r in grid:
      if not ok: reasons[r] = reasons.get(r, 0) + 1
    out["grid_valid_share"] = round(sum(g[2] for g in grid)/len(grid), 3); out["blocked_reasons"] = reasons
    walks = {}
    for t, col in [('brute', (255, 255, 0)), ('rimehound', (0, 255, 255)), ('wyvern', (255, 0, 255))]:
      wk = await pg.evaluate(WALK, t); walks[t] = wk["seconds"]
      for u, v in wk["pts"]: d.ellipse([u*IW-4, v*IH-4, u*IW+4, v*IH+4], fill=col)
    img.save(f'/home/claude/tests/shots/s69_place_{TAG}.png'); out["walk_seconds"] = walks
    await pg.evaluate(SETUP)
    out["mech"] = await pg.evaluate(MECH)
    # live look: hounds, wyvern, foam towers
    await pg.evaluate(r"""() => { const e=window.__eng; e.creatures=[]; e.projectiles=[]; e.defenders=[]; e.crystals=99999;
      const posAt=(f)=>{ e.spawnCreature('brute',1,f); const c=e.creatures.pop(); return {x:c.x,y:c.y}; };
      for (const [f,dy,l,s] of [[0.42,-90,1,null],[0.6,90,3,'a'],[0.75,-90,3,'b']]) { const p=posAt(f); e.placeDefender({id:'L'+f,kind:'tower',x:p.x,y:p.y+dy,s:0,def:null},'foam'); const d=e.defenders[e.defenders.length-1]; d.level=l; d.spec=s; }
      const p=posAt(0.5); e.placeDefender({id:'Lf',kind:'tower',x:p.x,y:p.y-90,s:0,def:null},'frost');
      for (let k=0;k<5;k++) e.spawnCreature('rimehound',1,0.36+k*0.03); e.spawnCreature('wyvern',1,0.5); e.spawnCreature('cragtroll',1,0.6); e.spawnCreature('brute',1,0.72);
      e.setPaused(false); }""")
    await pg.wait_for_timeout(2600)
    await pg.screenshot(path=f'/home/claude/tests/shots/s70_look_{TAG}.png')
    out["errors"] = [x for x in pg._errs if 'Failed to load resource' not in x and 'fonts.g' not in x]
    print(json.dumps(out, indent=1))
    await b.close()
asyncio.run(main())
