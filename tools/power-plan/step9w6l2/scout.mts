// scout.mts PLAN.json DIFF H [WAVES]: the scout report bonus in the Lab (W6-L2 brief, section 11). Fights one plan on the
// 8 report seeds under each pay rule and student habit, and prints wins, Anchor left and crystals from reading extras.
// Needs the scratch sim patch in README ("Scout bonus"): globalThis.__SCOUT = { ready, show, hide, second, policy, mem },
// all pay in word-equivalents. No __SCOUT = today's rule (2 at Ready, 1 for a right answer). Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [planPath, diff, h, waves] = process.argv.slice(2);
await apply(root, waves || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
const PAY = { ready: Number(process.env.READY || 0.75), show: Number(process.env.SHOW || 2.25), hide: Number(process.env.HIDE || 3.25), second: Number(process.env.SECOND || 1.5) };
const cases: Array<[string, any]> = [['today', null], ['never hides', { ...PAY, policy: 'show' }], ['hides, memory 0', { ...PAY, policy: 'hide', mem: 0 }],
  ['hides, memory 0.5', { ...PAY, policy: 'hide', mem: 0.5 }], ['hides, memory 1', { ...PAY, policy: 'hide', mem: 1 }]];
for (const mode of (process.env.MODES || 'speak,tap').split(',')) for (const [name, sc] of cases) {
  (globalThis as any).__SCOUT = sc;
  let wins = 0, anc = 0, extras = 0, reading = 0; const seeds = TP.TEST_PLAN_REPORT_SEEDS;
  for (const seed of seeds) {
    const r = S.simulateBattle({ levelId: 'w6-l2', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: mode, playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: Number(h) });
    if (r.win) wins++; anc += r.finalAnchor; for (const w of r.waves) { extras += w.crystalsFromExtras || 0; reading += w.crystalsFromReading || 0; }
  }
  console.log(JSON.stringify({ diff, h: Number(h), acc, mode, rule: name, wins: `${wins}/${seeds.length}`, anchorAvg: +(anc / seeds.length).toFixed(1), extras: Math.round(extras / seeds.length), reading: Math.round(reading / seeds.length) }));
}
