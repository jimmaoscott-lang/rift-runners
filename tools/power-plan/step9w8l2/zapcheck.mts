// zapcheck.mts DIFF H WAVES: does the Null Swarm make zap towers a trap? One Lab seed (LS) of the robot's 200 random plans,
// split by how many zap towers (Tesla, Shock Trap, Drone Bay, Arc Lance) and how many beam towers (Laser, Prism, Orbital, Ion)
// a plan holds: wins, and Null Swarms and Mirror Knights let through per battle. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/w8l2/scratch';
const [diff, h, waves] = process.argv.slice(2);
await apply(root, waves);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const ZAP = ['tesla', 'shocktrap', 'drone', 'arclance'], BEAM = ['laser', 'prism', 'orbital', 'ion'];
const rows: Record<string, { n: number; w: number; sw: number; kn: number }> = {};
for (const ls of (process.env.LS || '101').split(',').map(Number)) {
  const seed = BL.getLabCellSeed(ls, 'w8-l2', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
  const r = N.runBalanceBot({ levelId: 'w8-l2', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
    refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
  for (const e of r.randomPlansEvaluated) {
    const z = e.plan.filter((p: any) => ZAP.includes(p.type)).length, b = e.plan.filter((p: any) => BEAM.includes(p.type)).length;
    const share = (z + b) / e.plan.length;
    for (const k of [`zap towers ${z >= 2 ? '2 or more' : z}`, `beam towers ${b >= 2 ? '2 or more' : b}`, `zap and beam are ${share >= 0.5 ? 'half the plan or more' : share > 0 ? 'under half' : 'none'}`, 'all plans']) {
      const row = (rows[k] ||= { n: 0, w: 0, sw: 0, kn: 0 }); row.n++; if (e.result.outcome === 'win') row.w++;
      row.sw += e.result.combatReport.leakedByCreature?.nullswarm || 0; row.kn += e.result.combatReport.leakedByCreature?.mirrorknight || 0;
    }
  }
}
for (const [k, v] of Object.entries(rows).sort()) console.log(k.padEnd(44), 'plans', String(v.n).padStart(4), 'win', (100 * v.w / v.n).toFixed(0).padStart(3) + '%', 'Null Swarms through', (v.sw / v.n).toFixed(2), 'Mirror Knights through', (v.kn / v.n).toFixed(2));
