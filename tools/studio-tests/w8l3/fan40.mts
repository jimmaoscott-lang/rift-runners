// S-483: the third Null Swarm of a split hydra stands beside the other two, not on top of one. Wins on 40 fresh rolls before and after.
// Usage (Studio tsx): fan40.mts STUDIO_BEFORE STUDIO_AFTER PLAN DIFFICULTY    (PLAN = A, A_hard, B, C or E; both copies through S-485)
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const [o, n, k, d] = process.argv.slice(2), D = new URL('../../power-plan/step9w8l3/smart/', import.meta.url).pathname, plan = JSON.parse(fs.readFileSync(D + k + '_traced.json', 'utf8'));
const T: any = await import(n + '/src/balance/labTypes.ts'), out: number[] = [];
for (const r of [o, n]) { const M: any = await import(r + '/src/balance/sim.ts'); let w = 0; for (let s = 0; s < 40; s++) if (M.simulateBattle({ levelId: 'w8-l3', difficulty: d, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: d === 'expert' ? 0.95 : T.TARGET_ACCURACY_BY_DIFF[d], dt: 0.05, seed: 7001 + s * 13, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false }).win) w++; out.push(w); }
console.log(`${k} ${d}: ${out[0]} of 40 before, ${out[1]} after`);
