import { simulateBattle } from '../scratch/src/balance/sim';
const P=(u:number,v:number)=>({u,v});
const up=(w2:number,w3:number,sp?:'a'|'b',ws?:number)=>{const a:any[]=[{level:2,buyBeforeWave:w2},{level:3,buyBeforeWave:w3}]; if(sp)a.push({spec:sp,buyBeforeWave:ws??w3}); return a;};
// Mr. Scott's W3-L2 Expert win, Nov 29 (14 screenshots). buyBeforeWave = wave whose start it was ready for.
const plan:any[]=[
 {type:'rail',position:P(0.371,0.429),buyBeforeWave:1,upgrades:up(1,1,'a',1),targetMode:'strong'},
 {type:'archer',position:P(0.624,0.618),buyBeforeWave:1,upgrades:up(2,2,'b',3)},
 {type:'rail',position:P(0.535,0.372),buyBeforeWave:Number(process.env.R2W||2),upgrades:up(Number(process.env.R2W||2),3,'a',3),targetMode:'strong'},
 {type:'rail',position:P(0.313,0.290),buyBeforeWave:4,upgrades:up(4,4,'b',4),targetMode:'strong'},
 {type:'archer',position:P(0.733,0.668),buyBeforeWave:4,upgrades:up(5,5,'b',5)},
 {type:'rail',position:P(0.173,0.403),buyBeforeWave:5,upgrades:up(5,5,'a',6),targetMode:'strong'},
 {type:'gravity',position:P(0.453,0.309),buyBeforeWave:5,upgrades:up(6,6,'a',6)},
 {type:'rail',position:P(0.624,0.385),buyBeforeWave:6,upgrades:up(6,7,'a',7),targetMode:'strong'},
 {type:'gravity',position:P(0.641,0.221),buyBeforeWave:7},
 {type:'tesla',position:P(0.696,0.661),buyBeforeWave:7,upgrades:up(7,7)},
];
const diff=(process.argv[2]||'expert') as any, acc=Number(process.argv[3]||1);
for (const hp of [true,false]) for (const seed of [1,2,3]) {
  const r=simulateBattle({levelId:'w3-l2' as any,difficulty:diff,towerPlan:plan,readingAccuracy:acc,seed,useHeroPowers:hp} as any);
  console.log(`used ${r.powersUsed} ${diff} ${acc} powers ${hp} seed ${seed}: ${r.outcome} anchor ${r.finalAnchor} | `+r.waves.map(w=>`w${w.wave}${w.isFinalWave?'F':''}:-${w.anchorLost}/${w.crystalsAfter}`).join(' '), r.placementWarnings.slice(0,2).join(';'));
}
