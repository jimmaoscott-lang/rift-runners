// bot.mts LEVEL DIFF MODE(speak|tap) LABSEED TAG : one full robot search (Lab main settings, mr_scott robot) on the built level.
// env ROOT = Studio copy. Prints one JSON line; writes the robot's best plan to plans/LEVEL_DIFF_MODE_LABSEED_TAG.json
import * as fs from 'fs';
const root = process.env.ROOT!;
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const [levelId, diff, mode, lsS, tag] = process.argv.slice(2);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const ls = Number(lsS);
const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const t0 = Date.now();
const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', readMode: mode });
const inc = (res: any) => res.waves.reduce((a: number, w: any) => a + w.crystalsFromReading + w.crystalsFromLocks, 0);
const rp = r.randomPlansEvaluated;
const mean = (xs: number[]) => xs.reduce((a, b) => a + b, 0) / (xs.length || 1);
fs.writeFileSync(`/home/claude/tests/w5rune/plans/${levelId}_${diff}_${mode}_${ls}_${tag}.json`, JSON.stringify(r.optimal.plan));
console.log(JSON.stringify({ tag, levelId, diff, mode, acc, labSeed: ls, runeRate: L.LEVELS[levelId].runeRate, runes: L.LEVELS[levelId].runes.length, health: L.LEVELS[levelId].balance[diff],
  winAll: +r.winRateAll.toFixed(4), winRnd: +r.winRateRandom.toFixed(4), bestWin: r.optimalWinRate, bestAnchorPct: +r.optimalAnchorPct.toFixed(3),
  rndAnchor: +mean(rp.map((p: any) => p.result.finalAnchor)).toFixed(2), maxAnchor: rp[0]?.result.maxAnchor,
  rndReadInc: Math.round(mean(rp.map((p: any) => inc(p.result)))), rndWaves: +mean(rp.map((p: any) => p.result.waves.length)).toFixed(2),
  n: r.evaluatedCount, sec: Math.round((Date.now() - t0) / 1000) }));
