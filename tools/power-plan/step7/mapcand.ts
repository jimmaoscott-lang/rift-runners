// Score candidate W3-L5 paths with the Power Plan step 1b measure (score = med.top8 / 0.414).
import { __Sim } from '/home/claude/tests/scratch/src/balance/sim';
import { LEVELS } from '/home/claude/tests/scratch/src/data/level1';
import * as fs from 'fs';
const U = 26, SEC = 1 / 0.055;
const cands = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
for (const c of cands) {
  const L: any = (LEVELS as any)[c.base || 'w3-l5'];
  if (c.pathUv) { L.pathUv = c.pathUv; L.noBuildPolys = c.noBuildPolys || []; L.riftUv = c.pathUv[0]; L.campUv = c.pathUv[c.pathUv.length - 1]; }
  const sim: any = new (__Sim as any)({ levelId: c.base || 'w3-l5', difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
  const path: any = sim.path; const S: any[] = path.samples; const C: number[] = path.cumLen; const T = path.totalLen;
  const segLen = S.map((_: any, i: number) => i === 0 ? 0 : C[i] - C[i - 1]);
  let best = 0, start = 0;
  const hd = (i: number) => Math.atan2(S[i].y - S[i - 1].y, S[i].x - S[i - 1].x);
  for (let i = 2; i < S.length; i++) { let d = Math.abs(hd(i) - hd(start + 1)); if (d > Math.PI) d = 2 * Math.PI - d; if (d > 0.35) start = i - 1; best = Math.max(best, C[i] - C[start]); }
  const spots: any[] = [];
  for (let x = 20; x < 1600; x += 20) for (let y = 20; y < 900; y += 20) {
    const ev = sim.evaluateFreePlacement(x, y, 'archer'); if (!ev.valid || ev.kind !== 'tower') continue;
    const r: any = { x, y };
    for (const [name, R] of [['short', 5.8], ['med', 8.6], ['long', 11]] as any) {
      let cov = 0, runs = 0, inRun = false, first = -1, last = -1;
      for (let i = 1; i < S.length; i++) {
        const inside = Math.hypot(S[i].x - x, S[i].y - y) <= R * U;
        if (inside) { cov += segLen[i]; if (!inRun) runs++; if (first < 0) first = C[i] / T; last = C[i] / T; }
        inRun = inside;
      }
      r[name] = { f: cov / T, runs, first, last };
    }
    spots.push(r);
  }
  const row: any = { name: c.name, trailPx: Math.round(T), trail1400: Math.round(T * 1400 / 1600), straight: +(best / T).toFixed(2), spots: spots.length };
  for (const k of ['short', 'med', 'long']) {
    const f = spots.map((s) => s[k].f).sort((a, b) => b - a);
    const top = spots.filter((s) => s[k].f >= f[Math.floor(f.length * 0.1)]);
    row[k] = { best: +f[0].toFixed(3), top8: +(f.slice(0, 8).reduce((a, b) => a + b, 0) / 8).toFixed(3), double: +(spots.filter((s) => s[k].runs >= 2).length / spots.length).toFixed(2), firstZone: +Math.min(...top.map((s) => s[k].first)).toFixed(2) };
  }
  row.score = +(row.med.top8 / 0.414).toFixed(2);
  console.log(JSON.stringify(row));
}
