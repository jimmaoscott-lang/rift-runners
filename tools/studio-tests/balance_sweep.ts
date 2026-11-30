// Balance sweep (Claude, Nov 30). Runs the Studio Lab's own bot on one target cell for several balance values.
// Setup: copy the Studio repo (no .git) to /home/claude/tests/scratch, npm install --legacy-peer-deps, copy this file to /home/claude/tests/sweep.ts.
// Usage from /home/claude/tests/scratch: npx tsx ../sweep.ts LEVEL DIFF BAL1,BAL2,... [START_CRYSTALS or ""] [BASE_SEED, Lab uses 101]. About 5 seconds per value.
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getRampTarget, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
const [levelId, diff, bals, sc, baseSeed] = process.argv.slice(2) as any;
const acc = TARGET_ACCURACY_BY_DIFF[diff];
const seed = getLabCellSeed(Number(baseSeed || 101), levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
for (const b of String(bals).split(',').map(Number)) {
  const t0 = Date.now();
  const r = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: b,
    overrideStartCrystals: sc ? Number(sc) : undefined } as any);
  console.log(JSON.stringify({ levelId, diff, bal: b, sc: sc ? Number(sc) : null, seed: Number(baseSeed || 101), win: Math.round(r.balanceTarget.winRate*100),
    anchor: Math.round(r.balanceTarget.anchorPct*100), any: Math.round(r.winRateRandom*100),
    rampT: getRampTarget(levelId, diff), anyT: +getAnyPlanWinTarget(levelId, diff).toFixed(1), sec: Math.round((Date.now()-t0)/1000) }));
}
