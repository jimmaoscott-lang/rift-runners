// mapcand.mts FILE.json [index]: coverage score for a map sketch (one candidate per process: the sim caches roads).
// W8-L4 Leech Hollow: also splits the tower spots into floor (inside the slope ring, hollowUv) and rim (outside it), and prints
// for each what a medium reach (8.6), the Nova Bomb's reach (9) and the Starfall Array's reach (13) see, how far the rim is
// from the road, and how much of the floor lies inside the Rift Leech's jam range (JAMR, default 5) of one and of two passes.
// Each spot's share = average over the roads of the share of that road in range (half the creatures take each road).
// Score = medium-range top 8 share / 0.414 (median of the built single-road maps). Also: road lengths, shared trunk, longest straight.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const cands = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const idx = Number(process.argv[3] || 0); const c = Array.isArray(cands) ? cands[idx] : cands;
const mm: any = { pathUv: c.pathUv, extraPathsUv: c.extraPathsUv || [], noBuildPolys: c.noBuildPolys || [], waterPolys: [], bridgePolys: c.bridgePolys || [], riftUv: c.pathUv[0], extraRiftsUv: (c.extraPathsUv||[]).map((p: any) => p[0]), campUv: c.pathUv[c.pathUv.length - 1], wardenUv: c.wardenUv || [c.pathUv[c.pathUv.length - 1][0] + 0.06, c.pathUv[c.pathUv.length - 1][1] + 0.05], noBuildZones: [], riverUv: [] };
// BUILT=1 (Dec 11 stage 6): score the synced level's traced roads (pass any FILE; it is not read for the map).
const tmpMap = (process.env.TMPDIR || '/tmp') + '/_map' + idx + '.json';
if (!process.env.BUILT) { fs.writeFileSync(tmpMap, JSON.stringify(mm)); process.env.MAP = tmpMap; }
await apply(root);
const { __Sim }: any = await import(`${root}/src/balance/sim.ts`);
const U = 26;
const sim: any = new __Sim({ levelId: 'w8-l4', difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
const roads = sim.paths.map((p: any) => { const S = p.samples, C = p.cumLen, T = p.totalLen; return { S, C, T, seg: S.map((_: any, i: number) => i ? C[i] - C[i - 1] : 0) }; });
function straight(r: any) { let best = 0, start = 0; const hd = (i: number) => Math.atan2(r.S[i].y - r.S[i - 1].y, r.S[i].x - r.S[i - 1].x);
  for (let i = 2; i < r.S.length; i++) { let d = Math.abs(hd(i) - hd(start + 1)); if (d > Math.PI) d = 2 * Math.PI - d; if (d > 0.35) start = i - 1; best = Math.max(best, r.C[i] - r.C[start]); } return best / r.T; }
// shared trunk: share of road 0 within 12 px of road 1
const r0 = roads[0], r1 = roads[1];
// separate roads: report how far apart they stay before the Anchor (min gap over the first 90%)
let minGap = 1e9; if (r1) for (let i = 1; i < r0.S.length; i++) { if (r0.C[i] > 0.9 * r0.T) break; for (const q of r1.S) minGap = Math.min(minGap, Math.hypot(q.x - r0.S[i].x, q.y - r0.S[i].y)); }
let shared = 0; if (r1) for (let i = 1; i < r0.S.length; i++) { let m = 1e9; for (const q of r1.S) m = Math.min(m, Math.hypot(q.x - r0.S[i].x, q.y - r0.S[i].y)); if (m < 12) shared += r0.seg[i]; }
const JAMR = Number(process.env.JAMR || 5); const HO: number[][] = (c.hollowUv || []).map((p: number[]) => [p[0] * 1600, p[1] * 900]);
function inHollow(x: number, y: number) { let ins = false; for (let i = 0, j = HO.length - 1; i < HO.length; j = i++) { const [xi, yi] = HO[i], [xj, yj] = HO[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi) ins = !ins; } return ins; }
const spots: any[] = [];
for (let x = 20; x < 1600; x += 20) for (let y = 20; y < 900; y += 20) {
  const ev = sim.evaluateFreePlacement(x, y, 'archer'); if (!ev.valid || ev.kind !== 'tower') continue;
  const s: any = { x, y };
  let dmin = 1e9; for (const r of roads) for (const q of r.S) dmin = Math.min(dmin, Math.hypot(q.x - x, q.y - y)); s.d = dmin; s.floor = inHollow(x, y);
  for (const [name, R] of [['jam', JAMR], ['short', 5.8], ['med', 8.6], ['nova', 9], ['long', 11], ['star', 13], ['star14', 14]] as any) {
    let f = 0; let runs = 0;
    for (const r of roads) { let cov = 0, inRun = false, rr = 0; for (let i = 1; i < r.S.length; i++) { const ins = Math.hypot(r.S[i].x - x, r.S[i].y - y) <= R * U; if (ins) { cov += r.seg[i]; if (!inRun) rr++; } inRun = ins; } f += cov / r.T / roads.length; runs = Math.max(runs, rr); }
    s[name] = { f, runs };
  }
  spots.push(s);
}
const row: any = { name: c.name, roads: roads.map((r: any) => Math.round(r.T * 1400 / 1600)), trunk: +(shared / r0.T).toFixed(2), minGap: Math.round(minGap), straight: roads.map((r: any) => +straight(r).toFixed(2)), spots: spots.length };
for (const k of ['short', 'med', 'long', 'star', 'star14']) { const f = spots.map((s) => s[k].f).sort((a, b) => b - a); row[k] = { best: +f[0].toFixed(3), top8: +(f.slice(0, 8).reduce((a, b) => a + b, 0) / 8).toFixed(3), double: +(spots.filter((s) => s[k].runs >= 2).length / spots.length).toFixed(2) }; }
row.score = +(row.med.top8 / 0.414).toFixed(2);
const FL = spots.filter((s) => s.floor), RM = spots.filter((s) => !s.floor); const bestOf = (a: any[], k: string) => { const b = [...a].sort((p, q) => q[k].f - p[k].f)[0]; return b ? [+(b.x / 1600).toFixed(3), +(b.y / 900).toFixed(3), +b[k].f.toFixed(3), b[k].runs] : null; };
const top8 = (a: any[], k: string) => { const f = a.map((s) => s[k].f).sort((p, q) => q - p).slice(0, 8); return f.length ? +(f.reduce((p, q) => p + q, 0) / f.length).toFixed(3) : 0; };
row.floor = { spots: FL.length, med: bestOf(FL, 'med'), medTop8: top8(FL, 'med'), nova: bestOf(FL, 'nova'), star: bestOf(FL, 'star'), jam1: +(FL.filter((s) => s.jam.runs >= 1).length / (FL.length || 1)).toFixed(2), jam2: +(FL.filter((s) => s.jam.runs >= 2).length / (FL.length || 1)).toFixed(2) };
row.rim = { spots: RM.length, minRoad: Math.round(Math.min(...RM.map((s) => s.d))), inJam: RM.filter((s) => s.jam.runs >= 1).length, med: bestOf(RM, 'med'), nova: bestOf(RM, 'nova'), novaTop8: top8(RM, 'nova'), star: bestOf(RM, 'star'), starTop8: top8(RM, 'star'), safeNova: bestOf(RM.filter((s) => s.jam.runs === 0), 'nova') };
row.worstTurn = c.worstTurn;
const top = spots.sort((a, b) => b.med.f - a.med.f).slice(0, 5).map((s) => [+(s.x / 1600).toFixed(2), +(s.y / 900).toFixed(2), +s.med.f.toFixed(2)]);
row.topSpots = top;
const st = [...spots].sort((a, b) => b.star.f - a.star.f)[0]; row.starBest = [+(st.x / 1600).toFixed(2), +(st.y / 900).toFixed(2), +st.star.f.toFixed(2), +st.star14.f.toFixed(2)];
// zones: groups of spots within 90% of the best medium score (spots 140 px apart or less join a group)
const hot = spots.filter((p) => p.med.f >= 0.9 * spots[0].med.f); const zone: number[] = hot.map(() => -1); let nz = 0;
for (let i = 0; i < hot.length; i++) { if (zone[i] >= 0) continue; zone[i] = nz; const st = [i]; while (st.length) { const k = st.pop()!; for (let j = 0; j < hot.length; j++) if (zone[j] < 0 && Math.hypot(hot[j].x - hot[k].x, hot[j].y - hot[k].y) <= 140) { zone[j] = nz; st.push(j); } } nz++; }
row.zones = Array.from({ length: nz }, (_, z) => { const m = hot.filter((_, i) => zone[i] === z); return [+(m.reduce((a, p) => a + p.x, 0) / m.length / 1600).toFixed(2), +(m.reduce((a, p) => a + p.y, 0) / m.length / 900).toFixed(2), m.length]; });
console.log(JSON.stringify(row));
if (process.env.SPOTS_OUT) fs.writeFileSync(process.env.SPOTS_OUT, JSON.stringify(spots.map((s) => ({ u: +(s.x / 1600).toFixed(4), v: +(s.y / 900).toFixed(4), floor: s.floor, d: Math.round(s.d), jam: s.jam.runs, med: +s.med.f.toFixed(3), nova: +s.nova.f.toFixed(3), star: +s.star.f.toFixed(3), short: +s.short.f.toFixed(3), long: +s.long.f.toFixed(3) }))));
