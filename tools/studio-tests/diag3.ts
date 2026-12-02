import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
const [levelId, diff, bal, seedsArg] = process.argv.slice(2) as any;
const L: any = (LEVELS as any)[levelId];
const P = process.env.PATCH_FILE ? require('fs').readFileSync(process.env.PATCH_FILE, 'utf8') : process.env.PATCH; if (P) { new Function('L', P)(L); }
const acc = Number(process.env.ACC || TARGET_ACCURACY_BY_DIFF[diff]);
for (const s of String(seedsArg||'101').split(',').map(Number)) {
  const seed = getLabCellSeed(s, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(TARGET_ACCURACY_BY_DIFF[diff]));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(bal) } as any);
  const rand = r.allEvaluated.filter((e: any) => e.origin === 'random');
  const lostAt: any = {}; const leak: any = {}; let w1read = 0; const lossPerWave: number[] = [0,0,0,0,0,0,0,0];
  for (const e of rand) { const res = e.result; if (!res.win) { const k = res.wavesCleared + 1; lostAt[k] = (lostAt[k]||0)+1; }
    for (const [t, v] of Object.entries(res.leakedByType) as any) leak[t] = (leak[t]||0) + v.anchorDmg;
    res.waves.forEach((w: any, i: number) => { if (i < 8) lossPerWave[i] += w.anchorLost / rand.length; });
    w1read += (res.waves[0]?.crystalsFromReading||0)/rand.length; }
  console.log(`${s}: any ${Math.round(r.winRateRandom*100)} | lostAtWave ${JSON.stringify(lostAt)} | avg anchor lost per wave ${lossPerWave.map(x=>x.toFixed(1)).join(' ')} | leakDmg ${JSON.stringify(leak)} | w1read ${w1read.toFixed(0)}`);
}
