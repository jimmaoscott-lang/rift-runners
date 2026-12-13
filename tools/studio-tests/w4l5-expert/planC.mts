// Mr. Scott's Expert build at dial 174 (Dec 13), as a Lab plan. Probe placement, then run Check 21's settings.
const root = process.env.NEW!;
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const { PLAN } = await import('./plan.mts');
const probe = (plan: any[]) => S.simulateBattle({ levelId: 'w4-l5', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
console.log('placement warnings:', JSON.stringify(probe(PLAN.map((t) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))));
if (process.env.PROBEONLY) process.exit(0);
const diff = process.env.DIFF || 'expert';
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
for (const h of (process.env.H || '').split(',').filter(Boolean).map(Number).concat(process.env.H ? [] : [NaN])) {
  let wins = 0, anc = 0; const leak: Record<string, number> = {}; const kills: Record<string, number> = {}; let waves = 0; let built = 0;
  for (const seed of TP.TEST_PLAN_REPORT_SEEDS) {
    const r = S.simulateBattle({ levelId: 'w4-l5', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, ...(isNaN(h) ? {} : { overrideBalanceScale: h }) });
    if (r.win) wins++; anc += r.finalAnchor; waves += r.waves.length;
    built += r.waves.reduce((a: number, w: any) => a + (w.defendersBuilt?.length ?? w.defendersBuilt ?? 0), 0);
    for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count;
    for (const [k, v] of Object.entries<any>(r.combatReport.killsByWeapon)) kills[k] = (kills[k] || 0) + v;
    if (process.env.V) console.log(JSON.stringify({ seed, win: r.win, anchor: r.finalAnchor, waves: r.waves.map((w: any) => [w.wave, w.anchorAfter, w.defendersBuilt]) }));
  }
  const n = TP.TEST_PLAN_REPORT_SEEDS.length;
  console.log(JSON.stringify({ h: isNaN(h) ? 'own' : h, acc, wins: `${wins}/${n}`, anchorAvg: +(anc / n).toFixed(1), wavesAvg: +(waves / n).toFixed(1), leaks: leak, kills }));
}
