// solo.mts u,v TYPE[:spec] ...: one tower alone at (u,v) with Level 3 (and a specialty when named), all bought before Wave 1,
// on Normal at health H (default 0.34), 7 waves, 3 seeds. Prints the harm it did, harm per crystal spent and how many waves the
// battle lasted (a tower alone loses early; one that holds longer meets more creatures). Env STAR_JSON etc., ANCHOR=n (a camp that
// can take n hits, so every tower meets all seven waves).
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l5/scratch';
const L: any = await apply(root, process.env.WAVES || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
if (process.env.ANCHOR) L.LEVELS['w8-l5'].anchor = Number(process.env.ANCHOR);
const [uv, ...types] = process.argv.slice(2); const [u, v] = uv.split(',').map(Number);
for (const ts of types) {
  const [type, spec] = ts.split(':'); const D = L.DEFENDERS[type];
  const ups: any[] = [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }]; if (spec) ups.push({ spec, buyBeforeWave: 1 });
  const cost = D.cost + D.up[0] + D.up[1] + (spec ? D.spec[spec].cost : 0);
  let dmg = 0; const by: Record<string, number> = {}; let warn = 0; let wv = 0;
  for (const seed of [1, 2, 3]) {
    const r = S.simulateBattle({ levelId: 'w8-l5', difficulty: 'normal', towerPlan: [{ id: 't1', type, position: { u, v }, buyBeforeWave: 1, upgrades: ups, targetMode: 'first', order: 1 }], readingAccuracy: 0, seed, maxWaves: 7, validatePlacement: true, overrideStartCrystals: 5000, overrideBalanceScale: Number(process.env.H || 0.34), useHeroPowers: false });
    dmg += (r.combatReport.damageByWeapon[type] || 0) / 3; wv += r.waves.length / 3; warn += r.placementWarnings.length;
    for (const [k, x] of Object.entries<number>(r.combatReport.killsByWeapon || {})) by[k] = (by[k] || 0) + x / 3;
  }
  console.log(ts.padEnd(16), 'cost', String(cost).padStart(5), 'harm', String(Math.round(dmg)).padStart(6), 'per crystal', (dmg / cost).toFixed(2), 'kills', Math.round(by[type] || 0), 'waves played', wv.toFixed(1), warn ? 'ILLEGAL SPOT' : '');
}
