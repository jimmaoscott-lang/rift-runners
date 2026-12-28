// airtest.mts [u,v]: which towers can hurt a flier and a Prism Drake. One tower alone at Level 3 (default spot: the best floor
// spot), jam off, against 8 Hornet Drones with their own jam off (a Champion), then against 8 Prism Drakes; the camp cannot fall.
// Prints the harm done to each, and harm per crystal against the drakes. Road traps stand on the road at the west bend.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l5/scratch';
process.env.JAM_JSON = 'null';
const L: any = await apply(root); const S: any = await import(`${root}/src/balance/sim.ts`);
const lv = L.LEVELS['w8-l5']; lv.anchor = 100000; lv.wavesByDifficulty = undefined; delete L.CREATURES.gundrone.jam;
const [u, v] = (process.argv[2] || '0.35,0.42').split(',').map(Number);
const run = (type: string, cr: string) => { lv.waves = [{ hp: 1, groups: [{ type: cr, count: 5, gap: 1.6, path: 0 }] }]; const D = L.DEFENDERS[type];
  const pos = D.kind === 'trail' ? { u: 0.3125, v: 0.47 } : { u, v };
  const r = S.simulateBattle({ levelId: 'w8-l5', difficulty: 'normal', towerPlan: [{ id: 't1', type, position: pos, buyBeforeWave: 1, upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }], targetMode: 'first', order: 1 }], readingAccuracy: 0, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 9999, overrideBalanceScale: 1, useHeroPowers: false });
  return [Math.round(r.combatReport.damageByWeapon[type] || 0), r.placementWarnings.length]; };
for (const t of lv.defenders) { const D = L.DEFENDERS[t]; const cost = D.cost + D.up[0] + D.up[1]; const [a, w] = run(t, 'riftchampion'); const [b] = run(t, 'mirrorknight');
  console.log(t.padEnd(12), String(D.damageType || '-').padEnd(9), 'Champion', String(a).padStart(6), 'Mirror Knight', String(b).padStart(6), 'per crystal', (a / cost).toFixed(2), a > 0 ? '' : 'no air', b > 0 ? '' : a > 0 ? 'NOTHING TO THE DRAKE' : '', w ? 'ILLEGAL SPOT' : ''); }
