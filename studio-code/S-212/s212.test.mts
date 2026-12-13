// S-212 check. Usage from a Studio copy: NEW=<studio copy> node_modules/.bin/tsx s212.test.mts
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const BT: any = await import(`${process.env.NEW}/src/balance/labTypes.ts`);
const S: any = await import(`${process.env.NEW}/src/balance/sim.ts`);
const TP: any = await import(`${process.env.NEW}/src/balance/testPlans.ts`);
const K: any = await import(`${process.env.NEW}/src/balance/bestKnownPlans.ts`);
let pass = 0, fail = 0;
const ok = (name: string, c: boolean, info = '') => { c ? pass++ : fail++; console.log(`${c ? 'PASS' : 'FAIL'} ${name} ${info}`); };
const b = L.LEVELS['w4-l5'].balance;
ok('W4-L5 health', JSON.stringify(b) === JSON.stringify({ easy: 0.06, normal: 0.16, hard: 0.14, expert: 0.18 }), JSON.stringify(b));
ok('W4-L4 health unchanged', JSON.stringify(L.LEVELS['w4-l4'].balance) === JSON.stringify({ easy: 0.16, normal: 0.3, hard: 0.28, expert: 0.3 }), JSON.stringify(L.LEVELS['w4-l4'].balance));
ok('Lab Expert reads 95%', BT.TARGET_ACCURACY_BY_DIFF.expert === 0.95);
ok('Lab Easy, Normal, Hard unchanged', BT.TARGET_ACCURACY_BY_DIFF.easy === 0.4 && BT.TARGET_ACCURACY_BY_DIFF.normal === 0.6 && BT.TARGET_ACCURACY_BY_DIFF.hard === 0.8);
ok('Lab columns 40 60 80 95', JSON.stringify(BT.LAB_ACCURACIES) === '[0.4,0.6,0.8,0.95]');
ok('Expert column keeps index 3 (same seeds)', BT.LAB_ACCURACIES.indexOf(BT.TARGET_ACCURACY_BY_DIFF.expert) === 3);
ok('Every target is a Lab column', ['easy', 'normal', 'hard', 'expert'].every((d) => BT.LAB_ACCURACIES.includes(BT.TARGET_ACCURACY_BY_DIFF[d])));
ok('Robot version v3.2', BT.LAB_ROBOT_VERSION.startsWith('v3.2'), BT.LAB_ROBOT_VERSION);
// Mr. Scott's saved plan (check 21 settings) at W4-L5 Expert, own health, Lab Expert accuracy. Tested: 3 of 8, Anchor 3.0.
const saved = K.BEST_KNOWN_PLANS.find((p: any) => p.levelId === 'w4-l5' && p.difficulty === 'expert');
let wins = 0, anc = 0;
for (const seed of TP.TEST_PLAN_REPORT_SEEDS) {
  const r = S.simulateBattle({ levelId: 'w4-l5', difficulty: 'expert', towerPlan: JSON.parse(JSON.stringify(saved.plan)), readingAccuracy: BT.TARGET_ACCURACY_BY_DIFF.expert, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  if (r.win) wins++; anc += r.finalAnchor;
}
ok('Saved plan at Expert 0.18, 95% reader: 3 of 8, Anchor 3.0', wins === 3 && Math.abs(anc / 8 - 3) < 0.05, `${wins}/8 anchor ${(anc / 8).toFixed(1)}`);
console.log(`${pass} passed, ${fail} failed`);
if (fail) process.exit(1);
