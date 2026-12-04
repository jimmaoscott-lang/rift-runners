import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
const labSeed = Number(process.env.LABSEED || 101);
const levels = (process.env.LEVELS || 'w3-l3').split(',');
const OPN = Number(process.env.OPN || 60);
const f = (x: number) => Math.round(x * 100);
const railsIn = (plan: any[]) => plan.filter((p: any) => p.type === 'rail' || p.defender === 'rail').length;
for (const levelId of levels) for (const diff of DIFFICULTY_ORDER as any[]) {
  const acc = TARGET_ACCURACY_BY_DIFF[diff];
  const seed = getLabCellSeed(labSeed, levelId as any, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  const out: string[] = [levelId, diff, 'tgt' + getAnyPlanWinTarget(levelId as any, diff).toFixed(0)];
  for (const mode of ['mix', 'none']) {
    (globalThis as any).__OPEN_MODE = mode;
    const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
      refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
    const railShare = r.randomPlansEvaluated.filter((e: any) => railsIn(e.plan) > 0).length / r.randomPlansEvaluated.length;
    out.push(`${mode}: any ${f(r.winRateRandom)} railPlans ${f(railShare)} | lab ${f(r.balanceTarget.winRate)}W/${f(r.balanceTarget.anchorPct)}A | best ${f(r.optimalWinRate)}/${f(r.optimalAnchorPct)} rails${railsIn(r.optimal.plan)} | good ${f(r.goodWinRate)}/${f(r.goodAnchorPct)}`);
  }
  const op: string[] = [];
  for (const mode of ['a', 'b', 'c']) {
    (globalThis as any).__OPEN_MODE = mode;
    const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: OPN, topK: 1, refineRounds: 0,
      wordRollSeeds: 1, useHeroPowers: true, seed: seed + 7919, robotMode: 'mr_scott', allowFastProbe: true } as any);
    op.push(`${mode}${f(r.winRateRandom)}`);
  }
  out.push('openings ' + op.join(' '));
  console.log(out.join('  ||  '));
}
