// mapcand.mts FILE.json [index]: coverage score for a map sketch (W8-L3: also the Starfall Array's reach, 13 and 14: star, star14, starBest) (one candidate per process: the sim caches roads).
// Each spot's share = average over the roads of the share of that road in range (half the creatures take each road).
// Score = medium-range top 8 share / 0.414 (median of the built single-road maps). Also: road lengths, shared trunk, longest straight.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
const cands = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const idx = Number(process.argv[3] || 0); const c = Array.isArray(cands) ? cands[idx] : cands;
const mm: any = { pathUv: c.pathUv, extraPathsUv: c.extraPathsUv || [], noBuildPolys: c.noBuildPolys || [], waterPolys: [], bridgePolys: c.bridgePolys || [], riftUv: c.pathUv[0], extraRiftsUv: (c.extraPathsUv||[]).map((p: any) => p[0]), campUv: c.pathUv[c.pathUv.length - 1], wardenUv: c.wardenUv || [c.pathUv[c.pathUv.length - 1][0] + 0.06, c.pathUv[c.pathUv.length - 1][1] + 0.05], noBuildZones: [], riverUv: [] };
// BUILT=1 (Dec 11 stage 6): score the synced level's traced roads (pass any FILE; it is not read for the map).
const tmpMap = (process.env.TMPDIR || '/tmp') + '/_map' + idx + '.json';
if (!process.env.BUILT) { fs.writeFileSync(tmpMap, JSON.stringify(mm)); process.env.MAP = tmpMap; }
await apply(root);
const { __Sim }: any = await import(`${root}/src/balance/sim.ts`);
const U = 26;
const sim: any = new __Sim({ levelId: 'w8-l3', difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
const roads = sim.paths.map((p: any) => { const S = p.samples, C = p.cumLen, T = p.totalLen; return { S, C, T, seg: S.map((_: any, i: number) => i ? C[i] - C[i - 1] : 0) }; });
function straight(r: any) { let best = 0, start = 0; const hd = (i: number) => Math.atan2(r.S[i].y - r.S[i - 1].y, r.S[i].x - r.S[i - 1].x);
  for (let i = 2; i < r.S.length; i++) { let d = Math.abs(hd(i) - hd(start + 1)); if (d > Math.PI) d = 2 * Math.PI - d; if (d > 0.35) start = i - 1; best = Math.max(best, r.C[i] - r.C[start]); } return best / r.T; }
// shared trunk: share of road 0 within 12 px of road 1
const r0 = roads[0], r1 = roads[1];
// separate roads: report how far apart they stay before the Anchor (min gap over the first 90%)
let minGap = 1e9; if (r1) for (let i = 1; i < r0.S.length; i++) { if (r0.C[i] > 0.9 * r0.T) break; for (const q of r1.S) minGap = Math.min(minGap, Math.hypot(q.x - r0.S[i].x, q.y - r0.S[i].y)); }
let shared = 0; if (r1) for (let i = 1; i < r0.S.length; i++) { let m = 1e9; for (const q of r1.S) m = Math.min(m, Math.hypot(q.x - r0.S[i].x, q.y - r0.S[i].y)); if (m < 12) shared += r0.seg[i]; }
const spots: any[] = [];
for (let x = 20; x < 1600; x += 20) for (let y = 20; y < 900; y += 20) {
  const ev = sim.evaluateFreePlacement(x, y, 'archer'); if (!ev.valid || ev.kind !== 'tower') continue;
  const s: any = { x, y };
  for (const [name, R] of [['short', 5.8], ['med', 8.6], ['long', 11], ['star', 13], ['star14', 14]] as any) {
    let f = 0; let runs = 0;
    for (const r of roads) { let cov = 0, inRun = false, rr = 0; for (let i = 1; i < r.S.length; i++) { const ins = Math.hypot(r.S[i].x - x, r.S[i].y - y) <= R * U; if (ins) { cov += r.seg[i]; if (!inRun) rr++; } inRun = ins; } f += cov / r.T / roads.length; runs = Math.max(runs, rr); }
    s[name] = { f, runs };
  }
  spots.push(s);
}
const row: any = { name: c.name, roads: roads.map((r: any) => Math.round(r.T * 1400 / 1600)), trunk: +(shared / r0.T).toFixed(2), minGap: Math.round(minGap), straight: roads.map((r: any) => +straight(r).toFixed(2)), spots: spots.length };
for (const k of ['short', 'med', 'long', 'star', 'star14']) { const f = spots.map((s) => s[k].f).sort((a, b) => b - a); row[k] = { best: +f[0].toFixed(3), top8: +(f.slice(0, 8).reduce((a, b) => a + b, 0) / 8).toFixed(3), double: +(spots.filter((s) => s[k].runs >= 2).length / spots.length).toFixed(2) }; }
row.score = +(row.med.top8 / 0.414).toFixed(2);
const top = spots.sort((a, b) => b.med.f - a.med.f).slice(0, 5).map((s) => [+(s.x / 1600).toFixed(2), +(s.y / 900).toFixed(2), +s.med.f.toFixed(2)]);
row.topSpots = top;
const st = [...spots].sort((a, b) => b.star.f - a.star.f)[0]; row.starBest = [+(st.x / 1600).toFixed(2), +(st.y / 900).toFixed(2), +st.star.f.toFixed(2), +st.star14.f.toFixed(2)];
// zones: groups of spots within 90% of the best medium score (spots 140 px apart or less join a group)
const hot = spots.filter((p) => p.med.f >= 0.9 * spots[0].med.f); const zone: number[] = hot.map(() => -1); let nz = 0;
for (let i = 0; i < hot.length; i++) { if (zone[i] >= 0) continue; zone[i] = nz; const st = [i]; while (st.length) { const k = st.pop()!; for (let j = 0; j < hot.length; j++) if (zone[j] < 0 && Math.hypot(hot[j].x - hot[k].x, hot[j].y - hot[k].y) <= 140) { zone[j] = nz; st.push(j); } } nz++; }
row.zones = Array.from({ length: nz }, (_, z) => { const m = hot.filter((_, i) => zone[i] === z); return [+(m.reduce((a, p) => a + p.x, 0) / m.length / 1600).toFixed(2), +(m.reduce((a, p) => a + p.y, 0) / m.length / 900).toFixed(2), m.length]; });
console.log(JSON.stringify(row));
