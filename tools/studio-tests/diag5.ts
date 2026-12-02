import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
const [levelId, diff, bal, s] = process.argv.slice(2) as any;
const L: any = (LEVELS as any)[levelId];
const P = process.env.PATCH_FILE ? require('fs').readFileSync(process.env.PATCH_FILE, 'utf8') : ''; if (P) new Function('L', P)(L);
const seed = getLabCellSeed(Number(s||101), levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(TARGET_ACCURACY_BY_DIFF[diff]));
const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: TARGET_ACCURACY_BY_DIFF[diff], randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
  refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(bal) } as any);
for (const [nm, rs] of [['best', r.bestMulti], ['good', r.goodMultiR]] as any) for (const res of rs)
  console.log(nm, res.outcome, 'anchor', res.finalAnchor, 'cleared', res.wavesCleared, 'locks', res.locksReady, 'lost/wave', res.waves.map((w: any) => w.anchorLost + (w.isFinalWave ? 'F' : '')).join(' '), JSON.stringify(res.leakedByType));
