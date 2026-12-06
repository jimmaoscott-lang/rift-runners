// Lab speed review: run Lab target cells on the Studio robot and print every number in full.
// Result lines go to stdout (diff these between two copies). Timing goes to stderr.
// Usage: ROOT=/path/to/studio-copy LABSEED=101 LEVELS=w1-l1,... DIFFS=hard,expert EXTRAS=1 tsx lab_cells.mts
import { createHash } from 'node:crypto';
const ROOT = process.env.ROOT!;
const { runBalanceBot } = await import(`${ROOT}/src/balance/bot.ts`);
const LR = await import(`${ROOT}/src/balance/labRunner.ts`);
const LT = await import(`${ROOT}/src/balance/labTypes.ts`);
const { DIFFICULTY_ORDER, LEVEL_ORDER, LEVELS } = await import(`${ROOT}/src/data/level1.ts`);
const { testPlanStarts } = await import(`${ROOT}/src/balance/testPlans.ts`);
const { computeTargetCellExtras } = await import(`${ROOT}/src/balance/labExtras.ts`);
const labSeed = Number(process.env.LABSEED || 101);
const levels = process.env.LEVELS ? process.env.LEVELS.split(',')
  : LEVEL_ORDER.filter((id: string) => id !== 'placement' && LEVELS[id]);
const diffs = process.env.DIFFS ? process.env.DIFFS.split(',') : DIFFICULTY_ORDER;
const withExtras = process.env.EXTRAS !== '0';
const strip = (k: string, v: any) => (k === 'durationMs' ? undefined : v);
const f = (x: number) => Math.round(x * 100);
let total = 0;
for (const levelId of levels) for (const diff of diffs) {
  const t0 = performance.now();
  const acc = LT.TARGET_ACCURACY_BY_DIFF[diff];
  const seed = LR.getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LT.LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: LR.MAIN_RANDOM_PLANS,
    topK: LR.MAIN_TOP_K, refineRounds: LR.MAIN_REFINE_ROUNDS, mutationsPerPlan: LR.MAIN_MUTATIONS_PER_PLAN,
    wordRollSeeds: LT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott',
    startPlans: testPlanStarts(levelId, diff) });
  const extras = withExtras ? computeTargetCellExtras(LEVELS[levelId], diff, acc, r, seed) : null;
  // Hash of the whole report (every plan, every battle result, every field) plus the extras.
  const hash = createHash('sha256').update(JSON.stringify(r, strip)).update(JSON.stringify(extras)).digest('hex').slice(0, 16);
  const ms = performance.now() - t0; total += ms;
  console.log([levelId, diff, `any ${r.winRateRandom}`, `best ${r.optimalWinRate}/${r.optimalAnchorPct}`,
    `good ${r.goodWinRate}/${r.goodAnchorPct}`, `lab ${r.balanceTarget.winRate}/${r.balanceTarget.anchorPct}`,
    `plan ${r.optimal.plan.map((p: any) => p.type).join(',')}`,
    extras ? `fresh ${extras.bestFresh.winRate}/${extras.bestFresh.anchorPct} be ${extras.breakEvenHealthLabel}` : '',
    `sha ${hash}`].join(' | '));
  console.error(`${levelId} ${diff} ${f(r.winRateRandom)} ${Math.round(ms)}ms`);
}
console.error(`TOTAL ${Math.round(total)}ms`);
const C: any = (globalThis as any).__C;
if (C) console.error(`COUNTS battles ${C.sims} repeats ${C.dup} steps ${C.ticks} battleMs ${Math.round(C.ms)} ` +
  `gameSeconds ${Math.round(C.simSec)} waves ${C.waves} avgCreatures ${(C.crTicks / C.ticks).toFixed(1)} avgDefenders ${(C.defTicks / C.ticks).toFixed(1)}`);
if (C?.by) for (const k of Object.keys(C.by).sort()) console.error(`  ${k}: ${C.by[k].n} battles, ${Math.round(C.by[k].ms)}ms`);
