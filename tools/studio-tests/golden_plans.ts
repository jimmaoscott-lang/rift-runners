// Golden plans (robot fix plan idea 48). Claude-side tool, no AI Studio prompt.
// Saves fixed plans per level and difficulty, then replays them after each sync to flag surprise changes.
// From /home/claude/tests (scratch = Studio copy with bot.ts returning allEvaluated):
//   scratch/node_modules/.bin/tsx golden_plans.ts save  OUT.json [LEVELS]
//   scratch/node_modules/.bin/tsx golden_plans.ts check IN.json
// Plans saved per target cell: the robot's best plan and the 90th-percentile random plan (Lab seed 101).
// Each plan replays on 20 fixed rolls at the level's current health. A change of more than 1 win in 20,
// or more than 5 Anchor points on average, is flagged.
import * as fs from 'fs';
import { runBalanceBot } from './scratch/src/balance/bot';
import { simulateBattle } from './scratch/src/balance/sim';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVEL_ORDER, LEVELS } from './scratch/src/data/level1';

const [mode, file, levelsArg] = process.argv.slice(2);
const ROLLS = Array.from({ length: 20 }, (_, i) => 7001 + i * 7919);

function replay(levelId: string, diff: string, plan: any, save: boolean) {
  const L: any = (LEVELS as any)[levelId];
  const acc = (TARGET_ACCURACY_BY_DIFF as any)[diff];
  let wins = 0, anchor = 0;
  for (const s of ROLLS) {
    const r = simulateBattle({ levelId, difficulty: diff, towerPlan: plan, readingAccuracy: acc, dt: 0.05, seed: s, readMode: 'speak',
      playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true,
      buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: save } as any);
    if (r.win) wins++;
    anchor += r.finalAnchor / L.anchor;
  }
  return { wins, anchorPct: Math.round((anchor / ROLLS.length) * 100) };
}

if (mode === 'save') {
  const levels = levelsArg ? levelsArg.split(',') : LEVEL_ORDER.filter((id: string) => id !== 'placement' && (LEVELS as any)[id]);
  const out: any[] = [];
  // Env DIFFS=easy,hard saves only those difficulties, so four saves can run at once (golden_merge.py joins them).
  const diffs = process.env.DIFFS ? DIFFICULTY_ORDER.filter((d: string) => process.env.DIFFS!.split(',').includes(d)) : DIFFICULTY_ORDER;
  for (const levelId of levels) for (const diff of diffs) {
    const acc = (TARGET_ACCURACY_BY_DIFF as any)[diff];
    const seed = getLabCellSeed(101, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(acc));
    const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
      refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
      useHeroPowers: true, seed, robotMode: 'mr_scott' } as any);
    const randoms = (r.allEvaluated || []).filter((e: any) => e.origin === 'random').sort((a: any, b: any) => a.score - b.score);
    const p90 = randoms[Math.floor(0.9 * (randoms.length - 1))];
    for (const [name, ep] of [['best', r.optimal], ['first-try p90', p90]] as any) {
      const save = Boolean(ep.saveHeroPowers);
      const res = replay(levelId, diff, ep.plan, save);
      out.push({ levelId, diff, name, save, plan: ep.plan, ...res });
      console.log(`${levelId} ${diff} ${name}: ${res.wins}/20 wins, ${res.anchorPct}% Anchor`);
    }
  }
  fs.writeFileSync(file, JSON.stringify(out));
} else {
  const saved = JSON.parse(fs.readFileSync(file, 'utf8'));
  let flags = 0;
  for (const g of saved) {
    if (!(LEVELS as any)[g.levelId]) { console.log(`${g.levelId} missing`); flags++; continue; }
    const now = replay(g.levelId, g.diff, g.plan, g.save);
    const moved = Math.abs(now.wins - g.wins) > 1 || Math.abs(now.anchorPct - g.anchorPct) > 5;
    if (moved) flags++;
    console.log(`${moved ? 'MOVED' : 'same '} ${g.levelId} ${g.diff} ${g.name}: was ${g.wins}/20 ${g.anchorPct}%, now ${now.wins}/20 ${now.anchorPct}%`);
  }
  console.log(`${flags} plan(s) moved`);
}
