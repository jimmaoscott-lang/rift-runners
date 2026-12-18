// robot.mts LEVEL DIFF [h1,h2]: the Lab robot on a scratch copy of the built Studio (env ROOT) with the what-if switches
// in patch.mts. Per health: winning plans, random plans win, best plan [wins %, Anchor %], and per Lab seed the best
// plan's damage share. Env LS=101,202 (Lab seeds, default 101,202), EXCLUDE=fog,rail (rule 3), PLANOUT=prefix (saves each
// seed's best plan as prefix_SEED.json). Lab only.
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, diff, hs] = process.argv.slice(2);
const L: any = await import(`${root}/src/data/level1.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
(await import('./patch.mts')).applyPatch(L, S, levelId);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
if (process.env.EXCLUDE) L.LEVELS[levelId].defenders = L.LEVELS[levelId].defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const labSeeds = (process.env.LS || '101,202').split(',').map(Number);
const pct = (x: number) => Math.round(x * 100);
for (const h of (hs ? hs.split(',').map(Number) : [L.LEVELS[levelId].balance[diff]])) {
  let all = 0, rnd = 0, bw = 0, ba = 0; const per: any[] = [];
  for (const ls of labSeeds) {
    const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
    const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
      refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: h });
    all += r.winRateAll; rnd += r.winRateRandom; bw += r.optimalWinRate; ba += r.optimalAnchorPct;
    const d = r.optimal.result.combatReport.damageByWeapon as Record<string, number>; const tot = Object.values(d).reduce((a, b) => a + b, 0) || 1;
    per.push({ ls, win: pct(r.winRateAll), dmg: Object.fromEntries(Object.entries(d).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k, v]) => [k, Math.round(100 * v / tot)])) });
    if (process.env.PLANOUT) fs.writeFileSync(`${process.env.PLANOUT}_${ls}.json`, JSON.stringify(r.optimal.plan));
  }
  const k = labSeeds.length;
  console.log(JSON.stringify({ levelId, diff, h, excl: process.env.EXCLUDE || '', seeds: k, win: pct(all / k), rnd: pct(rnd / k), best: [pct(bw / k), pct(ba / k)], per }));
}
