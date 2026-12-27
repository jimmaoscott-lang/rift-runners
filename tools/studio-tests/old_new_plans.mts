// Replays every saved plan (golden_*.json) on two builds and compares the whole battle result. Usage (Studio tsx, one process a shard):
//   old_new_plans.mts OLD_STUDIO NEW_STUDIO SHARD SHARDS [ROLLS=4]     Prints levels, battles and how many differ; exit 1 if any does.
// Every level is taken from its smallest file (the one-level files are the newer ones).
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const [o, n, sh, of, rolls] = process.argv.slice(2), here = new URL('.', import.meta.url).pathname;
const A: any = await import(o + '/src/balance/sim.ts'), B: any = await import(n + '/src/balance/sim.ts'), LA: any = await import(o + '/src/data/level1.ts'), LB: any = await import(n + '/src/data/level1.ts');
const T: any = await import(n + '/src/balance/labTypes.ts'), js = (a: any) => JSON.stringify(a);
const by: Record<string, any[]> = {};
for (const f of fs.readdirSync(here).filter(f => /^golden_.*\.json$/.test(f)).sort((a, b) => fs.statSync(here + a).size - fs.statSync(here + b).size)) { // small files (one level each) first: they are the newer ones
  const seen = new Set(Object.keys(by)); for (const g of JSON.parse(fs.readFileSync(here + f, 'utf8'))) if (!seen.has(g.levelId)) (by[g.levelId] ??= []).push(g); }
const jobs = Object.values(by).flat().filter((_, i) => i % Number(of) === Number(sh)); let k = 0, bad = 0; const lv = new Set<string>();
for (const g of jobs) { if (!LA.LEVELS[g.levelId] || !LB.LEVELS[g.levelId]) continue; lv.add(g.levelId);
  for (let i = 0; i < Number(rolls || 4); i++) { const run = (M: any) => js(M.simulateBattle({ levelId: g.levelId, difficulty: g.diff, towerPlan: JSON.parse(js(g.plan)), readingAccuracy: T.TARGET_ACCURACY_BY_DIFF[g.diff], dt: 0.05, seed: 7001 + i * 7919, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: g.save }));
    k++; if (run(A) !== run(B)) { bad++; if (bad < 5) console.log('DIFFERENT', g.levelId, g.diff, g.name, i); } } }
console.log(js({ shard: sh, levels: [...lv].sort(), battles: k, different: bad })); process.exit(bad ? 1 : 0);
