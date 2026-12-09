// Fix round 4 (Dec 8, 2026): one health retune for Worlds 1 to 3 after the Rail cut and the kill cap.
// Goal: keep each cell as hard as it is today for a good typical defense (the Lab robot's 75th-percentile plan,
// at the difficulty's target reader), so the feel Mr. Scott approved stays, while the Rail stack and "stop reading"
// lose their edge.
// Usage: BASE=<unpatched copy> NEW=<patched copy> tsx retune_cell.mts LEVEL DIFF
// Prints one JSON line: today's health and score, the chosen health, its score, and every try.
// Score (env METRIC): 'mix' (default) = random-plan win share + half of (good win + good Anchor), 0..2: random
// plans saturate near 100% on Easy and near 0% on Expert, the good plan saturates at 100/100, so the mix stays
// sensitive everywhere. 'random' = share of the Lab's random plans that win, x2 (0..2), the Lab's own
// real-level grade and rarely at 100%; 'good' = good win rate + good Anchor share (0..2). The first try used 'good'
// and stalled on cells already at 100/100. Averaged over Lab seeds 101 and 202 (env LABSEEDS). Tolerance env TOL.
const B: any = await import(`${process.env.BASE}/src/balance/bot.ts`);
const N: any = await import(`${process.env.NEW}/src/balance/bot.ts`);
const BL: any = await import(`${process.env.BASE}/src/balance/labRunner.ts`);
const BT: any = await import(`${process.env.BASE}/src/balance/labTypes.ts`);
const L: any = await import(`${process.env.BASE}/src/data/level1.ts`);
const [levelId, diff] = process.argv.slice(2);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const labSeeds = (process.env.LABSEEDS || '101,202').split(',').map(Number);
const cur = L.LEVELS[levelId].balance[diff];
function score(mod: any, scale: number) {
  let w = 0, a = 0, ow = 0, oa = 0, rw = 0;
  for (const ls of labSeeds) {
    const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
    const r = mod.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
      refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: scale });
    rw += r.winRateRandom; w += r.goodWinRate; a += r.goodAnchorPct; ow += r.optimalWinRate; oa += r.optimalAnchorPct;
  }
  const k = labSeeds.length;
  const M = process.env.METRIC || 'mix';
  const s = M === 'good' ? (w + a) / k : M === 'random' ? (2 * rw) / k : (rw + (w + a) / 2) / k;
  return { s: +s.toFixed(3), random: Math.round((rw / k) * 100), good: [Math.round((w / k) * 100), Math.round((a / k) * 100)], best: [Math.round((ow / k) * 100), Math.round((oa / k) * 100)] };
}
const t0 = Date.now(); for (const h of (process.env.HS||"").split(",").map(Number)) console.log(h, JSON.stringify(score(N, h))); console.log("target", JSON.stringify(score(B, cur))); process.exit(0);
const target = score(B, cur);
const tries: any[] = [];
const r2 = (x: number) => Math.round(x * 1000) / 1000;
const TOL = Number(process.env.TOL || 0.06);
let lo = r2(cur * 0.45), hi = r2(cur * 1.25);
let pick = { h: cur, ...score(N, cur) }; tries.push(pick);
if (Math.abs(pick.s - target.s) > TOL) {
  // health up makes it harder (lower score). Bisect toward the target score.
  if (pick.s < target.s) hi = cur; else lo = cur;
  for (let i = 0; i < 7; i++) {
    const h = r2((lo + hi) / 2);
    const t = { h, ...score(N, h) }; tries.push(t);
    if (Math.abs(t.s - target.s) < Math.abs(pick.s - target.s)) pick = t;
    if (Math.abs(t.s - target.s) <= TOL) break;
    if (t.s < target.s) hi = h; else lo = h;
  }
}
console.log(JSON.stringify({ levelId, diff, cur, target, chosen: pick.h, chosenScore: pick, change: Math.round((pick.h / cur - 1) * 100), tries, ms: Date.now() - t0 }));
