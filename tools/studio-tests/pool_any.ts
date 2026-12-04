import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, computeAnyPlanErrorBarPts } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
const run=(lv:string,d:any,seeds:number[],mode:any)=>{let w=0,n=0;for(const s of seeds){const acc=(TARGET_ACCURACY_BY_DIFF as any)[d];const r:any=runBalanceBot({levelId:lv as any,difficulty:d,readingAccuracy:acc,randomPlans:200,topK:20,refineRounds:0,wordRollSeeds:1,useHeroPowers:true,readMode:mode,seed:getLabCellSeed(s,lv as any,DIFFICULTY_ORDER.indexOf(d),LAB_ACCURACIES.indexOf(acc)),robotMode:'mr_scott'} as any);w+=Math.round(r.winRateRandom*r.randomCount);n+=r.randomCount;}console.log(lv,d,mode,seeds.length,'seeds',(100*w/n).toFixed(1),'+-',computeAnyPlanErrorBarPts(w/n,n));};
const all=[101,1101,2101,3101,4101,5101,6101,7101];
run('w3-l3','expert',all,'speak');run('w2-l5','normal',all,'speak');run('w1-l1','hard',all,'speak');
for(const d of DIFFICULTY_ORDER) run('w3-l3',d,[101],'tap');
