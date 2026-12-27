// spots.mts u,v u,v ...: share of the road inside a medium reach (8.6), the Starfall Array's reach (13) and its specialties' reach (14)
// of each spot on MAP (default map.json), in how many passes, and whether a tower and a road trap may stand there.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
await apply(root);
const { __Sim }: any = await import(`${root}/src/balance/sim.ts`);
const sim: any = new __Sim({ levelId: 'w8-l3', difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
const p = sim.paths[0]; const S = p.samples, C = p.cumLen, T = p.totalLen;
for (const a of process.argv.slice(2)) { const [u, v] = a.split(',').map(Number); const x = u * 1600, y = v * 900; const o: string[] = [];
  for (const R of [8.6, 13, 14]) { let cov = 0, runs = 0, inRun = false;
    for (let i = 1; i < S.length; i++) { const ins = Math.hypot(S[i].x - x, S[i].y - y) <= R * 26; if (ins) { cov += C[i] - C[i - 1]; if (!inRun) runs++; } inRun = ins; }
    o.push(`reach ${R}: share ${(cov / T).toFixed(2)} passes ${runs}`); }
  let dmin = 1e9; for (const q of S) dmin = Math.min(dmin, Math.hypot(q.x - x, q.y - y));
  const ev = sim.evaluateFreePlacement(x, y, 'archer'); const tr = sim.evaluateFreePlacement(x, y, 'spike'); console.log(a, o.join(' | '), '| road', Math.round(dmin), 'px', ev.valid ? 'tower ok' : 'NO TOWER', tr.valid ? 'trap ok' : ''); }
