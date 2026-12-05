// Power Plan step 2 size check (Dec 5, Opus): one tower alone vs one creature stream, damage dealt per crystal.
// Creatures are made very tough (balance x200) so the whole stream walks the full trail: this measures
// throughput = damage rate x time in reach x targets hit, at full investment (Level 3 + specialty).
// Usage: tsx size.ts LEVEL CREATURE COUNT GAP TOWERS(comma)   env FIX=D K=1, DEFMOD as in w4x.ts
import { applyFix } from './fix';
applyFix();
import { LEVELS, DEFENDERS, CREATURES } from './scratch/src/data/level1';
import { simulateBattle, __Sim } from './scratch/src/balance/sim';
import { samplePlacementSpots } from './scratch/src/balance/bot';
for (const m of (process.env.DEFMOD || '').split(',').filter(Boolean)) { const [k, v] = m.split('='); const [c, f, g, h] = k.split('.');
  const d: any = (DEFENDERS as any)[c]; if (f === 'L') d.levels[Number(g)][h] = Number(v); else if (f === 'S') d.spec[g].stats[h] = Number(v); else d[f] = Number(v); }
let DMG = 0;
const P: any = (__Sim as any).prototype; const orig = P.damageCreature;
P.damageCreature = function (cr: any, ...a: any[]) { const b = cr.hp; const r = orig.call(this, cr, ...a); DMG += Math.max(0, b - Math.max(cr.hp, 0)); return r; };
const [lid, crType, count, gap, towers] = process.argv.slice(2);
const L: any = (LEVELS as any)[lid]; (CREATURES as any)[crType].anchor = 0;
L.waves = [{ hp: 1, groups: [{ type: crType, count: Number(count), gap: Number(gap) }] }]; L.minWaves = 1; L.wavesByDifficulty = undefined;
L.defenders = [...new Set([...L.defenders, ...towers.split(',')])];
const spots = samplePlacementSpots(lid as any, 70);
const fp = Boolean(L.freePlacement ?? true);
const out: any = {};
for (const t of towers.split(',')) {
  const d: any = (DEFENDERS as any)[t];
  for (const sp of ['a', 'b', null] as const) {
    const cost = d.cost + d.up[0] + d.up[1] + (sp ? d.spec[sp].cost : 0);
    let best = 0, bestSpot = '';
    for (const s of spots) {
      if ((d.kind === 'trail') !== (s.kind === 'trail')) continue;
      DMG = 0;
      const r = simulateBattle({ levelId: lid as any, difficulty: 'normal', readingAccuracy: 1, seed: 1, overrideBalanceScale: 200, overrideStartCrystals: 5000,
        useHeroPowers: false, maxWaves: 1, maxWaveDuration: 240,
        towerPlan: [{ type: t as any, position: s.padId && !fp ? s.padId : { u: s.u, v: s.v }, buyBeforeWave: 1,
          upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }, ...(sp ? [{ spec: sp, buyBeforeWave: 1 }] : [])] as any }] } as any);
      if (r.placementWarnings.length) continue;
      if (DMG > best) { best = DMG; bestSpot = s.id; }
    }
    out[`${t}${sp ? '.' + sp : '.L3'}`] = { dmg: Math.round(best), cost, perC: +(best / cost).toFixed(1) };
  }
}
console.log(JSON.stringify({ lid, crType, count, gap, out }));
