// Wave what-if (Claude, Dec 2). Runs the Studio Lab bot on one cell with a patched wave list, over several seeds.
// Usage from /home/claude/tests/scratch: PATCH='<js using L (level) >' npx tsx ../wavevar.ts LEVEL DIFF BAL [SEEDS=101,202,303,404] [START]
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getRampTarget, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
const [levelId, diff, bal, seedsArg, sc] = process.argv.slice(2) as any;
const L: any = (LEVELS as any)[levelId];
const P = process.env.PATCH_FILE ? require('fs').readFileSync(process.env.PATCH_FILE, 'utf8') : process.env.PATCH; if (P) { new Function('L', P)(L); }
const acc = Number(process.env.ACC || TARGET_ACCURACY_BY_DIFF[diff]);
const seeds = String(seedsArg || '101,202,303,404').split(',').map(Number);
const res: any[] = [];
for (const s of seeds) {
  const seed = getLabCellSeed(s, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(TARGET_ACCURACY_BY_DIFF[diff]));
  const r = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(bal),
    overrideStartCrystals: sc ? Number(sc) : undefined } as any);
  res.push({ any: Math.round(r.winRateRandom * 100), win: Math.round(r.balanceTarget.winRate * 100), anchor: Math.round(r.balanceTarget.anchorPct * 100) });
}
const avg = (k: string) => Math.round(res.reduce((a, r) => a + r[k], 0) / res.length);
console.log(`${levelId} ${diff} ${bal} acc${acc} | any avg ${avg('any')} [${res.map(r => r.any)}] t ${getAnyPlanWinTarget(levelId, diff).toFixed(1)} | wins [${res.map(r => r.win)}] | anchor [${res.map(r => r.anchor)}] rampT ${getRampTarget(levelId, diff)} | ${process.env.TAG || ''}`);
