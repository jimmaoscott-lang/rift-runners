// multi.mts LABEL PLAN h1,h2 : env CJ (chrono json), LIM (chrono field limit), N (chrono count kept), S (seeds)
import * as fs from 'fs';
import { apply } from '/home/user/rift-runners/tools/power-plan/step9w7l1/setup.mts';
const root=process.env.ROOT!;const [label,pp,hs,diff='expert']=process.argv.slice(2);
const L:any=await apply(root,process.env.W||'./waves_traced.json');if(process.env.LIM)L.DEFENDERS.chrono.fieldLimit=+process.env.LIM;
const S:any=await import(`${root}/src/balance/sim.ts`);const BT:any=await import(`${root}/src/balance/labTypes.ts`);
let P=JSON.parse(fs.readFileSync(pp,'utf8'));if(process.env.NOTRAP)P=P.filter((t:any)=>!['fog','spike','shocktrap'].includes(t.type));
const acc=diff==='expert'?0.95:BT.TARGET_ACCURACY_BY_DIFF[diff];let o='';
for(const h of hs.split(',').map(Number)){let w=0,a=0,v=0;const d:any={};const seeds=(process.env.S||'1,2,3,4,5,6,7,8,9,10').split(',').map(Number);
for(const seed of seeds){const r=S.simulateBattle({levelId:'w7-l1',difficulty:diff,towerPlan:JSON.parse(JSON.stringify(P)),readingAccuracy:acc,dt:0.05,seed,readMode:'speak',playBonusSurge:false,maxWaves:25,strictBuildOrder:false,validatePlacement:true,useHeroPowers:true,buyDuringWaves:true,spendLeftoverCrystals:true,preservePlanOrder:true,saveHeroPowersForFinal:false,overrideBalanceScale:h});
if(r.win)w++;a+=r.finalAnchor;v+=r.waves.length;for(const [k,x] of Object.entries<any>(r.combatReport.damageByWeapon||{}))d[k]=(d[k]||0)+x;}
const t=Object.values<any>(d).reduce((p:any,q:any)=>p+q,0);const top=Object.entries<any>(d).sort((p,q)=>q[1]-p[1]).slice(0,3).map(([k,x])=>k+Math.round(100*x/t)).join(' ');
o+=` | ${h}: ${w}/${seeds.length} a${(a/seeds.length).toFixed(1)} w${(v/seeds.length).toFixed(1)} ${top}`;}
console.log(label+o);
