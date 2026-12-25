// intelplan.mts ROOT DIFF h1,h2 N : the Intel cards and One of each Test Plans on the built w7-l5, N rolls (the better build order), towers bought
(globalThis as any).localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
const [root,diff,hs,n,names='Intel cards']=process.argv.slice(2);
const TP:any=await import(root+'/src/balance/testPlans.ts'),S:any=await import(root+'/src/balance/sim.ts'),BT:any=await import(root+'/src/balance/labTypes.ts');
const seeds=[...Array(+n)].map((_,i)=>3000+7*i);
for(const d of TP.plansFor('w7-l5',diff)) if(names.split(',').includes(d.name)) for(const h of hs.split(',')) for(const order of ['tall','wide']){
 const plan=TP.buildTestPlan('w7-l5',d.wants,order,false,d.noUp); let w=0,w8=0; const leak:any={},dmg:any={};
 for(const [k,seed] of [...TP.TEST_PLAN_REPORT_SEEDS,...seeds].entries()){const r=S.simulateBattle({levelId:'w7-l5',difficulty:diff,towerPlan:JSON.parse(JSON.stringify(plan)),readingAccuracy:BT.TARGET_ACCURACY_BY_DIFF[diff],dt:.05,seed,readMode:'speak',playBonusSurge:false,maxWaves:25,strictBuildOrder:false,validatePlacement:true,useHeroPowers:true,buyDuringWaves:true,spendLeftoverCrystals:true,preservePlanOrder:true,overrideBalanceScale:+h});
  if(k<8){w8+=r.win?1:0;continue;} w+=r.win?1:0; for(const [a,v] of Object.entries<any>(r.leakedByType)) leak[a]=+((leak[a]||0)+v.count/seeds.length).toFixed(2); for(const [a,v] of Object.entries<any>(r.combatReport.damageByWeapon||{})) dmg[a]=(dmg[a]||0)+v;}
 const t=Object.values<any>(dmg).reduce((a,b)=>a+b,0); const c:any={}; for(const p of plan)c[p.type]=(c[p.type]||0)+1;
 console.log(root.split('/').pop(),d.name,diff,h,order,`report ${w8}/8  fresh ${w}/${n}`,'buys',plan.slice(0,9).map((p:any)=>p.type).join('>'),'dmg',Object.entries<any>(dmg).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([k,v])=>k+Math.round(100*v/t)).join(' '),'leaks',JSON.stringify(Object.fromEntries(Object.entries<any>(leak).sort((a,b)=>b[1]-a[1]).slice(0,4))));
}
