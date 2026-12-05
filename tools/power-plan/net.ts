// Support size check: extra damage a partner tower deals with a slow tower beside it, per slow-tower crystal.
// Usage: tsx net.ts LEVEL CREATURE COUNT GAP PARTNER SUPPORTS(comma)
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
const [lid, crType, count, gap, partner, sups] = process.argv.slice(2);
const L: any = (LEVELS as any)[lid]; (CREATURES as any)[crType].anchor = 0;
L.waves = [{ hp: 1, groups: [{ type: crType, count: Number(count), gap: Number(gap) }] }]; L.minWaves = 1; L.wavesByDifficulty = undefined;
L.defenders = [...new Set([...L.defenders, partner, ...sups.split(',')])]; L.lockedSpecs = {};
const spots = samplePlacementSpots(lid as any, 70).filter((s) => s.kind === 'tower');
const item = (t: string, s: any, sp: any) => ({ type: t, position: { u: s.u, v: s.v }, buyBeforeWave: 1,
  upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }, ...(sp ? [{ spec: sp, buyBeforeWave: 1 }] : [])] });
const run = (plan: any[]) => { DMG = 0; const r = simulateBattle({ levelId: lid as any, difficulty: 'normal', readingAccuracy: 1, seed: 1, overrideBalanceScale: 200,
  overrideStartCrystals: 9000, useHeroPowers: false, maxWaves: 1, maxWaveDuration: 400, towerPlan: plan } as any); return r.placementWarnings.length ? -1 : DMG; };
const pd: any = (DEFENDERS as any)[partner];
const psp = process.env.PSPEC || 'b';
let pBest = -1, pSpot: any = null;
for (const s of spots) { const d = run([item(partner, s, psp)]); if (d > pBest) { pBest = d; pSpot = s; } }
const out: any = { partnerAlone: Math.round(pBest) };
for (const t of sups.split(',')) { const d: any = (DEFENDERS as any)[t];
  for (const sp of ['a', 'b']) { const cost = d.cost + d.up[0] + d.up[1] + d.spec[sp].cost; let best = -1;
    for (const s of spots) { if (Math.hypot(s.x - pSpot.x, s.y - pSpot.y) < 48) continue; const v = run([item(partner, pSpot, psp), item(t, s, sp)]); if (v > best) best = v; }
    out[`${t}.${sp}`] = { gain: Math.round(best - pBest), cost, perC: +((best - pBest) / cost).toFixed(2) }; } }
console.log(JSON.stringify({ lid, crType, partner, out }));
