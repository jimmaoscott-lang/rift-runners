// Smart-plan trial runner (Dec 13). Usage, from the Studio copy folder:
//   NEW=<studio copy> node_modules/.bin/tsx run.mts PLAN.json DIFF H1,H2,...   (env ACC overrides the difficulty's Lab accuracy; V=1 per-seed lines)
// PLAN.json is a TowerPlanItem[]: { type, position: { u, v }, buyBeforeWave, upgrades: [{ level: 2|3, buyBeforeWave } | { spec: 'a'|'b', buyBeforeWave }] }.
// Settings are Check 21's (Best known plan): 8 report seeds, words read only between rounds, buying when crystals allow, hero powers on.
import fs from 'fs';
const root = process.env.NEW!;
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const [planPath, diff, hs] = process.argv.slice(2);
const PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const probe = S.simulateBattle({ levelId: 'w4-l5', difficulty: 'easy', towerPlan: PLAN.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
const cost = PLAN.length;
console.log(JSON.stringify({ placementWarnings: probe.length, warnings: probe, towersInPlan: cost }));
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
for (const h of hs.split(',').map(Number)) {
  let wins = 0, anc = 0, waves = 0, built = 0, ups = 0; const leak: Record<string, number> = {}; const kills: Record<string, number> = {};
  for (const seed of TP.TEST_PLAN_REPORT_SEEDS) {
    const r = S.simulateBattle({ levelId: 'w4-l5', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
    if (r.win) wins++; anc += r.finalAnchor; waves += r.waves.length;
    built += r.waves.reduce((a: number, w: any) => a + (w.defendersBuilt || 0), 0); ups += r.waves.reduce((a: number, w: any) => a + (w.upgradesBought || 0), 0);
    for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count;
    for (const [k, v] of Object.entries<any>(r.combatReport.killsByWeapon)) kills[k] = (kills[k] || 0) + v;
    if (process.env.V) console.log(JSON.stringify({ seed, win: r.win, anchor: r.finalAnchor, waves: r.waves.map((w: any) => [w.wave, w.anchorAfter, w.crystalsFromReading, w.crystalsSpent, w.defendersBuilt, w.upgradesBought]) }));
  }
  const n = TP.TEST_PLAN_REPORT_SEEDS.length;
  console.log(JSON.stringify({ diff, h, acc, wins: `${wins}/${n}`, anchorAvg: +(anc / n).toFixed(1), wavesAvg: +(waves / n).toFixed(1), towersBuiltAvg: +(built / n).toFixed(1), upgradesAvg: +(ups / n).toFixed(1), leaksPerRun: Object.fromEntries(Object.entries(leak).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(v / n).toFixed(1)])), kills }));
}
