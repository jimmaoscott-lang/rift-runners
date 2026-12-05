// Robot fix plan step 5 scratch harness. Flags in env H (comma list) set globalThis.__H.
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER } from './scratch/src/data/level1';
import { plansFor, buildTestPlan } from './scratch/src/balance/testPlans';
(globalThis as any).__TP_PLANS = (lv: any, d: any) => { const out: any[] = []; for (const def of plansFor(lv, d)) { if (!def.wants || !def.wants.length) continue; out.push(buildTestPlan(lv, def.wants, 'tall', false, def.noUp)); out.push(buildTestPlan(lv, def.wants, 'wide', false, def.noUp)); } return out; };
const H = new Set((process.env.H || '').split(',').filter(Boolean));
(globalThis as any).__H = H;
const labSeed = Number(process.env.LABSEED || 101);
const levels = (process.env.LEVELS || 'w3-l3').split(',');
const diffs = (process.env.DIFFS || DIFFICULTY_ORDER.join(',')).split(',');
const f = (x: number) => Math.round(x * 100);
const rails = (plan: any[]) => plan.filter((p: any) => p.type === 'rail').length;
const types = (plan: any[]) => { const m: any = {}; for (const p of plan) m[p.type] = (m[p.type] || 0) + 1; return Object.entries(m).map(([k, v]) => k.slice(0, 3) + v).join(''); };
for (const levelId of levels) for (const diff of diffs as any[]) {
  const t0 = Date.now();
  const acc = TARGET_ACCURACY_BY_DIFF[diff];
  const seed = getLabCellSeed(labSeed, levelId as any, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', targetSpots: H.has('spots100') ? 100 : undefined } as any);
  const rp = r.randomPlansEvaluated;
  const railShare = rp.filter((e: any) => rails(e.plan) > 0).length / rp.length;
  const noRail = rp.filter((e: any) => rails(e.plan) === 0);
  const nrWin = noRail.length ? noRail.filter((e: any) => e.result.win).length / noRail.length : NaN;
  const unspent = rp.reduce((a: number, e: any) => a + (e.result.finalCrystals || 0), 0) / rp.length;
  const style = (globalThis as any).__STYLE || '';
  console.log([levelId, diff, 'tgt' + getAnyPlanWinTarget(levelId as any, diff).toFixed(0),
    `any ${f(r.winRateRandom)}`, `railPl ${f(railShare)}`, `noRailWin ${isNaN(nrWin) ? '-' : f(nrWin)}(${noRail.length})`,
    `best ${f(r.optimalWinRate)}/${f(r.optimalAnchorPct)} ${types(r.optimal.plan)}`, `good ${f(r.goodWinRate)}/${f(r.goodAnchorPct)}`,
    `left ${Math.round(unspent)}`, style, `${Math.round((Date.now() - t0) / 1000)}s`].join(' | '));
}
