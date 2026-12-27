// Intel cards what-ifs on the built W8-L3: the same towers in a wiser order, with slows, with boats. args: DIFF NAME
const root=process.env.ROOT;const TP:any=await import(root+'/src/balance/testPlans.ts');const S:any=await import(root+'/src/balance/sim.ts');const BT:any=await import(root+'/src/balance/labTypes.ts');
const [diff,only]=process.argv.slice(2);const l=(s:string)=>s.split(' ').map(t=>({type:t,at:'line'}));
const V:any={
 cards:l('photonspire phasesniper mortar tesla radar starfall photonspire phasesniper mortar tesla arclance photonspire chrono rocket'),
 waveorder:l('mortar starfall radar photonspire phasesniper rocket tesla mortar photonspire arclance starfall chrono phasesniper photonspire'),
 fewer:l('mortar starfall radar photonspire mortar starfall photonspire phasesniper'),
 slows:l('mortar starfall frost radar photonspire frost golem mortar starfall photonspire phasesniper'),
 slowsfew:l('mortar starfall frost radar golem mortar starfall photonspire'),
};
const boat=(p:any[],k:number)=>{const b=(u:number,v:number,o:number)=>({type:'net',position:{u,v},buyBeforeWave:1,order:o,upgrades:[]});return [p[0],p[1],b(.30,.49,1.5),...(k>1?[b(.60,.49,1.6)]:[]),...p.slice(2)]};
for(const [n,w] of Object.entries<any>(V)){if(only&&n!==only)continue;for(const bt of [0,2])for(const ord of ["wide"]){
 let plan=TP.buildTestPlan('w8-l3',w,ord,false,false);if(bt){const o=plan[0];plan=boat(plan,bt).map((t:any)=>t.type==='net'&&!('type' in o)?{...t,defender:'net'}:t)}
 let wins=0,a=0,warn=0;const lost:number[]=[];const N=40;for(let i=0;i<N;i++){const r=S.simulateBattle({levelId:'w8-l3',difficulty:diff,towerPlan:JSON.parse(JSON.stringify(plan)),readingAccuracy:BT.TARGET_ACCURACY_BY_DIFF[diff],dt:.05,seed:3000+7*i,readMode:'speak',playBonusSurge:false,maxWaves:25,strictBuildOrder:false,validatePlacement:true,useHeroPowers:true,buyDuringWaves:true,spendLeftoverCrystals:true,preservePlanOrder:true});if(r.win)wins++;a+=r.finalAnchor/N;warn=Math.max(warn,(r.placementWarnings||[]).length);r.waves.forEach((x:any,i:number)=>lost[i]=(lost[i]||0)+x.anchorLost/N)}
 console.log(diff,n,ord,'boats',bt,`${wins}/${N}`,'Anchor',a.toFixed(1),'warn',warn,'lost',lost.slice(0,8).map(x=>x.toFixed(1)).join(' '));}}
