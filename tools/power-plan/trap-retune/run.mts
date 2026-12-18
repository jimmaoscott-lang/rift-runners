// run.mts LEVEL PLAN.json DIFF [h1,h2,...]: one hand plan on a scratch copy of the built Studio (env ROOT), with the
// Lab's Check 21 settings. Health defaults to the level's own. Env: ACC (reader; Expert is judged at 0.95),
// TS, STUN, NOAIR (see applyPatch), SEEDS=a,b,... (default 1..10), PATCH=file.json (tower number overrides, merged into DEFENDERS: {tower:{cost,up,
// levels:[{..},..],spec:{a:{..},b:{..}}}}), LIMITS='{"spike":1}' (field limits), V=1 per-seed lines. Lab only.
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, planPath, diff, hs] = process.argv.slice(2);
const L1: any = await import(`${root}/src/data/level1.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
import { applyPatch } from './patch.mts';
applyPatch(L1, S, levelId);
const PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const TRAPS = ['spike', 'fog', 'shocktrap'];
const probe = S.simulateBattle({ levelId, difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(PLAN.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
if (probe.length) console.log(JSON.stringify({ placementWarnings: probe }));
const acc = Number(process.env.ACC || BT.TARGET_ACCURACY_BY_DIFF[diff]);
const seeds = process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const level = L1.LEVELS[levelId];
for (const h of (hs ? hs.split(',').map(Number) : [level.balance[diff]])) {
  let wins = 0, anc = 0; const dmg: Record<string, number> = {}; const kills: Record<string, number> = {}; const leak: Record<string, number> = {};
  for (const seed of seeds) {
    const r = S.simulateBattle({ levelId, difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
    if (r.win) wins++; anc += r.finalAnchor;
    for (const [k, v] of Object.entries<any>(r.combatReport.damageByWeapon || {})) dmg[k] = (dmg[k] || 0) + v;
    for (const [k, v] of Object.entries<any>(r.combatReport.killsByWeapon || {})) kills[k] = (kills[k] || 0) + v;
    for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count;
    if (process.env.V) console.log(JSON.stringify({ seed, win: r.win, anchor: r.finalAnchor, waves: r.waves.map((w: any) => [w.wave, w.anchorAfter]) }));
  }
  const n = seeds.length, td = Object.values(dmg).reduce((a, b) => a + b, 0) || 1, tk = Object.values(kills).reduce((a, b) => a + b, 0) || 1;
  const share = (o: Record<string, number>, t: number) => Object.fromEntries(Object.entries(o).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, Math.round(100 * v / t)]));
  const trapShare = (o: Record<string, number>, t: number) => Math.round(100 * TRAPS.reduce((a, k) => a + (o[k] || 0), 0) / t);
  console.log(JSON.stringify({ levelId, diff, h, acc, wins: `${wins}/${n}`, anchorAvg: +(anc / n).toFixed(1), trapKillPct: trapShare(kills, tk), trapDmgPct: trapShare(dmg, td), kills: share(kills, tk), dmg: share(dmg, td), leaksPerRun: Object.fromEntries(Object.entries(leak).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(v / n).toFixed(1)])) }));
}
