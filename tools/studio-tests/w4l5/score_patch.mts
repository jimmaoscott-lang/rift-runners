// Difficulty score for one level and difficulty (method from docs/FABLE-DIFFICULTY-RECOMMENDATIONS.md, Dec 13 2026).
// Replaces the mix score. Reports, per health value:
//   win  = winning plans: share of every plan the robot tried that won (report.winRateAll). The main number.
//   rnd  = random plans win (report.winRateRandom). Floor check on Easy and Normal.
//   best = best plan [wins %, Anchor left %] over the word rolls. Floor check on Hard and Expert.
// Lab seeds: 8 on Hard and Expert, 4 on Easy and Normal (override with LABSEEDS=1,2,3).
// Usage: NEW=<studio copy> tsx score.mts LEVEL DIFF h1,h2,...   (no health list = the level's own health)
// Env EXCLUDE=fog,flame: take those towers off the level first (rule 3: no tower carries the level).
const N: any = await import(`${process.env.NEW}/src/balance/bot.ts`);
const BL: any = await import(`${process.env.NEW}/src/balance/labRunner.ts`);
const BT: any = await import(`${process.env.NEW}/src/balance/labTypes.ts`);
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const [levelId, diff, hs] = process.argv.slice(2);
if (process.env.PATCH) { const lv = L.LEVELS[levelId]; new Function('lv', process.env.PATCH)(lv); }
if (process.env.EXCLUDE) L.LEVELS[levelId].defenders = L.LEVELS[levelId].defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const eight = '101,202,303,404,505,606,707,808';
const four = '101,202,303,404';
const labSeeds = (process.env.LABSEEDS || (diff === 'hard' || diff === 'expert' ? eight : four)).split(',').map(Number);
const own = L.LEVELS[levelId]?.balance?.[diff];
const healths = hs ? hs.split(',').map(Number) : [own];
const pct = (x: number) => Math.round(x * 100);
for (const h of healths) {
  let all = 0, rnd = 0, bw = 0, ba = 0;
  const perSeed: number[] = [];
  for (const ls of labSeeds) {
    const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
    const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
      refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: h });
    all += r.winRateAll; rnd += r.winRateRandom; bw += r.optimalWinRate; ba += r.optimalAnchorPct;
    perSeed.push(pct(r.winRateAll));
  }
  const k = labSeeds.length;
  console.log(JSON.stringify({ levelId, diff, h, seeds: k, win: pct(all / k), rnd: pct(rnd / k), best: [pct(bw / k), pct(ba / k)], winBySeed: perSeed }));
}
