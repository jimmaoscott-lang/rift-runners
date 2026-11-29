// Run a hand-made plan modeled on Mr. Scott's real W3-L2 Expert games through the Studio sim.
import { simulateBattle, TowerPlanItem } from '../scratch/src/balance/sim';
const lvl = (process.argv[2] || 'w3-l2') as any;
const diff = (process.argv[3] || 'expert') as any;
const acc = Number(process.argv[4] || 1);
const which = process.argv[5] || 'A';
const P = (u:number,v:number)=>({u,v});
const full = (w:number, spec:'a'|'b', w2=w, w3=w2, ws=w3) => [{level:2 as const,buyBeforeWave:w2},{level:3 as const,buyBeforeWave:w3},{spec,buyBeforeWave:ws}];
const plans: Record<string, TowerPlanItem[]> = {
  // Test 17 opening (Rail + Archer specialized before wave 2), then Test 18's final mix: 5 Rail, 1 Tesla, 1 Snare, 2 Archer
  A: [
    {type:'rail', position:P(0.634,0.343), buyBeforeWave:1, upgrades: full(1,'a',1,2,2), targetMode:'first'},
    {type:'archer', position:P(0.664,0.562), buyBeforeWave:1, upgrades: full(1,'a',1,1,2)},
    {type:'archer', position:P(0.644,0.495), buyBeforeWave:3, upgrades: full(3,'a',3,3,4)},
    {type:'rail', position:P(0.594,0.330), buyBeforeWave:4, upgrades: full(4,'a',4,5,5), targetMode:'first'},
    {type:'rail', position:P(0.624,0.638), buyBeforeWave:5, upgrades: full(5,'a',5,5,6)},
    {type:'gravity', position:P(0.586,0.489), buyBeforeWave:5},
    {type:'tesla', position:P(0.603,0.536), buyBeforeWave:6, upgrades: full(6,'a',6,6,7)},
    {type:'rail', position:P(0.528,0.387), buyBeforeWave:6, upgrades: full(6,'a',7,7,7)},
    {type:'rail', position:P(0.692,0.309), buyBeforeWave:7, upgrades: full(7,'a',7,7,7)},
  ],
};
const plan = plans[which];
for (const seed of [1,2,3]) {
  const r = simulateBattle({ levelId: lvl, difficulty: diff, towerPlan: plan, readingAccuracy: acc, seed });
  console.log(`seed ${seed}: ${r.outcome} anchor ${r.finalAnchor}/${r.maxAnchor} waves ${r.wavesCleared} crystals ${r.finalCrystals} powers ${r.powersUsed}`);
  for (const w of r.waves) console.log(`  w${w.wave}${w.isFinalWave?'F':''} lost ${w.anchorLost} left ${w.anchorAfter} read+${w.crystalsFromReading} kill+${w.crystalsFromKills} spent ${w.crystalsSpent} after ${w.crystalsAfter} built ${w.defendersBuilt} up ${w.upgradesBought} t ${w.durationSec.toFixed(0)}s`);
  console.log('  leaked', JSON.stringify(r.leakedByType), r.placementWarnings.slice(0,3));
}
