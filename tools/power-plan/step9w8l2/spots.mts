// spots.mts u,v u,v ...: share of the road inside a medium reach (8.6) of each spot on map.json, and whether a tower may stand there.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/w8l2/scratch';
await apply(root);
const { __Sim }: any = await import(`${root}/src/balance/sim.ts`);
const sim: any = new __Sim({ levelId: 'w8-l2', difficulty: 'expert', towerPlan: [], readingAccuracy: 1 });
const p = sim.paths[0]; const S = p.samples, C = p.cumLen, T = p.totalLen;
for (const a of process.argv.slice(2)) { const [u, v] = a.split(',').map(Number); const x = u * 1600, y = v * 900; let cov = 0, runs = 0, inRun = false;
  for (let i = 1; i < S.length; i++) { const ins = Math.hypot(S[i].x - x, S[i].y - y) <= 8.6 * 26; if (ins) { cov += C[i] - C[i - 1]; if (!inRun) runs++; } inRun = ins; }
  const ev = sim.evaluateFreePlacement(x, y, 'archer'); console.log(a, 'share', (cov / T).toFixed(2), 'score', (cov / T / 0.414).toFixed(2), 'passes', runs, ev.valid ? 'tower ok' : 'NO TOWER'); }
