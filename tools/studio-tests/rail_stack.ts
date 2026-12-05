// Runs hand-made Rail stack plans on W3-L3 through the Lab sim with the robot's settings.
// env: RAIL_STEP (extra cost per Rail already on field), RAIL_STEP_MODE (add|pct), RAIL_FALLOFF (pierce mult per creature), DIFF, BAL, ACC
import { simulateBattle } from './scratch/src/balance/sim';
import { LEVELS } from './scratch/src/data/level1';
const G: any = globalThis;
const step = Number(process.env.RAIL_STEP || 0);
if (step) G.__railCost = (t: string, n: number, c: number) => t === 'rail' ? (process.env.RAIL_STEP_MODE === 'pct' ? Math.round(c * (1 + step * n)) : c + step * n) : c;
if (process.env.RAIL_FALLOFF) G.__railFalloff = Number(process.env.RAIL_FALLOFF);
const diff = (process.env.DIFF || 'expert') as any;
const acc = Number(process.env.ACC || 1.0);
const bal = process.env.BAL ? Number(process.env.BAL) : undefined;
const spot: Record<string, [number, number]> = {
  'tw-2': [0.169, 0.274], 'tw-3': [0.237, 0.186], 'tw-4': [0.219, 0.292], 'tw-5': [0.292, 0.224],
  'tw-6': [0.430, 0.407], 'tw-7': [0.457, 0.296], 'tw-9': [0.494, 0.398], 'tw-11': [0.531, 0.362],
  'tw-44': [0.466, 0.482], 'tw-45': [0.504, 0.471], 'tw-12': [0.515, 0.216], 'tw-13': [0.568, 0.274],
  'tw-51': [0.751, 0.298], 'tw-33': [0.744, 0.525], 'tw-36': [0.702, 0.539], 'tw-52': [0.717, 0.344],
};
let order = 0;
const rail = (id: string, w: number) => ({ type: 'rail', position: { u: spot[id][0], v: spot[id][1] }, buyBeforeWave: w, order: order++, targetMode: 'strong',
  upgrades: [{ level: 2, buyBeforeWave: w, order: order++ }, { level: 3, buyBeforeWave: w, order: order++ }, { spec: 'a', buyBeforeWave: w, order: order++ }] });
const foam = (id: string, w: number, spec?: 'a' | 'b') => ({ type: 'foam', position: { u: spot[id][0], v: spot[id][1] }, buyBeforeWave: w, order: order++, targetMode: 'first',
  upgrades: spec ? [{ level: 2, buyBeforeWave: w + 2, order: order++ }, { level: 3, buyBeforeWave: w + 3, order: order++ }, { spec, buyBeforeWave: w + 4, order: order++ }] : undefined });
const plans: Record<string, any[]> = {
  // Mr. Scott's Dec 3 build: foam by the Rift, Piercing Rails where bridge 1 meets the center spire, two more by the Rift later
  his: (() => { order = 0; return [foam('tw-4', 1), rail('tw-7', 1), rail('tw-9', 2), rail('tw-6', 3), rail('tw-11', 4), rail('tw-5', 6), rail('tw-2', 7)]; })(),
  // Rails only: 6 Piercing Rails, nothing else
  wall6: (() => { order = 0; return [rail('tw-7', 1), rail('tw-9', 2), rail('tw-6', 3), rail('tw-11', 4), rail('tw-5', 5), rail('tw-2', 6)]; })(),
  wall8: (() => { order = 0; return [rail('tw-7', 1), rail('tw-9', 2), rail('tw-6', 3), rail('tw-11', 4), rail('tw-5', 5), rail('tw-2', 5), rail('tw-12', 6), rail('tw-13', 6)]; })(),
  rail3: (() => { order = 0; return [rail('tw-7', 1), rail('tw-9', 2), rail('tw-6', 3)]; })(),
  rail3f: (() => { order = 0; return [foam('tw-4', 1), rail('tw-7', 1), rail('tw-9', 2), rail('tw-6', 3)]; })(),
  // One Rail: a single Piercing Rail plus foam (to check one Rail still feels strong in a mixed plan)
  one: (() => { order = 0; return [rail('tw-7', 1), foam('tw-4', 1, 'a')]; })(),
};
const seeds = (process.env.SEEDS || '1,2,3,4,5,6,7,8').split(',').map(Number);
const names = (process.env.PLANS || 'his,wall6').split(',');
for (const n of names) {
  let w = 0, a = 0; const rows: string[] = [];
  for (const sd of seeds) {
    const r: any = simulateBattle({ levelId: 'w3-l3' as any, difficulty: diff, towerPlan: plans[n] as any, readingAccuracy: acc, seed: sd, dt: 0.05,
      readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, overrideBalanceScale: bal,
      useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false } as any);
    w += r.win ? 1 : 0; a += r.finalAnchor / r.maxAnchor;
    rows.push(`${sd}:${r.win ? 'W' : 'L'}${r.finalAnchor}`);
    if (process.env.V && sd === seeds[0]) console.log(JSON.stringify(r.placementWarnings?.slice(0, 5)), r.waves?.map((x: any) => `${x.wave}:${x.anchorAfter}/${x.defendersBuilt}+${x.upgradesBought}`).join(' '));
  }
  console.log(`${process.env.TAG || 'base'} ${diff} ${n}: win ${Math.round(100 * w / seeds.length)}% anchor ${Math.round(100 * a / seeds.length)}% | ${rows.join(' ')}`);
}
