// Legal-spot checker for W4-L5. Usage: NEW=/home/claude/studio-h node_modules/.bin/tsx /home/claude/helpers/spot.mts PLAN.json
//   Prints the placement warnings for the whole plan (all towers placed together), then, for each tower that is illegal,
//   the nearest legal spot for its type given the others. Env SEARCH=type,u,v : just find the nearest legal spot for one tower against PLAN.json's towers.
import fs from 'fs';
const S: any = await import(`${process.env.NEW}/src/balance/sim.ts`);
const plan: any[] = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const flat = (p: any[]) => p.map((t) => ({ type: t.type, position: t.position, buyBeforeWave: 1, upgrades: [] }));
const probe = (p: any[]) => S.simulateBattle({ levelId: 'w4-l5', difficulty: 'easy', towerPlan: flat(p), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
function nearest(others: any[], type: string, u0: number, v0: number) {
  const c: any[] = []; for (let du = -0.12; du <= 0.12001; du += 0.005) for (let dv = -0.2; dv <= 0.2001; dv += 0.008) c.push({ u: +(u0 + du).toFixed(4), v: +(v0 + dv).toFixed(4), d: Math.hypot(du * 1600, dv * 900) });
  c.sort((a, b) => a.d - b.d); for (const p of c) if (probe([...others, { type, position: { u: p.u, v: p.v } }]).length === 0) return p; return null; }
if (process.env.SEARCH) { const [t, u, v] = process.env.SEARCH.split(','); console.log(JSON.stringify(nearest(plan, t, +u, +v))); process.exit(0); }
const w = probe(plan); console.log(JSON.stringify({ warnings: w }));
plan.forEach((t, i) => { const others = plan.filter((_, j) => j !== i); if (probe([...others, t]).length && !probe(others).length) console.log(JSON.stringify({ index: i, type: t.type, at: t.position, nearestLegal: nearest(others, t.type, t.position.u, t.position.v) })); });
