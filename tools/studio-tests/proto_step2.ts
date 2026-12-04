// Step 2 prototype (robot fix plan): new Lab measures on one cell, scratch only.
// Usage (from /home/claude/tests/scratch): node_modules/.bin/tsx ../proto_step2.ts LEVEL DIFF [LABSEED] [ACC] [READMODE]
import { runBalanceBot } from './scratch/src/balance/bot';
import { simulateBattle, SimResult } from './scratch/src/balance/sim';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';

const [levelId, diff, labSeedArg, accArg, modeArg] = process.argv.slice(2) as any;
const L: any = (LEVELS as any)[levelId];
const labSeed = Number(labSeedArg || 101);
const acc = Number(accArg || TARGET_ACCURACY_BY_DIFF[diff as keyof typeof TARGET_ACCURACY_BY_DIFF]);
const readMode = (modeArg || 'speak') as 'speak' | 'tap';
const FRESH = Number(process.env.FRESH || 20);
const curBal = L.balance?.[diff] ?? 1;

const t0 = Date.now();
const seed = getLabCellSeed(labSeed, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(TARGET_ACCURACY_BY_DIFF[diff as keyof typeof TARGET_ACCURACY_BY_DIFF]));
const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc as any, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
  refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', readMode } as any);
const tLab = Date.now() - t0;

const sim = (plan: any, s: number, save: boolean, bal?: number): SimResult => simulateBattle({
  levelId, difficulty: diff, towerPlan: plan, readingAccuracy: acc as any, dt: 0.05, seed: s, readMode,
  playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true,
  buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: save,
  overrideBalanceScale: bal } as any);
// Fresh rolls: seeds the Lab search never used.
const freshSeeds = Array.from({ length: FRESH }, (_, i) => ((seed * 40503 + (i + 1) * 2654435761 + 12345) >>> 0) || i + 99);

function summarize(name: string, ep: any) {
  const rs = freshSeeds.map((s) => sim(ep.plan, s, Boolean(ep.saveHeroPowers)));
  const n = rs.length;
  const win = rs.filter((x) => x.win).length / n;
  const anchor = rs.reduce((a, x) => a + x.finalAnchor, 0) / n / L.anchor;
  const unspent = rs.reduce((a, x) => a + x.finalCrystals, 0) / n;
  const waves = rs.reduce((a, x) => a + x.totalWavesRun, 0) / n;
  let read = 0, kill = 0;
  const perWave: number[] = [];
  const deathWave: Record<string, number> = {};
  for (const x of rs) {
    for (const w of x.waves) {
      read += w.crystalsFromReading + w.crystalsFromLocks;
      kill += w.crystalsFromKills + w.crystalsFromWaveBonus;
      perWave[w.wave - 1] = (perWave[w.wave - 1] || 0) + w.anchorLost / n;
    }
    if (!x.win) { const last = x.waves[x.waves.length - 1]; const k = last ? (last.isFinalWave ? 'Final' : String(last.wave)) : '?'; deathWave[k] = (deathWave[k] || 0) + 1; }
  }
  const towers = ep.plan.length;
  console.log(`${name}: fresh ${FRESH} rolls ${Math.round(win * 100)}W/${Math.round(anchor * 100)}A (Lab rolls ${name === 'best' ? Math.round(r.optimalWinRate * 100) + 'W/' + Math.round(r.optimalAnchorPct * 100) + 'A' : ''}) | kill share ${Math.round(100 * kill / (kill + read))}% | unspent ${Math.round(unspent)} | waves ${waves.toFixed(1)} | towers ${towers}`);
  console.log(`   Anchor lost per wave: ${perWave.map((v) => v.toFixed(1)).join(' ')} | lost on wave: ${JSON.stringify(deathWave)}`);
  return ep;
}

const t1 = Date.now();
summarize('best', r.optimal);
// Better good plan: 75th percentile of the random plans only (first tries), by score.
const randoms = (r.allEvaluated || []).filter((e: any) => e.origin === 'random');
if (randoms.length) {
  const sorted = [...randoms].sort((a: any, b: any) => a.score - b.score);
  summarize('good(random p75)', sorted[Math.floor(0.75 * (sorted.length - 1))]);
  summarize('good(random p90)', sorted[Math.floor(0.90 * (sorted.length - 1))]);
}
summarize('good(old p75 all)', r.good);
const tFresh = Date.now() - t1;

// Break-even health for the best plan: health scale where it wins half its rolls (8 fresh rolls per step).
const t2 = Date.now();
const winAt = (bal: number) => freshSeeds.slice(0, 8).filter((s) => sim(r.optimal.plan, s, Boolean(r.optimal.saveHeroPowers), bal).win).length / 8;
let lo = curBal * 0.5, hi = curBal * 3;
if (winAt(lo) < 0.5) console.log('break-even: below', lo.toFixed(2));
else if (winAt(hi) >= 0.5) console.log('break-even: above', hi.toFixed(2));
else {
  for (let i = 0; i < 7; i++) { const m = (lo + hi) / 2; if (winAt(m) >= 0.5) lo = m; else hi = m; }
  console.log(`break-even health ${((lo + hi) / 2).toFixed(3)} = ${((lo + hi) / 2 / curBal).toFixed(2)} x today's ${curBal}`);
}
console.log(`random plans win ${Math.round(r.winRateRandom * 100)} | time lab ${tLab} ms, fresh ${tFresh} ms, break-even ${Date.now() - t2} ms`);
