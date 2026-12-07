// Fix round 3: what the 75th-percentile ("good") plan builds and what gets past it, per seed.
// Usage: ROOT=... WORKERS=4 node diag_good.mjs LEVEL DIFF SCALE EXCLUDE(comma or -) [SEEDS]
import { Worker, isMainThread, parentPort, workerData } from 'node:worker_threads';
const ROOT = process.env.ROOT!;
const PP: any = await import(`${ROOT}/src/balance/powerPlanRunner.ts`);
const BOT: any = await import(`${ROOT}/src/balance/bot.ts`);
const SIM: any = await import(`${ROOT}/src/balance/sim.ts`);
const LR: any = await import(`${ROOT}/src/balance/labRunner.ts`);
const LT: any = await import(`${ROOT}/src/balance/labTypes.ts`);
const L1: any = await import(`${ROOT}/src/data/level1.ts`);
const TP: any = await import(`${ROOT}/src/balance/testPlans.ts`);
const PL: any = await import(`${ROOT}/src/balance/planned/plannedLevels.ts`);
const PC: any = await import(`${ROOT}/src/balance/planned/plannedCreatures.ts`);

function run(levelId: string, diff: string, scale: number, excl: string[], baseSeed: number) {
  const base = PL.PLANNED_LEVELS[levelId];
  const extraDefenders = PL.buildPowerPlanDefenders(true);
  const extraCreatures = PC.PLANNED_CREATURES;
  const level = { ...base, defenders: base.defenders.filter((d: string) => !excl.includes(d)) };
  const ctx = { level, extraDefenders, extraCreatures, powerPlanRules: true };
  const acc = LT.TARGET_ACCURACY_BY_DIFF[diff];
  const cellSeed = PP.getPowerPlanCellSeed(baseSeed, levelId, L1.DIFFICULTY_ORDER.indexOf(diff), LT.LAB_ACCURACIES.indexOf(acc));
  const r: any = BOT.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: LR.MAIN_RANDOM_PLANS,
    topK: LR.MAIN_TOP_K, refineRounds: LR.MAIN_REFINE_ROUNDS, mutationsPerPlan: LR.MAIN_MUTATIONS_PER_PLAN,
    wordRollSeeds: LT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed: cellSeed, robotMode: 'mr_scott',
    startPlans: TP.testPlanStarts(levelId, diff, ctx), overrideBalanceScale: scale, powerPlanCtx: ctx });
  const leaks: Record<string, number> = {}; const dmg: Record<string, number> = {}; let wins = 0; let lostWave: number[] = [];
  for (let i = 0; i < 5; i++) {
    const s = (((cellSeed * 2654435761 + i * 1013904223) >>> 0) || i + 1);
    const res: any = SIM.simulateBattle({ levelId, difficulty: diff, towerPlan: r.good.plan, readingAccuracy: acc, dt: 0.05, seed: s,
      readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true,
      buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: Boolean(r.good.saveHeroPowers),
      overrideBalanceScale: scale, extraLevel: level, extraDefenders, extraCreatures, powerPlanRules: true });
    if (res.win) wins++; else lostWave.push(res.wavesCleared ?? -1);
    for (const [k, v] of Object.entries(res.combatReport.leakedByCreature)) leaks[k] = (leaks[k] || 0) + (v as number);
    for (const [k, v] of Object.entries(res.combatReport.damageByWeapon)) dmg[k] = (dmg[k] || 0) + (v as number);
  }
  const tot = Object.values(dmg).reduce((a, b) => a + b, 0) || 1;
  const plan = r.good.plan.map((p: any) => p.type + ((p.upgrades || []).find((u: any) => u.spec)?.spec ? '.' + (p.upgrades || []).find((u: any) => u.spec).spec : '')).join(' ');
  return { seed: baseSeed, goodWins: wins, goodRate: r.goodWinRate, lostAt: lostWave, plan, leaks,
    dmg: Object.entries(dmg).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k, v]) => `${k} ${(100 * v / tot).toFixed(0)}`).join(', ') };
}
if (!isMainThread) {
  parentPort!.postMessage(run(workerData.l, workerData.d, workerData.s, workerData.x, workerData.seed));
} else {
  const [l, d, s, x, seedsArg] = process.argv.slice(2);
  const seeds = (seedsArg || '101,202,303,404,505,606,707,808').split(',').map(Number);
  const excl = x === '-' ? [] : x.split(',');
  const n = Number(process.env.WORKERS || 4); const out: any[] = []; let next = 0;
  await Promise.all(Array.from({ length: n }, async () => {
    while (next < seeds.length) { const seed = seeds[next++];
      out.push(await new Promise((res) => { const w = new Worker(new URL(import.meta.url), { workerData: { l, d, s: Number(s), x: excl, seed } }); w.on('message', (m) => { res(m); w.terminate(); }); })); }
  }));
  out.sort((a, b) => a.seed - b.seed);
  for (const o of out) console.log(JSON.stringify(o));
}
