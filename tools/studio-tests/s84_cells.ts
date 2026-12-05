import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import * as T from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
const f = (x: number) => Math.round(x * 100);
for (const c of process.env.CELLS!.split(',')) { const [levelId, diff] = c.split(':') as any;
  const acc = T.TARGET_ACCURACY_BY_DIFF[diff as 'easy'];
  const seed = getLabCellSeed(101, levelId, DIFFICULTY_ORDER.indexOf(diff), T.LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: T.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
  const o = r.railOpenings; const p = (x: number[]) => f(x[0] / x[1]);
  console.log([c, `any ${f(r.winRateRandom)}`, `lab ${f(r.balanceTarget.winRate)}W/${f(r.balanceTarget.anchorPct)}A`, `best ${f(r.optimalWinRate)}/${f(r.optimalAnchorPct)}`, `good ${f(r.goodWinRate)}/${f(r.goodAnchorPct)}`, `n ${r.evaluatedCount}`,
    o ? `openRow ${f(o.wins / o.count)} of ${o.count} (a${p(o.a)} b${p(o.b)} c${p(o.c)})` : 'openRow none'].join(' | '));
}
