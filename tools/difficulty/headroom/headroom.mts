// headroom.mts LEVEL DIFF PLAN.json[,PLAN2.json...]: how much harder a level's creatures could be before its best saved plan
// stops winning (Dec 26, Test 205). Fights the level as the game file has it (ROOT = a scratch copy of the Studio src).
// For each plan: wins and Anchor left on the fresh rolls at the level's own health times each step in MULTS.
// Env: ACC (default the Lab's reader for DIFF), N (rolls, default 16), MULTS (default 1,1.15,1.3,1.45,1.6,1.8,2).
// Prints one JSON line per plan. "half" is the step where wins fall to half of the rolls (straight line between steps).
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, diff, plans] = process.argv.slice(2);
const S: any = await import(`${root}/src/balance/sim.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const lv = L.LEVELS[levelId];
const own = Number(process.env.H || lv.balance?.[diff]);
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
const n = Number(process.env.N || 16);
const seeds = Array.from({ length: n }, (_, i) => 3000 + 7 * i);
const mults = (process.env.MULTS || '1,1.15,1.3,1.45,1.6,1.8,2').split(',').map(Number);
for (const p of plans.split(',')) {
  const PLAN = JSON.parse(fs.readFileSync(p, 'utf8'));
  const row: any[] = []; let warn = 0;
  for (const m of mults) {
    let wins = 0, anc = 0;
    for (const seed of seeds) {
      const r = S.simulateBattle({ levelId, difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: +(own * m).toFixed(4) });
      if (r.win) wins++; anc += r.finalAnchor; warn = Math.max(warn, (r.placementWarnings || []).length);
    }
    row.push([m, wins, +(anc / n).toFixed(1)]);
    if (wins === 0) break;
  }
  let half: number | null = null;
  for (let i = 1; i < row.length; i++) if (row[i - 1][1] >= n / 2 && row[i][1] < n / 2) half = +(row[i - 1][0] + (row[i][0] - row[i - 1][0]) * (row[i - 1][1] - n / 2) / (row[i - 1][1] - row[i][1])).toFixed(2);
  console.log(JSON.stringify({ levelId, diff, own, acc, n, plan: p.split('/').slice(-3).join('/'), warn, half, row }));
}
