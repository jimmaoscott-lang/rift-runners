// Lab-only (Dec 10, 2026): the most crystals a robot player holds on one level and difficulty, for Mr. Scott's
// 1,000 crystal limit. Needs a scratch copy patched with patch_cap.py (peakCrystals) and bot.ts returning
// randomPlansEvaluated. Usage: ROOT=/home/claude/tests/scratch2 tsx peak.mts LEVEL DIFF [BAL|cur] [WAVES]  (env ACC, LABSEED)
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch2';
const [levelId, diff, balS = 'cur', wavesFile] = process.argv.slice(2);
if (levelId === 'w3-l6' && wavesFile) await apply(root, wavesFile);
const N: any = await import(`${root}/src/balance/bot.ts`); const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`); const L: any = await import(`${root}/src/data/level1.ts`);
const acc = process.env.ACC ? Number(process.env.ACC) : BT.TARGET_ACCURACY_BY_DIFF[diff];
const ls = Number(process.env.LABSEED || 101);
const accIdx = Math.max(0, BT.LAB_ACCURACIES.indexOf(acc));
const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), accIdx);
const bal = balS === 'cur' ? L.LEVELS[levelId].balance[diff] : Number(balS);
const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: bal });
const pk = (r.randomPlansEvaluated || []).map((e: any) => e.result.peakCrystals).sort((a: number, b: number) => a - b);
const skips = (r.randomPlansEvaluated || []).filter((e: any) => e.result.capSkips > 0).length;
const q = (f: number) => pk[Math.min(pk.length - 1, Math.floor(f * pk.length))];
console.log(JSON.stringify({ levelId, diff, acc, start: L.LEVELS[levelId].startCrystals, best: r.optimal.result.peakCrystals, good: r.good?.result?.peakCrystals,
  randMedian: q(0.5), rand95: q(0.95), randMax: pk[pk.length - 1], over1000: pk.filter((x: number) => x >= 1000).length, n: pk.length, capHitPlans: skips,
  bestWin: r.optimalWinRate }));
