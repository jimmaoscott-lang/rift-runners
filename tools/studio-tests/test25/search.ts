// Best build-only line search (Test 25). Archer/Ember alternating, no upgrades, no powers, Fluent, buys ASAP.
// Random placements then hill-climb on the best. PRICE scales all prices.
import { DEFENDERS } from './scratch/src/data/level1';
import { simulateBattle } from './scratch/src/balance/sim';
import { samplePlacementSpots, isLegalFreeSpot, PathSampler } from './scratch/src/balance/bot';
import { LEVELS, FORGE_CONFIG } from './scratch/src/data/level1';
const INC=Number(process.env.INCOME||1); for (const k of ['speak','real','rune','mega'] as const) (FORGE_CONFIG as any)[k]=Math.round((FORGE_CONFIG as any)[k]*INC);
const lvl=process.argv[2], diff=process.argv[3], prices=(process.argv[4]||'1:1').split(',').map(x=>x.split(':').map(Number)), N=Number(process.argv[5]||150), ROUNDS=Number(process.argv[6]||150);
const types=(process.env.TYPES||'archer,ember').split(',');
const UPG = process.env.UPG; // optional: 'all' gives every tower lv2+lv3 when affordable (for comparison)
const base:any = {}; for (const [k,d] of Object.entries(DEFENDERS) as any) base[k]={cost:d.cost,up:[...d.up],a:d.spec.a.cost,b:d.spec.b.cost};
const r5=(x:number)=>Math.round(x/5)*5;
const setPrice=([tm,um]:number[])=>{ for (const [k,d] of Object.entries(DEFENDERS) as any){const b=base[k]; d.cost=r5(b.cost*tm); d.up=[r5(b.up[0]*um),r5(b.up[1]*um)]; d.spec.a.cost=r5(b.a*um); d.spec.b.cost=r5(b.b*um);} };
const L:any = LEVELS[lvl]; const path=new (PathSampler as any)(L.pathUv); const river = L.riverUv.length>=2? new (PathSampler as any)(L.riverUv):null;
const spots:any[] = [];
for (let x=40;x<1600;x+=24) for (let y=40;y<900;y+=24) { const c:any=(isLegalFreeSpot as any)(L,path,river,x,y,'tower'); if(c.valid){ spots.push({u:c.x/1600,v:c.y/900,x:c.x,y:c.y,pathS:c.pathS,coverage:path.countCoveredSamples(c.x,c.y,7.5*26)}); } }
console.log('dense spots', spots.length);
let seed=11; const R=()=>{seed=(seed*1103515245+12345)%2147483648; return seed/2147483648;};
const ok=(used:number[], j:number)=> !used.includes(j) && used.every(u=>Math.hypot(spots[u].x-spots[j].x,spots[u].y-spots[j].y)>=48);
function run(idx:number[]){
  const plan=idx.map((j,k)=>({type:types[k%types.length],position:{u:spots[j].u,v:spots[j].v},buyBeforeWave:1,targetMode:'first',
     order:3*k, upgrades: UPG? [{level:2,buyBeforeWave:1,order:3*k+1},{level:3,buyBeforeWave:1,order:3*k+2}] : undefined}));
  let tot=0, wins=0, minA=99, losses:number[]=[];
  for (const s of [1,2,3]) { const r=simulateBattle({levelId:lvl as any,difficulty:diff as any,towerPlan:plan as any,readingAccuracy:1,seed:s,useHeroPowers:false,buyDuringWaves:true,preservePlanOrder:!!UPG} as any);
    const a=r.win? r.finalAnchor/r.maxAnchor : 0; tot+= (r.win?1:0)*1 + a; if(r.win)wins++; minA=Math.min(minA, r.win?r.finalAnchor:0); losses.push(r.win? r.maxAnchor-r.finalAnchor : -(r.wavesCleared+1)); }
  return {score:tot/3, wins, minA, losses};
}
function randPlan(){ const idx:number[]=[]; const pool=[...spots.keys()].sort(()=>R()-0.5);
  const bias=R(); // bias toward later trail sometimes
  if (bias<0.5) pool.sort((a,b)=> (spots[b].coverage+R()*20)-(spots[a].coverage+R()*20));
  for (const j of pool){ if(idx.length>=60)break; if(ok(idx,j)) idx.push(j);} return idx; }
for (const m of prices){
  setPrice(m); seed=11;
  let best:any=null; const all:number[]=[];
  for(let i=0;i<N;i++){ const p=randPlan(); const r=run(p); all.push(r.score); if(!best||r.score>best.r.score) best={p,r}; }
  for(let k=0;k<ROUNDS;k++){ const p=[...best.p]; const op=R();
    if(op<0.5){ const i=Math.floor(R()*Math.min(p.length,14)); const rest=p.filter((_,q)=>q!==i); for(let t=0;t<50;t++){const j=Math.floor(R()*spots.length); if(ok(rest,j)){p[i]=j;break;}} }
    else { const i=Math.floor(R()*Math.min(p.length,14)), j=Math.floor(R()*Math.min(p.length,14)); [p[i],p[j]]=[p[j],p[i]]; }
    const r=run(p); if(r.score>=best.r.score) best={p,r}; }
  all.sort((a,b)=>b-a); const anyWin=all.filter(x=>x>=1).length/all.length;
  console.log(`${lvl} ${diff} towers x${m[0]} upgrades x${m[1]}${UPG?' +upg':''}: random-plan win ${Math.round(100*anyWin)}% | best line: wins ${best.r.wins}/3, Anchor lost per seed ${JSON.stringify(best.r.losses)} (negative = died in that wave)`);
  if (process.env.DETAIL) { const plan=best.p.map((j:number,k:number)=>({type:types[k%types.length],position:{u:spots[j].u,v:spots[j].v},buyBeforeWave:1,targetMode:'first'}));
    const r=simulateBattle({levelId:lvl as any,difficulty:diff as any,towerPlan:plan as any,readingAccuracy:1,seed:1,useHeroPowers:false,buyDuringWaves:true} as any);
    for (const w of r.waves) console.log(`  w${w.wave}${w.isFinalWave?'F':''} lost ${w.anchorLost} kill+${w.crystalsFromKills} spent ${w.crystalsSpent} after ${w.crystalsAfter} built ${w.defendersBuilt}`);
    console.log('  leaked', JSON.stringify(r.leakedByType));
    require('fs').writeFileSync('/tmp/plan.json', JSON.stringify({lvl, diff, plan: plan.map((p:any)=>[p.type,p.position.u,p.position.v]), read: r.waves.map(w=>w.crystalsFromReading+w.crystalsFromLocks), locksWave: r.waves.findIndex(w=>w.locksReady)+1})); }
  if (process.env.SHOW) console.log(JSON.stringify(best.p.slice(0,16).map((j:number)=>[spots[j].u.toFixed(3),spots[j].v.toFixed(3),spots[j].pathS.toFixed(2)])));
}
if (process.env.DETAIL) { setPrice(prices[prices.length-1]); }
