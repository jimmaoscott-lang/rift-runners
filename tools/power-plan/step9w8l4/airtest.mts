// airtest.mts [u,v]: which towers can hurt a flier and a Prism Drake. One tower alone at Level 3 (default spot: the best floor
// spot), jam off, against 8 Hornet Drones with their own jam off (a plain flier), then against 8 Prism Drakes; the camp cannot fall.
// Prints the harm done to each, and harm per crystal against the drakes. Road traps stand on the road at the west bend.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
process.env.JAM_JSON = 'null';
const L: any = await apply(root); const S: any = await import(`${root}/src/balance/sim.ts`);
const lv = L.LEVELS['w8-l4']; lv.anchor = 100000; lv.wavesByDifficulty = undefined; delete L.CREATURES.gundrone.jam;
const [u, v] = (process.argv[2] || '0.3125,0.5333').split(',').map(Number);
const run = (type: string, cr: string) => { lv.waves = [{ hp: 1, groups: [{ type: cr, count: 8, gap: 1.3 }] }]; const D = L.DEFENDERS[type];
  const pos = D.kind === 'trail' ? { u: 0.1884, v: 0.5389 } : { u, v };
  const r = S.simulateBattle({ levelId: 'w8-l4', difficulty: 'normal', towerPlan: [{ id: 't1', type, position: pos, buyBeforeWave: 1, upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }], targetMode: 'first', order: 1 }], readingAccuracy: 0, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 9999, overrideBalanceScale: 1, useHeroPowers: false });
  return [Math.round(r.combatReport.damageByWeapon[type] || 0), r.placementWarnings.length]; };
for (const t of lv.defenders) { const D = L.DEFENDERS[t]; const cost = D.cost + D.up[0] + D.up[1]; const [a, w] = run(t, 'gundrone'); const [b] = run(t, 'prismdrake');
  console.log(t.padEnd(12), String(D.damageType || '-').padEnd(9), 'plain flier', String(a).padStart(6), 'Prism Drake', String(b).padStart(6), 'per crystal', (b / cost).toFixed(2), a > 0 ? 'HITS AIR' : 'no air', b > 0 ? '' : a > 0 ? 'NOTHING TO THE DRAKE' : '', w ? 'ILLEGAL SPOT' : ''); }
