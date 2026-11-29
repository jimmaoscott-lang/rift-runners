import { runBalanceBot } from '../scratch/src/balance/bot';
import { simulateBattle } from '../scratch/src/balance/sim';
const lvl=(process.argv[2]||'w3-l2') as any, diff=(process.argv[3]||'expert') as any, acc=Number(process.argv[4]||1);
const extra = process.argv[5] ? JSON.parse(process.argv[5]) : {};
const rep = runBalanceBot({levelId:lvl, difficulty:diff, readingAccuracy:acc, randomPlans:400, topK:20, refineRounds:4, mutationsPerPlan:3, wordRollSeeds:3, useHeroPowers:true, seed:7, ...extra});
console.log('winAll', rep.winRateAll.toFixed(3), 'optimal win', rep.optimalWinRate, 'anchor', rep.optimalAnchorPct.toFixed(2), 'ms', rep.durationMs);
const best:any = rep.optimal;
console.log('best plan:'); for (const t of best.plan) console.log('  ', t.type, 'buy', t.buyBeforeWave, JSON.stringify(t.upgrades||[]), t.targetMode, JSON.stringify(t.position));
const r = simulateBattle({levelId:lvl, difficulty:diff, towerPlan:best.plan, readingAccuracy:acc, seed:1, ...(extra.overrideStartCrystals?{overrideStartCrystals:extra.overrideStartCrystals}:{})});
console.log(r.outcome, 'anchor', r.finalAnchor, 'powers', r.powersUsed);
for (const w of r.waves) console.log(`  w${w.wave}${w.isFinalWave?'F':''} lost ${w.anchorLost} left ${w.anchorAfter} read+${w.crystalsFromReading} kill+${w.crystalsFromKills} spent ${w.crystalsSpent} after ${w.crystalsAfter} built ${w.defendersBuilt} up ${w.upgradesBought}`);
console.log('leaked', JSON.stringify(r.leakedByType));
// how do the top 20 die?
const hist: Record<string,number> = {};
for (const p of rep.top20 as any[]) { const s = simulateBattle({levelId:lvl, difficulty:diff, towerPlan:p.plan, readingAccuracy:acc, seed:1}); const k = s.win?'win':'died wave '+(s.wavesCleared+1); hist[k]=(hist[k]||0)+1; }
console.log('top20 outcomes', JSON.stringify(hist));
