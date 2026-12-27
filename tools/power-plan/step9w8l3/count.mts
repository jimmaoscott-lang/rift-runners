// count.mts DIFF H WAVES: how often each tower type shows up in the robot's random plans (one Lab seed), and how the
// plans with and without the Ion Beam do. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
const [diff, h, waves] = process.argv.slice(2);
await apply(root, waves);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const seed = BL.getLabCellSeed(Number(process.env.LS || 101), 'w8-l3', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const r = N.runBalanceBot({ levelId: 'w8-l3', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
const use: Record<string, number> = {}; const tot: Record<string, number> = {}; let withIon = [0, 0], noIon = [0, 0];
for (const e of r.randomPlansEvaluated) {
  const types = new Set<string>(e.plan.map((p: any) => p.type)); const win = e.result.outcome === 'win' ? 1 : 0;
  for (const t of types) use[t] = (use[t] || 0) + 1;
  for (const [k, v] of Object.entries<number>(e.result.combatReport.damageByWeapon || {})) tot[k] = (tot[k] || 0) + v;
  if (types.has('ion')) { withIon[0] += win; withIon[1]++; } else { noIon[0] += win; noIon[1]++; }
}
const all = Object.values(tot).reduce((a, b) => a + b, 0) || 1;
console.log(JSON.stringify({ diff, h, plans: r.randomPlansEvaluated.length, use, dmgShare: Object.fromEntries(Object.entries(tot).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(100 * v / all).toFixed(1)])), withIon, noIon, defenders: L.LEVELS['w8-l3'].defenders }));
