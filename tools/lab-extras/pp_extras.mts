// S-LAB-1 check: one Power Plan run (planned Worlds 4 to 8) with the headline numbers and the reading
// share of crystals for each seed's best plan (replayed on the same 5 word rolls the Power Plan uses).
// Needs measure_patch.py on the copy (exports buildContext; changes no number). runPowerPlan is async
// since S-111, so this script awaits it (tools/lab-speed/pp_cell.mts predates S-111).
// Usage: ROOT=/path/to/copy SEEDS=101,202 tsx pp_extras.mts LEVEL DIFF MODE [SCALE]
//   MODE: all | tune | no_newest | no_rail | no_flame | control.  SCALE 0 = the level's default health.
import { createHash } from 'node:crypto';
const ROOT = process.env.ROOT!;
const PP = await import(`${ROOT}/src/balance/powerPlanRunner.ts`);
const { simulateBattle } = await import(`${ROOT}/src/balance/sim.ts`);
const LT = await import(`${ROOT}/src/balance/labTypes.ts`);
const [levelId, diff, mode, scaleArg] = process.argv.slice(2);
const pct = (x: number) => Math.round(x * 1000) / 10; // fractions to percent
const income = { read: 0, locks: 0, xtra: 0, kills: 0, bonus: 0, battles: 0 };
let lastScale = 0;
async function getParts(job: any, seeds: number[], onSeedDone: () => void) {
  const parts: any[] = [];
  lastScale = job.balanceScale;
  for (const baseSeed of seeds) {
    const part = PP.computePowerPlanSeedPart(job, baseSeed);
    parts.push(part);
    onSeedDone();
  }
  // Income split for the best plans at this health (the last health tried counts for tune).
  Object.assign(income, { read: 0, locks: 0, xtra: 0, kills: 0, bonus: 0, battles: 0 });
  const { ctx, extraDefenders, extraCreatures } = PP.buildContext(job.levelId, job.excludedTypes);
  const acc = LT.TARGET_ACCURACY_BY_DIFF[job.difficulty];
  const diffIdx = ['easy', 'normal', 'hard', 'expert'].indexOf(job.difficulty);
  const accIdx = LT.LAB_ACCURACIES.indexOf(acc);
  seeds.forEach((baseSeed, i) => {
    const cellSeed = PP.getPowerPlanCellSeed(baseSeed, job.levelId, diffIdx, accIdx);
    for (let idx = 0; idx < LT.LAB_WORD_ROLL_SEEDS; idx++) {
      const sSeed = (((cellSeed * 2654435761 + idx * 1013904223) >>> 0) || idx + 1);
      const res: any = simulateBattle({ levelId: job.levelId, difficulty: job.difficulty, towerPlan: parts[i].bot.optimal.plan,
        readingAccuracy: acc, dt: 0.05, seed: sSeed, readMode: 'speak', playBonusSurge: false, maxWaves: 25,
        strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true,
        spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: Boolean(parts[i].bot.optimal.saveHeroPowers),
        overrideBalanceScale: job.balanceScale, extraLevel: ctx.level, extraDefenders, extraCreatures, powerPlanRules: true });
      income.battles += 1;
      for (const ws of res.waves) {
        income.read += ws.crystalsFromReading; income.locks += ws.crystalsFromLocks; income.xtra += ws.crystalsFromExtras || 0;
        income.kills += ws.crystalsFromKills; income.bonus += ws.crystalsFromWaveBonus;
      }
    }
  });
  return parts;
}
const t0 = performance.now();
const r: any = await PP.runPowerPlan({ config: { levelId, difficulty: diff, balanceScale: Number(scaleArg || 0), mode,
  seeds: process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : undefined } }, getParts);
const ms = performance.now() - t0;
delete r.id; delete r.createdAt; delete r.elapsedMs;
const hash = createHash('sha256').update(JSON.stringify(r)).digest('hex').slice(0, 16);
const n = Math.max(1, income.battles); const tot = income.read + income.locks + income.kills + income.bonus;
console.log(JSON.stringify({ level: levelId, diff, mode, scale: r.balanceScale, ramp: r.rampTargetPct,
  any: pct(r.anyPlanWinRate), lab: [pct(r.labWinRate), pct(r.labAnchorPct)], best: [pct(r.bestWinRate), pct(r.bestAnchorPct)],
  good: [pct(r.goodWinRate), pct(r.goodAnchorPct)],
  tune: (r.tuneHistory || []).map((t: any) => [t.balanceScale, t.labWinPct, t.labAnchorPct, t.anyPlanPct, t.chosen ? 1 : 0]),
  incomeAtScale: lastScale, readShare: pct((income.read + income.locks) / tot), extrasShare: pct(income.xtra / tot),
  perBattle: { words: Math.round((income.read - income.xtra) / n), extras: Math.round(income.xtra / n),
    locks: Math.round(income.locks / n), killsBonus: Math.round((income.kills + income.bonus) / n) },
  seeds: r.seedSummaries.map((s: any) => [s.baseSeed, pct(s.anyPlanWinRate), pct(s.bestWinRate), pct(s.bestAnchorPct), pct(s.labWinRate), pct(s.labAnchorPct)]),
  plans: r.seedSummaries.map((s: any) => s.planSummary), sha: hash }));
console.error(`${levelId} ${diff} ${mode} ${Math.round(ms)}ms`);
