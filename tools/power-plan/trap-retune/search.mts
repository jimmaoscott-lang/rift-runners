// search.mts LEVEL DIFF N OUT.json: random search for the strongest "trap wall" (traps plus Prisms only) on a level.
// Env: ROOT, PATCH, LIMITS, H (health, default the level's), ACC, RSEED, TRAPSET (comma list, default
// shocktrap,shocktrap,fog,fog), NPRISM (default 4) or TOWERS=prism,prism,lens, SPECS (e.g. shocktrap:b,fog:b,spike:a), START (plan to mutate).
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, diff, N, out] = process.argv.slice(2);
const L1: any = await import(`${root}/src/data/level1.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
(await import('./patch.mts')).applyPatch(L1, S, levelId);
const level = L1.LEVELS[levelId]; const h = Number(process.env.H || level.balance[diff]); const acc = Number(process.env.ACC || 0.95);
let rs = Number(process.env.RSEED || 7); const rnd = () => { rs = (rs * 1664525 + 1013904223) >>> 0; return rs / 4294967296; };
const paths: number[][][] = [level.pathUv, ...(level.extraPathsUv || [])];
const lens = paths.map((p) => { const d = [0]; for (let i = 1; i < p.length; i++) d.push(d[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], (p[i][1] - p[i - 1][1]) * 0.5625)); return d; });
const at = (pi: number, s: number) => { const p = paths[pi], d = lens[pi]; const t = s * d[d.length - 1]; let i = 1; while (i < d.length - 1 && d[i] < t) i++; const f = (t - d[i - 1]) / (d[i] - d[i - 1] || 1); return [p[i - 1][0] + f * (p[i][0] - p[i - 1][0]), p[i - 1][1] + f * (p[i][1] - p[i - 1][1])]; };
const specs: Record<string, string> = Object.fromEntries((process.env.SPECS || 'shocktrap:b,fog:b,spike:a,prism:b').split(',').map((x) => x.split(':')));
const trapset = (process.env.TRAPSET || 'shocktrap,shocktrap,fog,fog').split(',').filter(Boolean); const nprism = Number(process.env.NPRISM ?? 4);
const ups = (t: string, w: number) => [{ level: 2, buyBeforeWave: w + 1 }, { level: 3, buyBeforeWave: w + 2 }, ...(specs[t] ? [{ spec: specs[t], buyBeforeWave: w + 3 }] : [])];
function gen() {
  const P: any[] = []; let i = 0;
  const order = [...trapset.map((t) => ({ t, trap: true })), ...(process.env.TOWERS ? process.env.TOWERS.split(',') : Array.from({ length: nprism }, () => 'prism')).map((t) => ({ t, trap: false }))].map((x) => ({ ...x, k: rnd() })).sort((a, b) => a.k - b.k);
  const cnt: Record<string, number> = {};
  for (const o of order) {
    cnt[o.t] = (cnt[o.t] || 0) + 1; const pi = paths.length > 1 ? (cnt[o.t] - 1) % paths.length : 0; const s = 0.27 + rnd() * 0.68; const [u, v] = at(pi, s);
    const pos = o.trap ? { u, v } : { u: u + (rnd() - 0.5) * 0.14, v: v + (rnd() - 0.5) * 0.2 };
    const w = 1 + Math.floor(rnd() * 3 * (i / order.length + 0.3)); i++;
    P.push({ id: 't' + i, type: o.t, position: { u: +pos.u.toFixed(4), v: +pos.v.toFixed(4) }, buyBeforeWave: w, upgrades: ups(o.t, w + Math.floor(rnd() * 2)), targetMode: 'first', order: i });
  }
  return P;
}
function mutate(base: any[]) { const P = JSON.parse(JSON.stringify(base)); const k = Math.floor(rnd() * P.length); const t = P[k]; const trap = L1.DEFENDERS[t.type].kind === 'trail';
  if (trap) { const pi = paths.length > 1 ? (rnd() < 0.5 ? 0 : 1) : 0; let best = 0, bd = 9; for (let s = 0.26; s < 0.97; s += 0.005) for (let q = 0; q < paths.length; q++) { const [u, v] = at(q, s); const d = Math.hypot(u - t.position.u, v - t.position.v); if (d < bd) { bd = d; best = s; } } const s = Math.min(0.96, Math.max(0.26, best + (rnd() - 0.5) * 0.2)); let qi = 0, qd = 9; for (let q = 0; q < paths.length; q++) { const [u, v] = at(q, best); const d = Math.hypot(u - t.position.u, v - t.position.v); if (d < qd) { qd = d; qi = q; } } const [u, v] = at(qi, s); t.position = { u: +u.toFixed(4), v: +v.toFixed(4) }; }
  else t.position = { u: +(t.position.u + (rnd() - 0.5) * 0.1).toFixed(4), v: +(t.position.v + (rnd() - 0.5) * 0.14).toFixed(4) };
  return P; }
const legal = (P: any[]) => S.simulateBattle({ levelId, difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(P.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] })))), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings.length === 0;
const sds = (process.env.SSEEDS || '1,2,3').split(',').map(Number);
const score = (P: any[]) => { let w = 0, a = 0; for (const seed of sds) { const r = S.simulateBattle({ levelId, difficulty: diff, towerPlan: JSON.parse(JSON.stringify(P)), readingAccuracy: acc, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h }); if (r.win) w++; a += r.finalAnchor + r.waves.length; } return w * 100 + a / sds.length; };
let best: any = null, bs = -1;
if (process.env.START) { best = JSON.parse(fs.readFileSync(process.env.START, 'utf8')); bs = score(best); }
for (let i = 0; i < Number(N); i++) {
  const P = best && rnd() < 0.6 ? mutate(best) : gen(); if (!legal(P)) continue; const sc = score(P);
  if (sc > bs) { bs = sc; best = P; fs.writeFileSync(out, JSON.stringify(best)); console.log(i, sc.toFixed(1)); }
}
console.log('best', bs.toFixed(1));
