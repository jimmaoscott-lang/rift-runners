import { runBalanceBot } from './scratch/src/balance/bot';
import { simulateBattle } from './scratch/src/balance/sim';
import { getLabCellSeed } from './scratch/src/balance/labRunner';
const levelId='w3-l3';
for (const [diff,acc,di] of [['easy',0.4,0],['expert',1.0,3]] as any) {
  const seed = getLabCellSeed(101, levelId, di, [0.4,0.6,0.8,1.0].indexOf(acc));
  const r:any = runBalanceBot({levelId,difficulty:diff,readingAccuracy:acc,randomPlans:200,topK:20,refineRounds:3,mutationsPerPlan:3,wordRollSeeds:5,useHeroPowers:true,seed,robotMode:'mr_scott'} as any);
  const s = ((seed*40503 + 1*2654435761 + 12345)>>>0)||99;
  const x:any = simulateBattle({levelId,difficulty:diff,towerPlan:r.optimal.plan,readingAccuracy:acc,dt:0.05,seed:s,readMode:'speak',playBonusSurge:false,maxWaves:25,strictBuildOrder:false,validatePlacement:true,useHeroPowers:true,buyDuringWaves:true,spendLeftoverCrystals:true,preservePlanOrder:true,saveHeroPowersForFinal:Boolean(r.optimal.saveHeroPowers)} as any);
  console.log(diff, 'towers', r.optimal.plan.map((p:any)=>p.type).join(','));
  console.log(x.waves.map((w:any)=>`w${w.wave}: earned ${w.crystalsFromReading+w.crystalsFromLocks+w.crystalsFromKills+w.crystalsFromWaveBonus} spent ${w.crystalsSpent} left ${w.crystalsAfter} ups ${w.upgradesBought}`).join('\n'));
  const lastW = x.waves[x.waves.length-1];
  console.log('final wave kill+bonus', lastW.crystalsFromKills+lastW.crystalsFromWaveBonus, 'end', x.finalCrystals);
}
