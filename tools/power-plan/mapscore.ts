// Power Plan step 1b: map coverage score for every built map (scratch copy of the Studio sim).
import { __Sim } from './scratch/src/balance/sim';
import { LEVEL_ORDER, LEVELS } from './scratch/src/data/level1';
const U = 26, SEC = 1 / 0.055; // map units to px; seconds on the whole trail at speed 1
const out: any[] = [];
for (const id of LEVEL_ORDER) {
  if (String(id).startsWith('w4')) continue;
  const sim: any = new (__Sim as any)({ levelId: id, difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
  const path: any = sim.path; const S: any[] = path.samples; const C: number[] = path.cumLen; const T = path.totalLen;
  const segLen = S.map((_: any, i: number) => i === 0 ? 0 : C[i] - C[i - 1]);
  // longest straight run: heading change under 20 degrees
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
  const row: any = { id, name: (LEVELS as any)[id].name, trailPx: Math.round(T), straight: +(best / T).toFixed(2), spots: spots.length };
  for (const k of ['short', 'med', 'long']) {
    const fs = spots.map((s) => s[k].f).sort((a, b) => b - a);
    const top = spots.filter((s) => s[k].f >= fs[Math.floor(fs.length * 0.1)]);
    row[k] = { best: +fs[0].toFixed(3), top8: +(fs.slice(0, 8).reduce((a, b) => a + b, 0) / 8).toFixed(3),
      secBest: +(fs[0] * SEC).toFixed(1), double: +(spots.filter((s) => s[k].runs >= 2).length / spots.length).toFixed(2),
      firstZone: +Math.min(...top.map((s) => s[k].first)).toFixed(2), lastZone: +Math.max(...top.map((s) => s[k].last)).toFixed(2) };
  }
  out.push(row); console.error(id, row.trailPx, row.med.best, row.med.double);
}
console.log(JSON.stringify(out));
