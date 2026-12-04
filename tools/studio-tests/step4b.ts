import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
const cells = (process.env.CELLS || 'w3-l1:expert').split(',');
const f = (x: number) => Math.round(x * 100);
const labSeed = Number(process.env.LABSEED || 101);
for (const c of cells) { const [levelId, diff] = c.split(':') as any;
  const acc = TARGET_ACCURACY_BY_DIFF[diff];
  const seed = getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  (globalThis as any).__OPEN_MODE = 'none'; (globalThis as any).__OPEN_SEED = 'pool';
  const t = Date.now();
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
  const R = (globalThis as any).__ROW; const p = (x: number[]) => x[1] ? f(x[0] / x[1]) : '-';
  console.log([c, 'seed=pool', `any ${f(r.winRateRandom)}`, `lab ${f(r.balanceTarget.winRate)}W/${f(r.balanceTarget.anchorPct)}A`, `best ${f(r.optimalWinRate)}/${f(r.optimalAnchorPct)}`, `good ${f(r.goodWinRate)}/${f(r.goodAnchorPct)}`,
    `openRow ${R.n ? f(R.wins / R.n) : '-'} (a${p(R.a)} b${p(R.b)} c${p(R.c)})`, `${((Date.now() - t) / 1000).toFixed(0)}s`].join(' | '));
}
