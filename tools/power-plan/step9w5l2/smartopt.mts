// smartopt.mts PLAN.json DIFF H OUT.json: re-places a smart plan's towers on the traced map (Dec 15, stage 1b; WAVES env added at W5-L2 1b).
// Keeps the plan's towers, order, timing and upgrades; moves one tower at a time to the legal spot (0.02 grid, within
// R of where it stands) that scores best on the 8 report seeds: wins x 100 + Anchor left. Repeats until nothing improves.
// ACC env: reader accuracy (Expert 0.95). MAP env as setup.mts (use ./map_traced.json). Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [planPath, diff, hs, out] = process.argv.slice(2);
await apply(root, process.env.WAVES || './waves_v3.json');   // WAVES env (stage 1b: ./waves_draft.json)
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const R = Number(process.env.R || 0.1), h = Number(hs);
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
const probe = (plan: any[]) => S.simulateBattle({ levelId: 'w5-l2', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings.length === 0;
function score(plan: any[]) {
  let wins = 0, anc = 0;
  for (const seed of TP.TEST_PLAN_REPORT_SEEDS) {
    const r = S.simulateBattle({ levelId: 'w5-l2', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
    if (r.win) wins++; anc += r.finalAnchor;
  }
  return wins * 100 + anc / 8;
}
let P = JSON.parse(fs.readFileSync(planPath, 'utf8'));
let best = score(P); console.log('start', best.toFixed(1));
for (let pass = 0; pass < 3; pass++) {
  let any = false;
  for (let i = 0; i < P.length; i++) {
    const t = P[i];
    for (let du = -R; du <= R + 1e-9; du += 0.02) for (let dv = -R * 1.78; dv <= R * 1.78 + 1e-9; dv += 0.035) {
      const u = +(t.position.u + du).toFixed(3), v = +(t.position.v + dv).toFixed(3);
      if (u < 0.05 || u > 0.94 || v < 0.1 || v > 0.9) continue;
      const Q = P.map((x: any, k: number) => k === i ? { ...x, position: { u, v } } : x);
      if (!probe(Q)) continue;
      const s = score(Q);
      if (s > best + 0.05) { best = s; P = Q; any = true; console.log('tower', i, t.type, u, v, best.toFixed(1)); }
    }
  }
  if (!any) break;
}
fs.writeFileSync(out, JSON.stringify(P, null, 0).replace(/\},\{"type"/g, '},\n {"type"'));
console.log('best', best.toFixed(1));
