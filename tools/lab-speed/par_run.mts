// Lab speed review: the Lab split across worker threads (Node's stand-in for Web Workers).
// Each job is one whole robot search with its own seed, so the numbers match the one-worker Lab exactly.
// Bundle first (bundle.sh), then:
//   WORKERS=4 node par_run.mjs lab            (env LABSEED, LEVELS, DIFFS, EXTRAS as in lab_cells.mts)
//   WORKERS=4 SEEDS=101,202,303,404 node par_run.mjs pp LEVEL DIFF MODE [SCALE]
// Output lines are the same as lab_cells.mts and pp_cell.mts, so the files can be compared with diff.
import { Worker, isMainThread, parentPort } from 'node:worker_threads';
import { createHash } from 'node:crypto';
const ROOT = process.env.ROOT!;
const { runBalanceBot } = await import(`${ROOT}/src/balance/bot.ts`);
const LR = await import(`${ROOT}/src/balance/labRunner.ts`);
const LT = await import(`${ROOT}/src/balance/labTypes.ts`);
const { DIFFICULTY_ORDER, LEVEL_ORDER, LEVELS } = await import(`${ROOT}/src/data/level1.ts`);
const { testPlanStarts } = await import(`${ROOT}/src/balance/testPlans.ts`);
const { computeTargetCellExtras } = await import(`${ROOT}/src/balance/labExtras.ts`);
const PP: any = await import(`${ROOT}/src/balance/powerPlanRunner.ts`);
const strip = (k: string, v: any) => (k === 'durationMs' ? undefined : v);

function labCell(levelId: string, diff: string, labSeed: number, withExtras: boolean): string {
  const acc = LT.TARGET_ACCURACY_BY_DIFF[diff];
  const seed = LR.getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LT.LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: LR.MAIN_RANDOM_PLANS,
    topK: LR.MAIN_TOP_K, refineRounds: LR.MAIN_REFINE_ROUNDS, mutationsPerPlan: LR.MAIN_MUTATIONS_PER_PLAN,
    wordRollSeeds: LT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott',
    startPlans: testPlanStarts(levelId, diff) });
  const extras = withExtras ? computeTargetCellExtras(LEVELS[levelId], diff, acc, r, seed) : null;
  const hash = createHash('sha256').update(JSON.stringify(r, strip)).update(JSON.stringify(extras)).digest('hex').slice(0, 16);
  return [levelId, diff, `any ${r.winRateRandom}`, `best ${r.optimalWinRate}/${r.optimalAnchorPct}`,
    `good ${r.goodWinRate}/${r.goodAnchorPct}`, `lab ${r.balanceTarget.winRate}/${r.balanceTarget.anchorPct}`,
    `plan ${r.optimal.plan.map((p: any) => p.type).join(',')}`,
    extras ? `fresh ${extras.bestFresh.winRate}/${extras.bestFresh.anchorPct} be ${extras.breakEvenHealthLabel}` : '',
    `sha ${hash}`].join(' | ');
}

if (!isMainThread) {
  parentPort!.on('message', (job: any) => {
    const out = job.kind === 'lab' ? labCell(job.levelId, job.diff, job.labSeed, job.withExtras)
      : PP.computePowerPlanSeedPart(job.args);
    parentPort!.postMessage({ id: job.id, out });
  });
} else {
  const n = Number(process.env.WORKERS || 4);
  const workers = Array.from({ length: n }, () => new Worker(new URL(import.meta.url)));
  const idle = [...workers]; const queue: any[] = []; const waiting = new Map<number, (v: any) => void>(); let nextId = 1;
  const pump = () => { while (idle.length && queue.length) { const w = idle.pop()!; const job = queue.shift(); (w as any).__job = job.id; w.postMessage(job); } };
  for (const w of workers) w.on('message', (m: any) => { waiting.get(m.id)!(m.out); waiting.delete(m.id); idle.push(w); pump(); });
  const submit = (job: any) => new Promise<any>((res) => { job.id = nextId++; waiting.set(job.id, res); queue.push(job); pump(); });
  const t0 = performance.now();
  const [mode, levelId, diff, ppMode, scaleArg] = process.argv.slice(2);
  if (mode === 'lab') {
    const labSeed = Number(process.env.LABSEED || 101);
    const levels = process.env.LEVELS ? process.env.LEVELS.split(',') : LEVEL_ORDER.filter((id: string) => id !== 'placement' && LEVELS[id]);
    const diffs = process.env.DIFFS ? process.env.DIFFS.split(',') : DIFFICULTY_ORDER;
    const jobs: any[] = [];
    for (const l of levels) for (const d of diffs) jobs.push({ kind: 'lab', levelId: l, diff: d, labSeed, withExtras: process.env.EXTRAS !== '0' });
    // Hand the jobs out longest-first-ish (reverse order) to show that order does not matter; print in the Lab's order.
    const lines = await Promise.all(jobs.map((j) => j).reverse().map(submit));
    for (const line of lines.reverse()) console.log(line);
  } else {
    const getParts = (lv: string, df: string, balanceScale: number, excludedTypes: string[], seeds: number[]) =>
      Promise.all(seeds.map((baseSeed) => submit({ kind: 'pp', args: { levelId: lv, difficulty: df, balanceScale, excludedTypes, baseSeed } })));
    const r: any = await PP.runPowerPlanParallel({ config: { levelId, difficulty: diff, balanceScale: Number(scaleArg || 0), mode: ppMode,
      seeds: process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : undefined } }, getParts);
    delete r.id; delete r.createdAt; delete r.elapsedMs;
    const hash = createHash('sha256').update(JSON.stringify(r)).digest('hex').slice(0, 16);
    console.log(JSON.stringify({ level: levelId, diff, mode: ppMode, scale: r.balanceScale, ramp: r.rampTargetPct,
      any: r.anyPlanWinRate, lab: [r.labWinRate, r.labAnchorPct], best: [r.bestWinRate, r.bestAnchorPct],
      good: [r.goodWinRate, r.goodAnchorPct], tune: (r.tuneHistory || []).map((t: any) => [t.balanceScale, t.labWinPct, t.labAnchorPct, t.chosen ? 1 : 0]),
      plans: r.seedSummaries.map((s: any) => s.planSummary), sha: hash }));
  }
  console.error(`${mode} ${levelId || ''} ${diff || ''} ${ppMode || ''} workers ${n}: ${Math.round(performance.now() - t0)}ms`);
  for (const w of workers) await w.terminate();
}
