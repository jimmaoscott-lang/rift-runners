// Fix round 4 (Dec 8, 2026): check retuned health on Lab seeds the retune did not use.
// Usage: BASE=<unpatched> NEW=<patched> LABSEEDS=303,404 tsx holdout.mts LEVEL DIFF NEW_HEALTH
// Prints today (BASE at its own health) and after (NEW at NEW_HEALTH): random-plan wins, good and best plans, mixed score.
const B: any = await import(`${process.env.BASE}/src/balance/bot.ts`);
const N: any = await import(`${process.env.NEW}/src/balance/bot.ts`);
const BL: any = await import(`${process.env.BASE}/src/balance/labRunner.ts`);
const BT: any = await import(`${process.env.BASE}/src/balance/labTypes.ts`);
const L: any = await import(`${process.env.BASE}/src/data/level1.ts`);
const [levelId, diff, hArg] = process.argv.slice(2);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const labSeeds = (process.env.LABSEEDS || '303,404').split(',').map(Number);
function score(mod: any, scale: number) {
  let w = 0, a = 0, ow = 0, oa = 0, rw = 0;
  for (const ls of labSeeds) {
    const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
    const r = mod.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
      refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: scale });
    rw += r.winRateRandom; w += r.goodWinRate; a += r.goodAnchorPct; ow += r.optimalWinRate; oa += r.optimalAnchorPct;
  }
  const k = labSeeds.length, p = (x: number) => Math.round((x / k) * 100);
  return { s: +((rw + (w + a) / 2) / k).toFixed(3), random: p(rw), good: [p(w), p(a)], best: [p(ow), p(oa)] };
}
const cur = L.LEVELS[levelId].balance[diff];
console.log(JSON.stringify({ levelId, diff, cur, h: Number(hArg), today: score(B, cur), after: score(N, Number(hArg)) }));
