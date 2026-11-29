import { simulateBattle } from '../scratch/src/balance/sim';
const A:any[]=[['rail',0.371,0.429,'a'],['archer',0.624,0.618,'b'],['rail',0.535,0.372,'a'],['rail',0.313,0.290,'b'],['archer',0.733,0.668,'b'],['rail',0.173,0.403,'a'],['gravity',0.453,0.309,'a'],['rail',0.624,0.385,'a'],['gravity',0.641,0.221,null],['tesla',0.696,0.661,null]];
const plan=A.map(([t,u,v,sp])=>({type:t,position:{u,v},buyBeforeWave:1,targetMode:t==='rail'?'strong':'first',upgrades:(t==='gravity'&&!sp)?undefined:[{level:2,buyBeforeWave:1},{level:3,buyBeforeWave:1},...(sp?[{spec:sp,buyBeforeWave:1}]:[])]}));
for (const hp of [false,true]) for (const seed of [1,2,3]) { const r=simulateBattle({levelId:'w3-l2' as any,difficulty:'expert',towerPlan:plan,readingAccuracy:1,seed,overrideStartCrystals:20000,useHeroPowers:hp} as any);
 console.log(`powers ${hp} seed ${seed} ${r.outcome} anchor ${r.finalAnchor} | `+r.waves.map(w=>`w${w.wave}${w.isFinalWave?'F':''}:-${w.anchorLost}`).join(' ')); }
