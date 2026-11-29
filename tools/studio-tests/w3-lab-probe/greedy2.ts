// Mr. Scott's method in the Lab: 4 Rails + Snare first, then buy in order as soon as affordable (mid-wave too), Fluent each wave.
import { simulateBattle } from '../scratch/src/balance/sim';
import { samplePlacementSpots } from '../scratch/src/balance/bot';
const lvl=(process.argv[2]||'w3-l2') as any, diff=(process.argv[3]||'expert') as any, N=Number(process.argv[4]||400), acc=Number(process.argv[5]||1);
const spots = samplePlacementSpots(lvl, 60);
const towers = spots.filter(s=>s.kind==='tower').sort((a,b)=>b.coverage-a.coverage);
const trails = spots.filter(s=>s.kind==='trail' && s.pathS>0.5).sort((a,b)=>b.coverage-a.coverage);
let seed=99; const R=()=>{seed=(seed*1103515245+12345)%2147483648; return seed/2147483648;};
const pickSpot=(pool:any[], used:any[], top:number)=>{ for(let k=0;k<40;k++){const c=pool[Math.floor(R()*Math.min(pool.length,top))]; if(!used.includes(c)&&used.every(u=>Math.hypot(u.x-c.x,u.y-c.y)>=50)) return c;} return null; };
let wins=0, best:any=null; const hist:Record<string,number>={};
for (let i=0;i<N;i++){
  const used:any[]=[]; const plan:any[]=[]; const top=10+Math.floor(R()*16);
  const add=(type:string,w:number,spec:'a'|'b'|null, upW:number|null)=>{ const sp=pickSpot(type==='gravity'?trails:towers,used,type==='gravity'?8:top); if(!sp)return; used.push(sp);
    const ups:any[]=[]; if(upW!==null){ups.push({level:2,buyBeforeWave:upW},{level:3,buyBeforeWave:upW}); if(spec)ups.push({spec,buyBeforeWave:upW});}
    plan.push({type,position:{u:sp.u,v:sp.v},buyBeforeWave:w,upgrades:ups.length?ups:undefined,targetMode:type==='rail'?(R()<0.5?'strong':'first'):'first'}); };
  const rs = R()<0.5?'a':'b';
  if (process.env.OPEN==='scott17') {
    // Mr. Scott's photo opening: one Rail fully upgraded to Piercing Rail (strong), one Archer upgraded as soon as money comes in
    add('rail',1,'a',1); plan[plan.length-1].targetMode='strong';
    add('archer',1,'a',2);
    add('gravity',2,R()<0.5?'a':null,R()<0.5?2:null);
  } else {
    for (let k=0;k<4;k++) add('rail',1,rs,2);
    add('gravity',1,R()<0.5?'a':null,R()<0.5?2:null);
  }
  const extra = ['archer','archer','tesla','rail','rail','archer','rail'].sort(()=>R()-0.5);
  for (const t of extra) add(t,2,t==='archer'?(R()<0.5?'a':'b'):t==='tesla'?'a':rs,2);
  const r=simulateBattle({levelId:lvl,difficulty:diff,towerPlan:plan,readingAccuracy:acc,seed:1+i%5} as any);
  const k=r.win?'win':'died wave '+(r.wavesCleared+1); hist[k]=(hist[k]||0)+1; if(r.win)wins++;
  const sc=(r.win?1e6:0)+r.finalAnchor*1000+r.wavesCleared*10; if(!best||sc>best.sc) best={sc,r,plan};
}
console.log(lvl,diff,'acc',acc,'tries',N,'wins',wins,JSON.stringify(hist));
const r=best.r; console.log('best',r.outcome,'anchor',r.finalAnchor,'crystals left',r.finalCrystals,'powers',r.powersUsed);
for (const w of r.waves) console.log(`  w${w.wave}${w.isFinalWave?'F':''} lost ${w.anchorLost} left ${w.anchorAfter} kill+${w.crystalsFromKills} after ${w.crystalsAfter}`);
console.log(JSON.stringify(best.plan.map((p:any)=>[p.type,p.position.u.toFixed(3),p.position.v.toFixed(3),p.buyBeforeWave,p.upgrades?.map((u:any)=>u.spec||u.level).join('')])));
