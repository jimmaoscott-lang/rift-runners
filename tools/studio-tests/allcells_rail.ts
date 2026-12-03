import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
const G: any = globalThis;
const step = Number(process.env.RAIL_STEP || 0); const stepDiffs = (process.env.STEP_DIFFS || 'easy,normal,hard,expert').split(',');
if (step) G.__railCost = (t: string, n: number, c: number) => t === 'rail' && stepDiffs.includes(G.__curDiff) ? c + step * n : c;
if (process.env.RAIL_FALLOFF) G.__railFalloff = Number(process.env.RAIL_FALLOFF);
if (process.env.IGNITE) G.__igniteDelay = Number(process.env.IGNITE);
if (process.env.BURNMULT) G.__burnMult = Number(process.env.BURNMULT);
const diffs = (process.env.DIFFS || 'easy,normal,hard,expert').split(',');
const labSeed = Number(process.env.LABSEED || 101);
const levels = (process.env.LEVELS || Object.keys(LEVELS).join(',')).split(',');
for (const levelId of levels) for (const diff of DIFFICULTY_ORDER as any[]) { if (!diffs.includes(diff)) continue; G.__curDiff = diff;
  const acc = TARGET_ACCURACY_BY_DIFF[diff];
  const seed = getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
  const f = (x: number) => Math.round(x * 100);
  console.log([levelId, diff, f(r.winRateRandom), getAnyPlanWinTarget(levelId, diff).toFixed(0), f(r.balanceTarget.winRate), f(r.balanceTarget.anchorPct), 'best', f(r.optimalWinRate), f(r.optimalAnchorPct)].join('\t'));
}
