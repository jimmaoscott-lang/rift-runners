// tp_plan.mts WAVES DIFF HEALTH "Plan name,Plan name": why a fixed Test Plan wins or loses: where its towers stand, wins on
// the 8 report seeds, leaks by creature (both build orders). Lab only (stage 1b, Dec 23).
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l5/scratch';
const [waves, diff, h, names] = process.argv.slice(2);
await apply(root, waves);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
for (const d of TP.plansFor('w8-l5', diff)) if (names.split(',').includes(d.name)) for (const order of ['tall', 'wide']) {
  const plan = TP.buildTestPlan('w8-l5', d.wants, order, false, d.noUp);
  let wins = 0; const leak: any = {};
  for (const seed of TP.TEST_PLAN_REPORT_SEEDS) {
    const r = S.simulateBattle({ levelId: 'w8-l5', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: BT.TARGET_ACCURACY_BY_DIFF[diff], dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, overrideBalanceScale: Number(h) });
    if (r.win) wins++; for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count / 8;
  }
  const us = plan.map((p: any) => p.position.u), vs = plan.map((p: any) => p.position.v);
  console.log(d.name, order, `${wins}/8`, 'towers', plan.length, 'u', Math.min(...us).toFixed(2), Math.max(...us).toFixed(2), 'v', Math.min(...vs).toFixed(2), Math.max(...vs).toFixed(2), JSON.stringify(leak));
}
