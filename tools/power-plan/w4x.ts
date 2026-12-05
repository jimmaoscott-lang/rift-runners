// Step 7: one Expert cell at a chosen health, real Studio robot with test-plan starts, several Lab seeds.
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getRampTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
import { testPlanStarts } from './scratch/src/balance/testPlans';
import { applyFix } from './fix';
applyFix();
const [levelId, diff, bal, seedsArg] = process.argv.slice(2) as any;
if (process.env.EXCLUDE) { const L: any = (LEVELS as any)[levelId]; L.defenders = L.defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d)); }
const seeds = String(seedsArg || '101,202').split(',').map(Number);
const f = (x: number) => Math.round(x * 100);
const types = (plan: any[]) => { const m: any = {}; for (const p of plan) m[p.type] = (m[p.type] || 0) + 1; return Object.entries(m).map(([k, v]) => k + v + ' ').join(''); };
const acc = TARGET_ACCURACY_BY_DIFF[diff];
const agg: any = { any: 0, bw: 0, ba: 0, gw: 0, ga: 0, lw: 0, la: 0 };
for (const s of seeds) {
  const seed = getLabCellSeed(s, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', startPlans: testPlanStarts(levelId, diff),
    ...(bal === 'cur' ? {} : { overrideBalanceScale: Number(bal) }) } as any);
  const v = { any: r.winRateRandom, bw: r.optimalWinRate, ba: r.optimalAnchorPct, gw: r.goodWinRate, ga: r.goodAnchorPct, lw: r.balanceTarget?.winRate ?? 0, la: r.balanceTarget?.anchorPct ?? 0 };
  for (const k in v) agg[k] += (v as any)[k] / seeds.length;
  if (process.env.V) console.log(`  ${s}: any ${f(v.any)} best ${f(v.bw)}/${f(v.ba)} ${types(r.optimal.plan)} good ${f(v.gw)}/${f(v.ga)}`);
}
console.log(`${levelId} ${diff} ${bal} | any ${f(agg.any)} | best ${f(agg.bw)}w/${f(agg.ba)}a | good ${f(agg.gw)}w/${f(agg.ga)}a | lab ${f(agg.lw)}W/${f(agg.la)}A | ramp ${getRampTarget(levelId, diff)}`);
