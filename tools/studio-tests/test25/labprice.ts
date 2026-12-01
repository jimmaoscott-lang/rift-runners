// Lab cells (same settings as the in-game Lab, mr_scott robot) with tower/upgrade price multipliers. Test 25.
import { DEFENDERS, DIFFICULTY_ORDER } from './scratch/src/data/level1';
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, TARGET_ACCURACY_BY_DIFF } from './scratch/src/balance/labTypes';
const levels=process.argv[2].split(','), diffs=process.argv[3].split(','), prices=process.argv[4].split(',').map(x=>x.split(':').map(Number));
const labSeed=Number(process.env.SEED||101);
const base:any={}; for (const [k,d] of Object.entries(DEFENDERS) as any) base[k]={cost:d.cost,up:[...d.up],a:d.spec.a.cost,b:d.spec.b.cost};
const r5=(x:number)=>Math.round(x/5)*5;
const setPrice=([tm,um]:number[])=>{ for (const [k,d] of Object.entries(DEFENDERS) as any){const b=base[k]; d.cost=r5(b.cost*tm); d.up=[r5(b.up[0]*um),r5(b.up[1]*um)]; d.spec.a.cost=r5(b.a*um); d.spec.b.cost=r5(b.b*um);} };
for (const lvl of levels) for (const diff of diffs) {
  const acc=process.env.ACC?Number(process.env.ACC) as any:TARGET_ACCURACY_BY_DIFF[diff as any]; const di=DIFFICULTY_ORDER.indexOf(diff as any), ai=LAB_ACCURACIES.indexOf(acc);
  const row:string[]=[];
  for (const p of prices) { setPrice(p);
    const rep:any=runBalanceBot({levelId:lvl as any,difficulty:diff as any,readingAccuracy:acc,randomPlans:MAIN_RANDOM_PLANS,topK:MAIN_TOP_K,refineRounds:MAIN_REFINE_ROUNDS,mutationsPerPlan:MAIN_MUTATIONS_PER_PLAN,wordRollSeeds:LAB_WORD_ROLL_SEEDS,useHeroPowers:true,seed:getLabCellSeed(labSeed,lvl as any,di,ai),robotMode:'mr_scott'} as any);
    row.push(`x${p.join('/')}: any ${Math.round(100*rep.winRateRandom)}% ${Math.round(100*rep.optimalWinRate)}W/${Math.round(100*rep.optimalAnchorPct)}A`); }
  console.log(`${lvl} ${diff}@${acc} | ${row.join(' | ')}`);
}
