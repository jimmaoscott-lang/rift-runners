// Lab-only: why random plans lose on W3-L6 (needs the scratch bot.ts to return randomPlansEvaluated).
import { apply } from '/home/claude/rift-runners/tools/power-plan/step8w4/setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [diff, balS, wavesFile] = process.argv.slice(2);
await apply(root, wavesFile);
const N: any = await import(`${root}/src/balance/bot.ts`); const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`); const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const seed = BL.getLabCellSeed(101, 'w4-l1', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const r = N.runBalanceBot({ levelId: 'w4-l1', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: 1, mutationsPerPlan: 1, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS, useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(balS) });
const rp: any[] = r.randomPlansEvaluated || []; const leak: Record<string, number> = {}; const lostWave: Record<string, number> = {}; let lost = 0;
for (const e of rp) { const res = e.result; if (res.win) continue; lost++;
  for (const [k, v] of Object.entries<any>(res.leakedByType || {})) leak[k] = (leak[k] || 0) + v.anchorDmg;
  const w = String(res.wavesCleared + 1); lostWave[w] = (lostWave[w] || 0) + 1; }
console.log(JSON.stringify({ diff, n: rp.length, lost, leak: Object.fromEntries(Object.entries(leak).sort((a, b) => b[1] - a[1])), lostWave, keys: Object.keys(rp[0]?.result || {}) }));
