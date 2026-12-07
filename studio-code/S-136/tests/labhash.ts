// Prints one sha1 per Lab cell (every built level, four difficulties) for a Lab seed. Run from tests/: tsx labhash.ts
import { createHash } from 'crypto';
import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVEL_ORDER, LEVELS } from './scratch/src/data/level1';
const labSeed = Number(process.env.LABSEED || 101);
const only = process.env.LEVELS ? process.env.LEVELS.split(',') : null;
const levels = (LEVEL_ORDER as string[]).filter((id) => id !== 'placement' && (LEVELS as any)[id] && (!only || only.includes(id)));
for (const levelId of levels) for (const diff of DIFFICULTY_ORDER as any[]) {
  const acc = (TARGET_ACCURACY_BY_DIFF as any)[diff];
  const seed = getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
  const { durationMs, ...rest } = r;
  const h = createHash('sha1').update(JSON.stringify(rest)).digest('hex').slice(0, 12);
  console.log([labSeed, levelId, diff, h, Math.round(r.winRateRandom * 100), Math.round(r.balanceTarget.winRate * 100), Math.round(r.balanceTarget.anchorPct * 100)].join('\t'));
}
