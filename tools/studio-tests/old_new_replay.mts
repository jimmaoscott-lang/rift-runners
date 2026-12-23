// Exact replay of saved golden plans on two Studio builds: the same roll must give the same result. It does not matter how old a set is.
// Usage (Studio tsx): old_new_replay.mts OLD_STUDIO NEW_STUDIO PART/PARTS golden_*.json   (run 0/4 to 3/4 at once; about 30 seconds)
import * as fs from 'node:fs';
(globalThis as any).localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
const [o,n,part,...files]=process.argv.slice(2); const [pi,pn]=part.split('/').map(Number);
const load=async(r:string)=>({S:await import(r+'/src/balance/sim.ts'),L:await import(r+'/src/data/level1.ts'),T:await import(r+'/src/balance/labTypes.ts')});
const A:any=await load(o),B:any=await load(n); const by:Record<string,any[]>={};
for(const f of files) for(const g of JSON.parse(fs.readFileSync(f,'utf8'))) (by[g.levelId]??=[]);
for(const f of files){const m:Record<string,any[]>={};for(const g of JSON.parse(fs.readFileSync(f,'utf8')))(m[g.levelId]??=[]).push(g);Object.assign(by,m);}
const ids=Object.keys(by).sort().filter((_,i)=>i%pn===pi); let sims=0;
for(const id of ids){ if(!A.L.LEVELS[id]||!B.L.LEVELS[id]){console.log('SKIP',id);continue;} let bad=0,wins=0,k=0;
 const strip=(l:any)=>{const c={...l};delete c.nextLevelId;delete c.next;return JSON.stringify(c)}; const dataSame=strip(A.L.LEVELS[id])===strip(B.L.LEVELS[id]);
 for(const g of by[id]) for(const s of [7001,14920,22839,30758]){ const run=(M:any)=>M.S.simulateBattle({levelId:id,difficulty:g.diff,towerPlan:JSON.parse(JSON.stringify(g.plan)),readingAccuracy:M.T.TARGET_ACCURACY_BY_DIFF[g.diff],dt:.05,seed:s,readMode:'speak',playBonusSurge:false,maxWaves:25,strictBuildOrder:false,validatePlacement:true,useHeroPowers:true,buyDuringWaves:true,spendLeftoverCrystals:true,preservePlanOrder:true,saveHeroPowersForFinal:g.save});
  const a=run(A),b=run(B);sims+=2;k++;if(a.win)wins++; if(JSON.stringify(a)!==JSON.stringify(b))bad++; }
 console.log(`${bad||!dataSame?'MOVED':'same '} ${id}: ${k} battles, ${bad} different, level data ${dataSame?'same':'DIFFERENT'} (old build won ${wins})`);}
console.log('sims',sims);
