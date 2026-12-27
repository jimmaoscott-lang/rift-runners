// The built level against the Lab draft it came from: same plan, same roll, same result.
// Usage (Studio tsx): built_vs_draft.mts LAB_COPY BUILT_COPY   (LAB_COPY = Studio with the patch_scratch.sh and ground.py on it, with the traced ground)
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const [lab, built] = process.argv.slice(2), D = new URL('../../power-plan/step9w8l4/', import.meta.url).pathname;
process.env.MAP = './map_traced.json'; const { apply } = await import(D + 'setup.mts'); const LA: any = await apply(lab, D + 'waves_traced.json');
const LB: any = await import(built + '/src/data/level1.ts'); for (const k of ['vowels', 'realWords', 'runes', 'lockGroups', 'minWaves']) LA.LEVELS['w8-l4'][k] = LB.LEVELS['w8-l4'][k]; // the draft had Hydra Pools words
const SA: any = await import(lab + '/src/balance/sim.ts'), SB: any = await import(built + '/src/balance/sim.ts'), T: any = await import(built + '/src/balance/labTypes.ts');
let n = 0, bad = 0; const win: any = {};
for (const k of (process.env.PLANS || 'A,B,C,E').split(',')) for (const d of ['easy', 'normal', 'hard', 'expert']) for (const seed of [101, 202, 303, 404]) { const plan = JSON.parse(fs.readFileSync(D + `smart/${k}_traced.json`, 'utf8'));
  const run = (M: any) => M.simulateBattle({ levelId: 'w8-l4', difficulty: d, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: d === 'expert' ? 0.95 : T.TARGET_ACCURACY_BY_DIFF[d], dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  const a = run(SA), b = run(SB); n++; if (JSON.stringify(a).replaceAll('riftleech', 'gloommoth') !== JSON.stringify(b)) { bad++; if (bad < 4) console.log('DIFFERENT', k, d, seed, a.win, b.win, a.placementWarnings?.length, b.placementWarnings?.length); } (win[k + ' ' + d] ??= [0, 0])[0] += b.win ? 1 : 0; win[k + ' ' + d][1]++; }
console.log(Object.entries(win).map(([k, v]: any) => `${k} ${v[0]}/${v[1]}`).join(', ')); console.log(`${n} battles, ${bad} different`); process.exit(bad ? 1 : 0);
