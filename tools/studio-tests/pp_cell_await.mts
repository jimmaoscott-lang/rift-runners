// S-111 version of lab-speed/pp_cell.mts: awaits runPowerPlan (async since S-111; await also works on the old sync one).
// Lab speed review: one Power Plan run (planned Worlds 4 to 8) with every number printed in full.
// Usage: ROOT=/path/to/studio-copy SEEDS=101,202,303,404 tsx pp_cell.mts LEVEL DIFF MODE [SCALE]
//   MODE: tune | all | no_newest | no_rail | no_flame | control.  SCALE 0 = the level's default health.
import { createHash } from 'node:crypto';
const ROOT = process.env.ROOT!;
const { runPowerPlan } = await import(`${ROOT}/src/balance/powerPlanRunner.ts`);
const [levelId, diff, mode, scaleArg] = process.argv.slice(2);
const t0 = performance.now();
const r: any = await runPowerPlan({ config: { levelId, difficulty: diff, balanceScale: Number(scaleArg || 0), mode,
  seeds: process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : undefined } });
const ms = performance.now() - t0;
delete r.id; delete r.createdAt; delete r.elapsedMs;
const hash = createHash('sha256').update(JSON.stringify(r)).digest('hex').slice(0, 16);
console.log(JSON.stringify({ level: levelId, diff, mode, scale: r.balanceScale, ramp: r.rampTargetPct,
  any: r.anyPlanWinRate, lab: [r.labWinRate, r.labAnchorPct], best: [r.bestWinRate, r.bestAnchorPct],
  good: [r.goodWinRate, r.goodAnchorPct], tune: (r.tuneHistory || []).map((t: any) => [t.balanceScale, t.labWinPct, t.labAnchorPct, t.chosen ? 1 : 0]),
  plans: r.seedSummaries.map((s: any) => s.planSummary), sha: hash }));
console.error(`${levelId} ${diff} ${mode} ${Math.round(ms)}ms`);
const C: any = (globalThis as any).__C;
if (C) console.error(`COUNTS battles ${C.sims} repeats ${C.dup} steps ${C.ticks} battleMs ${Math.round(C.ms)} ` +
  `gameSeconds ${Math.round(C.simSec)} waves ${C.waves} avgCreatures ${(C.crTicks / C.ticks).toFixed(1)} avgDefenders ${(C.defTicks / C.ticks).toFixed(1)}`);
if (C?.by) for (const k of Object.keys(C.by).sort()) console.error(`  ${k}: ${C.by[k].n} battles, ${Math.round(C.by[k].ms)}ms`);
