// Fix round 4 (Dec 8, 2026): where crystals come from, and how far a plan gets with no reading.
// Usage: ROOT=<copy> tsx income_check.mts PLANS.json LEVEL DIFF     (PLANS.json from rail_stack.mts search)
// Prints, for the top 5 saved plans over 8 seeds: at the difficulty's target accuracy the reading share of
// crystals earned (reading + locks + wave bonus count as reading; kills apart), and at accuracy 0 (the student
// stops reading) the win rate and average waves cleared.
const ROOT = process.env.ROOT!;
const sim: any = await import(`${ROOT}/src/balance/sim.ts`);
import { readFileSync } from 'node:fs';
const [file, levelId, diff] = process.argv.slice(2);
const ACC = ({ easy: 0.4, normal: 0.6, hard: 0.8, expert: 1.0 } as any)[diff];
const d = JSON.parse(readFileSync(file, 'utf8'));
const seeds = [1, 2, 3, 4, 5, 6, 7, 8];
const run = (plan: any, acc: number, seed: number) => sim.simulateBattle({ levelId, difficulty: diff, towerPlan: plan, readingAccuracy: acc, seed,
  strictBuildOrder: false, validatePlacement: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true });
let read = 0, kill = 0, bonus = 0, w0 = 0, waves0 = 0, n = 0;
for (const e of d.top20.slice(0, 5)) for (const s of seeds) {
  const r = run(e.plan, ACC, s);
  for (const w of r.waves) { read += w.crystalsFromReading + w.crystalsFromLocks; kill += w.crystalsFromKills; bonus += w.crystalsFromWaveBonus; }
  const z = run(e.plan, 0, s); if (z.win) w0++; waves0 += z.wavesCleared; n++;
}
const tot = read + kill + bonus;
console.log(JSON.stringify({ levelId, diff, readingPct: Math.round((read / tot) * 100), killPct: Math.round((kill / tot) * 100), waveBonusPct: Math.round((bonus / tot) * 100), noReadWin: Math.round((w0 / n) * 100), noReadWaves: +(waves0 / n).toFixed(1) }));
