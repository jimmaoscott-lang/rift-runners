// Usage: NEW=<studio> LABSEEDS=.. tsx at.mts LEVEL DIFF h1,h2,...  -> mix score on the new copy at each health
const N: any = await import(`${process.env.NEW}/src/balance/bot.ts`);
const BL: any = await import(`${process.env.NEW}/src/balance/labRunner.ts`);
const BT: any = await import(`${process.env.NEW}/src/balance/labTypes.ts`);
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
const [levelId, diff, hs] = process.argv.slice(2);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const labSeeds = (process.env.LABSEEDS || '101,202,303,404').split(',').map(Number);
for (const h of hs.split(',').map(Number)) {
  let w = 0, a = 0, ow = 0, oa = 0, rw = 0;
  for (const ls of labSeeds) {
    const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
    const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
      refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: h });
    rw += r.winRateRandom; w += r.goodWinRate; a += r.goodAnchorPct; ow += r.optimalWinRate; oa += r.optimalAnchorPct;
  }
  const k = labSeeds.length;
  console.log(JSON.stringify({ levelId, diff, h, s: +((rw + (w + a) / 2) / k).toFixed(3), random: Math.round(rw / k * 100), good: [Math.round(w / k * 100), Math.round(a / k * 100)], best: [Math.round(ow / k * 100), Math.round(oa / k * 100)] }));
}
