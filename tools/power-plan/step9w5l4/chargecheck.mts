// chargecheck.mts: checks the Lab charge rule and the Shock Trap stun on the sketch (road A only, one Rock Charger,
// Easy health scale 0.25, reader 100%). Prints how long the charger takes to reach the Anchor, how many sprints it
// started and how many a stun or hold ended. Env CH_* as in the scratch patch. Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const wf = '/tmp/claude-0/cc_waves.json';
fs.mkdirSync('/tmp/claude-0', { recursive: true });
fs.writeFileSync(wf, JSON.stringify({ waves: [{ hp: Number(process.env.HP || 1), groups: [{ type: process.env.CR || 'rockcharger', count: 1, gap: 1, path: 0 }] }], wavesEasy: null, start: 5000 }));
await apply(root, wf);
const S: any = await import(`${root}/src/balance/sim.ts`);
const T = (type: string, u: number, v: number, level = 1) => ({ type, position: { u, v }, buyBeforeWave: 1, upgrades: level > 1 ? [{ level: 2, buyBeforeWave: 1 }, ...(level > 2 ? [{ level: 3, buyBeforeWave: 1 }] : [])] : [] });
const cases: Record<string, any[]> = {
  none: [],
  archer_run: [T('archer', 0.37, 0.25)],
  archer_run_x2: [T('archer', 0.37, 0.25), T('archer', 0.37, 0.42)],
  trap_only: [T('shocktrap', 0.39, 0.40)],
  archer_and_trap: [T('archer', 0.33, 0.40), T('shocktrap', 0.39, 0.40)],
  archer_only: [T('archer', 0.33, 0.40)],
  at_late: [T('archer', 0.33, 0.40), T('shocktrap', 0.27, 0.60)],
  at_mid: [T('archer', 0.33, 0.40), T('shocktrap', 0.375, 0.2749)],
  t35: [T('archer', 0.33, 0.40), T('shocktrap', 0.39, 0.35)],
  t45: [T('archer', 0.33, 0.40), T('shocktrap', 0.39, 0.45)],
  t45n: [T('shocktrap', 0.39, 0.45)],
  archer_switchback: [T('archer', 0.23, 0.65)],
};
for (const [name, plan] of Object.entries(cases)) {
  (globalThis as any).__chg = 0; (globalThis as any).__stop = 0;
  const r = S.simulateBattle({ levelId: 'w5-l4', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: 1, dt: 0.05, seed: 1, maxWaves: 1, validatePlacement: true, useHeroPowers: false, overrideBalanceScale: Number(process.env.H || 1) });
  console.log(JSON.stringify({ name, warn: r.placementWarnings, sec: r.waves[0]?.durationSec, leaked: Object.values<any>(r.leakedByType).reduce((a, v) => a + v.count, 0), kills: r.waves[0]?.kills, sprints: (globalThis as any).__chg, stopped: (globalThis as any).__stop }));
}
