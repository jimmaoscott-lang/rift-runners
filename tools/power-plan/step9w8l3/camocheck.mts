// camocheck.mts DIFF H WAVES: the camo question and the split question on the robot's own random plans. Lab seeds LS (default 101):
// the 200 random plans of each seed, split by (1) whether a plan holds a tower that shows or sees hidden creatures (Radar,
// Sentinel Lens, Phase Sniper) and (2) how many zap towers it holds (Tesla, Shock Trap, Drone Bay, Arc Lance). For each group:
// wins, and Shade Lords, Null Swarm and Rift Hydras let through per battle. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
const [diff, h, waves] = process.argv.slice(2);
await apply(root, waves);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const SEE = ['radar', 'lens', 'phasesniper'], ZAP = ['tesla', 'shocktrap', 'drone', 'arclance'];
const rows: Record<string, { n: number; w: number; sl: number; ns: number; hy: number }> = {};
for (const ls of (process.env.LS || '101').split(',').map(Number)) {
  const seed = BL.getLabCellSeed(ls, 'w8-l3', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
  const r = N.runBalanceBot({ levelId: 'w8-l3', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
    refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
  for (const e of r.randomPlansEvaluated) {
    const s = e.plan.filter((p: any) => SEE.includes(p.type)).length, z = e.plan.filter((p: any) => ZAP.includes(p.type)).length;
    for (const k of [`1 sees hidden: ${s ? 'has a Radar, Lens or Phase Sniper' : 'none'}`, `2 zap towers: ${z >= 2 ? '2 or more' : z}`, `3 zap share: ${z / e.plan.length >= 0.5 ? 'half the plan or more' : 'under half'}`, '0 all random plans']) {
      const row = (rows[k] ||= { n: 0, w: 0, sl: 0, ns: 0, hy: 0 }); row.n++; if (e.result.outcome === 'win') row.w++;
      const lk = e.result.combatReport.leakedByCreature || {}; row.sl += lk.shadelord || 0; row.ns += lk.nullswarm || 0; row.hy += lk.rifthydra || 0;
    }
  }
}
for (const [k, v] of Object.entries(rows).sort()) console.log(k.padEnd(52), 'plans', String(v.n).padStart(4), 'win', (100 * v.w / v.n).toFixed(0).padStart(3) + '%', 'Shade Lords through', (v.sl / v.n).toFixed(2), 'Null Swarm through', (v.ns / v.n).toFixed(2), 'Rift Hydras through', (v.hy / v.n).toFixed(2));
