# Lab speed review: add counters to a SCRATCH copy of the Studio's src/balance/sim.ts (never the clone).
# Counts battles, steps, battle time, time before the first step (set-up), and exact repeat battles
# (same plan, roll, health and settings). Read the totals from globalThis.__C after a run.
# Also labels each battle with what it was for (bot.ts, labExtras.ts, powerPlanRunner.ts in the same copy).
# Usage: python3 -I instrument_patch.py SCRATCH/src/balance/sim.ts
import sys
p = sys.argv[1]; s = open(p).read()
a = "export function simulateBattle(input: SimInput): SimResult {\n  return new HeadlessBattleSim(input).run();\n}"
assert a in s
b = '''export function simulateBattle(input: SimInput): SimResult {
  const C: any = ((globalThis as any).__C ??= { sims: 0, ticks: 0, ms: 0, dup: 0, seen: new Map(), simSec: 0, waves: 0 });
  const key = JSON.stringify([input.levelId, input.difficulty, input.towerPlan, input.readingAccuracy, input.seed,
    input.overrideBalanceScale, input.overrideStartCrystals, input.saveHeroPowersForFinal, input.dials,
    input.extraLevel?.defenders, input.readMode, input.useHeroPowers, input.buyDuringWaves, input.spendLeftoverCrystals, input.preservePlanOrder]);
  C.seen.set(key, (C.seen.get(key) || 0) + 1);
  if (C.seen.get(key) > 1) C.dup += 1;
  const t0 = performance.now();
  const r = new HeadlessBattleSim(input).run();
  const dtMs = performance.now() - t0; C.ms += dtMs; C.sims += 1;
  const ph = (globalThis as any).__PH || 'other'; const b = ((C.by ??= {})[ph] ??= { n: 0, ms: 0 }); b.n += 1; b.ms += dtMs;
  for (const w of r.waves) { C.simSec += w.durationSec; C.waves += 1; }
  return r;
}'''
s = s.replace(a, b)
a2 = "  private stepWaveTick(dt: number): 'running' | 'wave_cleared' | 'anchor_fell' {\n"
assert a2 in s
s = s.replace(a2, a2 + "    const C: any = (globalThis as any).__C; if (C) { C.ticks += 1; C.crTicks = (C.crTicks || 0) + this.creatures.length; C.defTicks = (C.defTicks || 0) + this.defenders.length; }\n")
open(p, 'w').write(s)

import os
d = os.path.dirname(p)
def patch(name, pairs):
    f = os.path.join(d, name); t = open(f).read()
    for a, b in pairs:
        assert t.count(a) >= 1, (name, a); t = t.replace(a, b)
    open(f, 'w').write(t)
PH = "(globalThis as any).__PH = "
patch('bot.ts', [
  ("    const result = runSimWithSeed(plan, primarySimSeed, saveHeroPowers);",
   "    " + PH + "origin === 'random' ? '1 random plans, shared roll' : origin === 'opening' ? '3 openings and start plans' : '4 refine rounds';\n    const result = runSimWithSeed(plan, primarySimSeed, saveHeroPowers);"),
  ("    const ownRollResult = runSimWithSeed(entry.evalPlan.plan, ownRollSeed, saveHeroPowers);",
   "    " + PH + "'2 random plans, own roll';\n    const ownRollResult = runSimWithSeed(entry.evalPlan.plan, ownRollSeed, saveHeroPowers);"),
  ("        const ownRollResult = runSimWithSeed(\n          entry.evalPlan.plan,\n          rollSeed,",
   "        " + PH + "'3 openings and start plans';\n        const ownRollResult = runSimWithSeed(\n          entry.evalPlan.plan,\n          rollSeed,"),
  ("    const saveHero = overrideSaveHero ?? Boolean(ep.saveHeroPowers);",
   "    " + PH + "'5 final checks on 5 rolls';\n    const saveHero = overrideSaveHero ?? Boolean(ep.saveHeroPowers);"),
])
patch('labExtras.ts', [("    const res = simulateBattle({", "    " + PH + "(overrideBalanceScale === undefined ? '6 fresh rolls' : '7 break-even health');\n    const res = simulateBattle({")])
patch('powerPlanRunner.ts', [("      const simRes = simulateBattle({", "      " + PH + "'8 damage report replays';\n      const simRes = simulateBattle({")])
