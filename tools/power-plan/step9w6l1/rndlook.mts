// rndlook.mts DIFF H WAVES: the robot's random plans (Lab seed 101), split by where their Wave 1 towers stand: on both ridges (or the
// saddle between them) or on one ridge only; wins of each. SHOW=1 prints 12 losing plans. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [diff, h, waves] = process.argv.slice(2);
await apply(root, waves);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const seed = BL.getLabCellSeed(101, 'w6-l1', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const r = N.runBalanceBot({ levelId: 'w6-l1', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
const side = (u: number) => u < 0.42 ? 'L' : u > 0.58 ? 'R' : 'M';
let shown = 0; const cat: Record<string, [number, number]> = {}; const leakBy: Record<string, Record<string, number>> = {}; const lostWave: Record<string, number[]> = {}; const agg: Record<string, number> = {};
for (const e of r.randomPlansEvaluated) {
  const pl = e.plan || e.towerPlan || [];
  const s = pl.map((p: any) => side(p.position?.u ?? 0)).join('');
  const key = e.result.outcome === 'win' ? 'win' : 'loss';
  const bal = (s.match(/L/g) || []).length + ':' + (s.match(/R/g) || []).length + ':' + (s.match(/M/g) || []).length;
  const w1 = pl.filter((p: any) => p.buyBeforeWave <= 1).map((p: any) => side(p.position?.u ?? 0)).join('');
  const c = (w1.includes('M') || (w1.includes('L') && w1.includes('R'))) ? 'both' : 'one';
  cat[c] ||= [0, 0]; cat[c][1]++; if (key === 'win') cat[c][0]++;
  else { (leakBy[c] ||= {}); for (const [k, v] of Object.entries<number>(e.result.combatReport.leakedByCreature || {})) leakBy[c][k] = (leakBy[c][k] || 0) + v; (lostWave[c] ||= []).push(e.result.wavesCleared + 1); }
  if (process.env.SHOW && shown < 12 && key === 'loss') { shown++; console.log(key, bal, pl.map((p: any) => `${p.type}@${(p.position?.u ?? 0).toFixed(2)},${(p.position?.v ?? 0).toFixed(2)} w${p.buyBeforeWave}`).join(' '), JSON.stringify(e.result.combatReport.leakedByCreature), 'wv', e.result.wavesCleared); }
}
console.log(JSON.stringify({ diff, h, byFirstWave: cat, leaksInLosses: leakBy, lostInWave: Object.fromEntries(Object.entries(lostWave).map(([k, v]) => [k, [1,2,3,4,5,6,7].map(w => v.filter(x => x === w).length)])) }));
