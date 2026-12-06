// S-LAB-1 check: Lab target cells (built levels) with the headline numbers, the reading share of
// crystals for the best plan, and the crystals the extras paid. Same robot settings as the Lab
// (and as tools/lab-speed/lab_cells.mts), so `sha` agrees with lab_cells.mts on the same copy.
// Usage: ROOT=/path/to/copy LABSEED=101 LEVELS=w3-l5 DIFFS=easy,normal,hard,expert tsx lab_extras_cells.mts
// PLANOUT=file.json saves each cell's best plan; PLANIN=file.json also replays those saved plans on the
// same 20 fresh rolls ("same plan" line), which shows the crystal effect without the robot's search noise.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const ROOT = process.env.ROOT!;
const { runBalanceBot } = await import(`${ROOT}/src/balance/bot.ts`);
const LR = await import(`${ROOT}/src/balance/labRunner.ts`);
const LT = await import(`${ROOT}/src/balance/labTypes.ts`);
const { DIFFICULTY_ORDER, LEVELS } = await import(`${ROOT}/src/data/level1.ts`);
const { testPlanStarts } = await import(`${ROOT}/src/balance/testPlans.ts`);
const { computeTargetCellExtras, getFreshRollSeeds } = await import(`${ROOT}/src/balance/labExtras.ts`);
const { simulateBattle } = await import(`${ROOT}/src/balance/sim.ts`);
const labSeed = Number(process.env.LABSEED || 101);
const levels = (process.env.LEVELS || 'w3-l5').split(',');
const diffs = process.env.DIFFS ? process.env.DIFFS.split(',') : DIFFICULTY_ORDER;
const strip = (k: string, v: any) => (k === 'durationMs' ? undefined : v);
const pct = (x: number) => Math.round(x * 1000) / 10;
// Ramp target (docs/BALANCE-RESULTS.md): Easy 95; Normal 95 - 0.5 a step; Hard 92 - 1.5; Expert 86 - 1.5 in 70..85.
function ramp(levelId: string, diff: string): number {
  const L = LEVELS[levelId]; const w = Number(String(L.worldId).replace('w', '')); const steps = (L.num - 1) + (w - 1);
  if (diff === 'easy') return 95;
  if (diff === 'normal') return 95 - 0.5 * steps;
  if (diff === 'hard') return 92 - 1.5 * steps;
  return Math.max(70, Math.min(85, 86 - 1.5 * steps));
}
const planOut: Record<string, any> = process.env.PLANOUT && existsSync(process.env.PLANOUT) ? JSON.parse(readFileSync(process.env.PLANOUT, 'utf8')) : {};
const planIn: Record<string, any> = process.env.PLANIN ? JSON.parse(readFileSync(process.env.PLANIN, 'utf8')) : {};
for (const levelId of levels) for (const diff of diffs) {
  const t0 = performance.now();
  const acc = LT.TARGET_ACCURACY_BY_DIFF[diff];
  const seed = LR.getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LT.LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: LR.MAIN_RANDOM_PLANS,
    topK: LR.MAIN_TOP_K, refineRounds: LR.MAIN_REFINE_ROUNDS, mutationsPerPlan: LR.MAIN_MUTATIONS_PER_PLAN,
    wordRollSeeds: LT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott',
    startPlans: testPlanStarts(levelId, diff) });
  const extras = computeTargetCellExtras(LEVELS[levelId], diff, acc, r, seed);
  const hash = createHash('sha256').update(JSON.stringify(r, strip)).update(JSON.stringify(extras)).digest('hex').slice(0, 16);
  // Best plan on the same 20 fresh rolls as the Lab: income split.
  let read = 0, locks = 0, xtra = 0, kills = 0, bonus = 0;
  const seeds = getFreshRollSeeds(seed);
  const play = (plan: any, save: boolean, s: number): any => simulateBattle({ levelId, difficulty: diff, towerPlan: plan,
      readingAccuracy: acc, dt: 0.05, seed: s, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false,
      validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true,
      saveHeroPowersForFinal: save });
  const key = `${levelId}:${diff}:${labSeed}`;
  planOut[key] = { plan: r.optimal.plan, save: Boolean(r.optimal.saveHeroPowers) };
  let same = '';
  if (planIn[key]) {
    let w = 0, a = 0;
    for (const s of seeds) { const res = play(planIn[key].plan, planIn[key].save, s); if (res.win) w++; a += res.finalAnchor / res.maxAnchor; }
    same = `samePlan ${pct(w / seeds.length)}/${pct(a / seeds.length)}`;
  }
  for (const s of seeds) {
    const res: any = play(r.optimal.plan, Boolean(r.optimal.saveHeroPowers), s);
    for (const ws of res.waves) {
      read += ws.crystalsFromReading; locks += ws.crystalsFromLocks; xtra += ws.crystalsFromExtras || 0;
      kills += ws.crystalsFromKills; bonus += ws.crystalsFromWaveBonus;
    }
  }
  const n = seeds.length; const tot = read + locks + kills + bonus;
  console.log([levelId, diff, `any ${pct(r.winRateRandom)}`, `best ${pct(r.optimalWinRate)}/${pct(r.optimalAnchorPct)}`,
    `good ${pct(r.goodWinRate)}/${pct(r.goodAnchorPct)}`, `lab ${pct(r.balanceTarget.winRate)}/${pct(r.balanceTarget.anchorPct)}`,
    `ramp ${ramp(levelId, diff)}`, `fresh ${pct(extras.bestFresh.winRate)}/${pct(extras.bestFresh.anchorPct)}`,
    `readShare ${pct((read + locks) / tot)}`, `extrasShare ${pct(xtra / tot)}`,
    `perBattle read ${Math.round((read - xtra) / n)} extras ${Math.round(xtra / n)} locks ${Math.round(locks / n)} kills+bonus ${Math.round((kills + bonus) / n)}`,
    same, `plan ${r.optimal.plan.map((p: any) => p.type).join(',')}`, `sha ${hash}`].join(' | '));
  console.error(`${levelId} ${diff} ${Math.round(performance.now() - t0)}ms`);
}
if (process.env.PLANOUT) writeFileSync(process.env.PLANOUT, JSON.stringify(planOut));
