// replay.mts PLAN.json LEVEL DIFF MODE NSEEDS LABEL : one fixed plan on the built level (nothing overridden), Check 21 settings as in
// tools/power-plan/step9w5l2/built.mts. Seeds: the Lab's TEST_PLAN_REPORT_SEEDS (8) when NSEEDS=8, else 1001..1000+NSEEDS.
// env ROOT, TAG, ACC (default the Lab accuracy for the difficulty: hard 0.8, expert 0.95). H=scale overrides health.
import * as fs from 'fs';
const root = process.env.ROOT!;
const [planPath, levelId, diff, mode, nS, label] = process.argv.slice(2);
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const warn = S.simulateBattle({ levelId, difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(PLAN.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
const n = Number(nS);
const seeds = n === 8 ? [...TP.TEST_PLAN_REPORT_SEEDS] : Array.from({ length: n }, (_, i) => 1001 + i);
const own = L.LEVELS[levelId].balance[diff];
const hs = process.env.HMULT ? process.env.HMULT.split(',').map((x) => +(own * Number(x)).toFixed(4)) : (process.env.H || String(own)).split(',').map(Number);
for (const h of hs) {
let wins = 0, anc = 0, read = 0, locks = 0, kills = 0, bonus = 0, words = 0, wavesRun = 0, r3 = 0, spent = 0, maxA = 0;
for (const seed of seeds) {
  const r = S.simulateBattle({ levelId, difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: mode, playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
  if (r.win) wins++; anc += r.finalAnchor; maxA = r.maxAnchor; words += r.totalWordsRead; wavesRun += r.waves.length;
  for (const w of r.waves) { read += w.crystalsFromReading; locks += w.crystalsFromLocks; kills += w.crystalsFromKills; bonus += w.crystalsFromWaveBonus; spent += w.crystalsSpent; if (w.wave <= 3) r3 += w.crystalsFromReading + w.crystalsFromLocks; }
}
const m = (x: number, d = 1) => +(x / seeds.length).toFixed(d);
console.log(JSON.stringify({ tag: process.env.TAG, label, levelId, diff, mode, acc, h, n: seeds.length, warnings: warn.length, wins, anchor: m(anc), maxAnchor: maxA,
  read: m(read, 0), locks: m(locks, 0), kills: m(kills, 0), waveBonus: m(bonus, 0), total: m(read + locks + kills + bonus, 0), readFirst3: m(r3, 0), words: m(words), wavesRun: m(wavesRun, 2), spent: m(spent, 0) }));
}
