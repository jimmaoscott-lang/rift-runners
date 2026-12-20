// legal_spots.mts: lists legal trap points along each road (Spike Pit test) and legal tower spots on a 0.02 grid for the
// scratch W6-L4 on the traced map. Writes results/s2/legal.json. Stage 2 (Dec 18, 2026). Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
await apply(root, './waves_traced.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const lv = L.LEVELS['w6-l4'];
const ok = (type: string, u: number, v: number) => S.simulateBattle({ levelId: 'w6-l4', difficulty: 'easy', towerPlan: [{ id: 'x', type, position: { u, v }, buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: 1 }], readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings.length === 0;
const paths: number[][][] = [lv.pathUv, ...(lv.extraPathsUv || [])];
const traps: any[] = [];
paths.forEach((p, pi) => { for (let i = 1; i < p.length; i++) { const n = Math.ceil(Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]) / 0.01); for (let k = 0; k < n; k++) { const u = +(p[i - 1][0] + (p[i][0] - p[i - 1][0]) * k / n).toFixed(4), v = +(p[i - 1][1] + (p[i][1] - p[i - 1][1]) * k / n).toFixed(4); if (ok('spike', u, v)) traps.push({ pi, u, v }); } } });
const towers: any[] = [];
for (let u = 0.02; u < 0.99; u += 0.02) for (let v = 0.03; v < 0.99; v += 0.03) { const uu = +u.toFixed(3), vv = +v.toFixed(3); if (ok('prism', uu, vv)) towers.push([uu, vv]); }
fs.writeFileSync('results/s2/legal.json', JSON.stringify({ traps, towers }));
console.log('traps', traps.length, 'towers', towers.length);
console.log(JSON.stringify(paths.map((p) => p.map((q) => q.map((x) => +x.toFixed(3))))));
