// S-460 test: the Lab pays a Mega Forge the game's flat bonus. Env BASE = Studio src before S-460, NEW = after.
// Usage: BASE=/path/studio NEW=/path/tested tsx s460.test.mts [PLAN.json for w8-l1]
import * as fs from 'fs';
const B: any = await import(`${process.env.BASE}/src/balance/sim.ts`);
const N: any = await import(`${process.env.NEW}/src/balance/sim.ts`);
const NL: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const NT: any = await import(`${process.env.NEW}/src/balance/labTypes.ts`);
let pass = 0, n = 0; const ck = (name: string, ok: boolean, extra?: any) => { n++; if (ok) pass++; console.log(ok ? 'PASS' : 'FAIL', name, ok ? '' : JSON.stringify(extra)); };
const run = (S: any, levelId: string, difficulty: string, acc: number, seed: number, plan: any[] = [], start?: number) => S.simulateBattle({ ...(start === undefined ? {} : { overrideStartCrystals: start }), levelId, difficulty, towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true });
const key = (r: any) => JSON.stringify([r.win, r.finalAnchor, r.megaForges, r.waves.map((w: any) => [w.crystalsFromReading, w.crystalsAfter, w.anchorAfter])]);
// 1. Worlds 1 to 3: nothing moves
let same = true; const moved: string[] = [];
for (const id of ['w1-l1', 'w2-l4', 'w3-l2', 'w3-l6']) for (const d of ['normal', 'expert']) for (const seed of [101, 202]) { if (key(run(B, id, d, d === 'expert' ? 0.95 : 0.6, seed)) !== key(run(N, id, d, d === 'expert' ? 0.95 : 0.6, seed))) { same = false; moved.push(`${id} ${d} ${seed}`); } }
ck('Worlds 1 to 3: every battle is the same as before (16 battles)', same, moved);
// 2. World 8, a reader who never misses, no towers: Wave 2's reading holds the first Mega Forge (word 8)
const b = run(B, 'w8-l1', 'hard', 1, 101, [], 0), a = run(N, 'w8-l1', 'hard', 1, 101, [], 0); // 0 start crystals keeps the Forge under the 1,000 limit
const scale = Math.pow(1.15, 5);
ck('World 8, Wave 1 (7 words, no Mega Forge): the same reading pay', b.waves[0].crystalsFromReading === a.waves[0].crystalsFromReading, [b.waves[0].crystalsFromReading, a.waves[0].crystalsFromReading]);
const d2 = b.waves[1].crystalsFromReading - a.waves[1].crystalsFromReading;
ck('World 8, Wave 2 (the first Mega Forge): 115 for the bonus, where it was 231', Math.abs(d2 - (Math.round(115 * scale) - 115)) <= 1, { before: b.waves[1].crystalsFromReading, after: a.waves[1].crystalsFromReading, d2 });
// 3. the pay of that word is the game's: Math.round(base x scale) + 115
const L = NL.LEVELS['w8-l1']; const sp = Math.round(18 * scale), ru = Math.round(25 * scale);
ck('reading pay scale for World 8 is the game\'s (speak 36, rune 50)', sp === 36 && ru === 50 && L.worldId === 'w8', [sp, ru]);
ck('robot version raised', /v3\.3 \(S-460/.test(NT.LAB_ROBOT_VERSION), NT.LAB_ROBOT_VERSION);
if (process.argv[2]) { const P = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); let wb = 0, wa = 0; for (let i = 0; i < 16; i++) { if (run(B, 'w8-l1', 'expert', 0.95, 3000 + 7 * i, P).win) wb++; if (run(N, 'w8-l1', 'expert', 0.95, 3000 + 7 * i, P).win) wa++; } console.log(`plan on Expert, 16 rolls: ${wb} wins before, ${wa} after`); }
console.log(`${pass} of ${n}`);
