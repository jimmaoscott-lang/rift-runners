// plan.mts PLAN.json DIFF h1,h2 [WAVES]: one smart plan on the scratch W8-L4, Check 21's settings (8 report seeds, SEEDS=a,b,... replaces the 8 report seeds.
// reading between rounds, buying when crystals allow, hero powers on). ACC env overrides the Lab reading accuracy
// (Expert is judged with a 95% reader: ACC=0.95). FIX=1 moves each illegal tower to the nearest legal spot and prints
// the fixed plan. V=1 prints per-seed wave lines. Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const [planPath, diff, hs, waves] = process.argv.slice(2);
// BUILT=1 (Dec 18, World batch): fight the level as the game file has it, with no setup.
if (!process.env.BUILT) await apply(root, waves || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
// JAMSTAT=1 (W8-L4): also print the share of tower time spent stopped by Rift Leeches.
const JS: any = process.env.JAMSTAT ? await import('./jamstat.mts') : null; if (JS) JS.hook(S);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
let PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const probe = (plan: any[]) => S.simulateBattle({ levelId: 'w8-l4', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
if (process.env.FIX) {
  for (let i = 0; i < PLAN.length; i++) {
    const head = PLAN.slice(0, i + 1);
    if (probe(head).length === 0) continue;
    const t = PLAN[i]; let best: any = null;
    for (let r = 0.005; r < Number(process.env.FIXR || 0.12) && !best; r += 0.005) for (let a = 0; a < 16 && !best; a++) {
      const u = +(t.position.u + r * Math.cos(a * Math.PI / 8)).toFixed(4), v = +(t.position.v + r * 1.78 * Math.sin(a * Math.PI / 8)).toFixed(4);
      const cand = [...PLAN.slice(0, i), { ...t, position: { u, v } }];
      if (probe(cand).length === 0) best = { u, v };
    }
    if (best) PLAN[i] = { ...t, position: best };
  }
  console.log(JSON.stringify(PLAN));
}
const warn = probe(PLAN);
console.log(JSON.stringify({ placementWarnings: warn.length, warn }));
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
for (const h of hs.split(',').map(Number)) {
  if (JS) JS.reset();
  let wins = 0, anc = 0, waves = 0; const leak: Record<string, number> = {}; const dmg: Record<string, number> = {};
  for (const seed of (process.env.SEEDS ? process.env.SEEDS.split(",").map(Number) : TP.TEST_PLAN_REPORT_SEEDS)) {
    const r = S.simulateBattle({ levelId: 'w8-l4', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
    if (r.win) wins++; anc += r.finalAnchor; waves += r.waves.length;
    for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count;
    for (const [k, v] of Object.entries<any>(r.combatReport.damageByWeapon || {})) dmg[k] = (dmg[k] || 0) + (v as number);
    if (process.env.V) console.log(JSON.stringify({ seed, win: r.win, anchor: r.finalAnchor, waves: r.waves.map((w: any) => [w.wave, w.anchorAfter]) }));
  }
  if (JS) console.log(JSON.stringify({ h, stoppedShare: +(JS.J.frozenSec / (JS.J.towerSec || 1)).toFixed(3), stoppedWhileLeechNear: +(Object.values<any>(JS.J.by).reduce((a, b) => a + b.frozenIn, 0) / (Object.values<any>(JS.J.by).reduce((a, b) => a + b.leechIn, 0) || 1)).toFixed(3) }));
  const n = (process.env.SEEDS ? process.env.SEEDS.split(',').length : TP.TEST_PLAN_REPORT_SEEDS.length); const tot = Object.values(dmg).reduce((a, b) => a + b, 0) || 1;
  console.log(JSON.stringify({ diff, h, acc, wins: `${wins}/${n}`, anchorAvg: +(anc / n).toFixed(1), wavesAvg: +(waves / n).toFixed(1),
    leaksPerRun: Object.fromEntries(Object.entries(leak).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(v / n).toFixed(1)])),
    dmg: Object.fromEntries(Object.entries(dmg).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, Math.round(100 * v / tot)])) }));
}
