// jampass.mts "u,v u,v ..." : how long a tower beside the road is stopped while one pack of Rift Leeches walks the whole road.
// The pack cannot be killed (health x 200) and the camp cannot fall. Env PACK (default 5), GAPS (0.6), JAM_JSON, TYPE (archer).
// Each tower is tried alone, then all together (ALL=1 only together). Prints, per tower: seconds a leech was inside reach 8.6,
// seconds stopped in that time, and the share.
import { apply } from './setup.mts';
import { J, hook, reset } from './jamstat.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const L: any = await apply(root);
const S: any = await import(`${root}/src/balance/sim.ts`); hook(S);
const lv = L.LEVELS['w8-l4']; lv.anchor = 100000; lv.wavesByDifficulty = undefined;
lv.waves = [{ hp: 1, groups: [{ type: 'riftleech', count: Number(process.env.PACK || 5), gap: Number(process.env.GAPS || 0.6) }] }];
const spots = process.argv[2].split(' ').map((a) => a.split(',').map(Number)); const type = process.env.TYPE || 'archer';
const run = (idx: number[]) => { reset();
  S.simulateBattle({ levelId: 'w8-l4', difficulty: 'normal', towerPlan: idx.map((i) => ({ id: 't' + i, type, position: { u: spots[i][0], v: spots[i][1] }, buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i })), readingAccuracy: 0, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 200, useHeroPowers: false });
  return idx.map((i) => { const b = J.by['p' + idx.indexOf(i)] || { leechIn: 0, frozenIn: 0, frozen: 0 }; return `${spots[i].join(',')}: leech in reach ${b.leechIn.toFixed(1)} s, stopped ${b.frozenIn.toFixed(1)} s (${Math.round(100 * b.frozenIn / (b.leechIn || 1))}%), stopped in all ${b.frozen.toFixed(1)} s`; }); };
const tag = `pack ${process.env.PACK || 5} jam ${JSON.stringify(L.CREATURES.riftleech.jam)}`;
if (!process.env.ALL) for (let i = 0; i < spots.length; i++) console.log(tag, 'alone |', run([i])[0]);
if (spots.length > 1) console.log(tag, 'together |', run(spots.map((_, i) => i)).join(' | '));
