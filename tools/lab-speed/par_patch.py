# Lab speed review: split the Power Plan's per-seed work out of evaluateSinglePass in a SCRATCH copy of
# src/balance/powerPlanRunner.ts, so each seed can run in its own worker and be combined in seed order.
# Never run this on the Studio clone.  Usage: python3 -I par_patch.py SCRATCH/src/balance/powerPlanRunner.ts
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)

# 1. The loop body's two heavy calls now read from a "part" (worked out here, or handed in).
i0 = s.index("    const botResult = runBalanceBot({\n      levelId: levelId as unknown as LevelId,")
i1 = s.index("    const vAny = botResult.winRateRandom;")
bot_call = s[i0:i1]
s = s[:i0] + "    const part = params.parts ? params.parts[i] : computePowerPlanSeedPart({ levelId, difficulty, balanceScale, excludedTypes, baseSeed });\n    const botResult = part.bot;\n\n" + s[i1:]
j0 = s.index("    for (const sSeed of simSeeds) {\n      const simRes = simulateBattle({")
j1 = s.index("      totalReplayedSims += 1;")
sim_call = s[j0:j1]
s = s[:j0] + "    for (let ri = 0; ri < simSeeds.length; ri++) {\n      const simRes = part.replays[ri];\n\n" + s[j1:]
rep("  labelPrefix: string;\n  onProgress?: (info: PowerPlanProgressInfo) => void;\n}): SinglePassEvaluation {",
    "  labelPrefix: string;\n  onProgress?: (info: PowerPlanProgressInfo) => void;\n  parts?: PowerPlanSeedPart[];\n}): SinglePassEvaluation {")

# 2. The per-seed job: the same two calls, unchanged, returning only the fields the loop reads.
sim_body = sim_call.replace("    for (const sSeed of simSeeds) {\n      const simRes = simulateBattle({", "    replays.push({ combatReport: simulateBattle({")
sim_body = sim_body.rstrip().rstrip(';') + ".combatReport });\n"
job = '''
export interface PowerPlanSeedPart {
  bot: {
    winRateRandom: number; optimalWinRate: number; optimalAnchorPct: number;
    goodWinRate: number; goodAnchorPct: number;
    balanceTarget: { winRate: number; anchorPct: number };
    optimal: { plan: TowerPlanItem[]; saveHeroPowers?: boolean };
    mostLeakedCreature?: { name: string };
  };
  replays: Array<{ combatReport: any }>;
}

export function computePowerPlanSeedPart(p: {
  levelId: PlannedLevelId; difficulty: DifficultyId; balanceScale: number; excludedTypes: string[]; baseSeed: number;
}): PowerPlanSeedPart {
  const { levelId, difficulty, balanceScale, excludedTypes, baseSeed } = p;
  const { ctx, extraDefenders, extraCreatures } = buildContext(levelId, excludedTypes);
  const acc = TARGET_ACCURACY_BY_DIFF[difficulty];
  const diffIdx = DIFFICULTY_ORDER.indexOf(difficulty);
  const accIdx = LAB_ACCURACIES.indexOf(acc);
  const startPlans = testPlanStarts(levelId as unknown as LevelId, difficulty, ctx);
  const cellSeed = getPowerPlanCellSeed(baseSeed, levelId, diffIdx, accIdx);
''' + bot_call + '''    const simSeeds = Array.from(
      { length: LAB_WORD_ROLL_SEEDS },
      (_, idx) => (((cellSeed * 2654435761 + idx * 1013904223) >>> 0) || idx + 1)
    );
    const replays: Array<{ combatReport: any }> = [];
    for (const sSeed of simSeeds) {
  ''' + sim_body + '''    }
  return {
    bot: {
      winRateRandom: botResult.winRateRandom, optimalWinRate: botResult.optimalWinRate,
      optimalAnchorPct: botResult.optimalAnchorPct, goodWinRate: botResult.goodWinRate,
      goodAnchorPct: botResult.goodAnchorPct,
      balanceTarget: { winRate: botResult.balanceTarget.winRate, anchorPct: botResult.balanceTarget.anchorPct },
      optimal: { plan: botResult.optimal.plan, saveHeroPowers: botResult.optimal.saveHeroPowers },
      mostLeakedCreature: botResult.mostLeakedCreature ? { name: botResult.mostLeakedCreature.name } : undefined,
    },
    replays,
  };
}

function evaluateSinglePass(params: {'''
rep("\nfunction evaluateSinglePass(params: {", job)

# 3. An async twin of runPowerPlan that asks a callback for the seed parts (the callback uses the workers).
k0 = s.index("export function runPowerPlan(options: RunPowerPlanOptions): PowerPlanRunResult {")
k1 = s.index("function fmtPctInt(")
twin = s[k0:k1]
twin = twin.replace("export function runPowerPlan(options: RunPowerPlanOptions): PowerPlanRunResult {",
  "export type SeedPartsFn = (levelId: PlannedLevelId, difficulty: DifficultyId, balanceScale: number, excludedTypes: string[], seeds: number[]) => Promise<PowerPlanSeedPart[]>;\n"
  "export async function runPowerPlanParallel(options: RunPowerPlanOptions, getParts: SeedPartsFn): Promise<PowerPlanRunResult> {")
assert twin.count("      const pass = evaluateSinglePass({\n") == 1 and twin.count("    chosenPass = evaluateSinglePass({\n") == 1
twin = twin.replace("      const pass = evaluateSinglePass({\n",
  "      const pass = evaluateSinglePass({\n        parts: await getParts(config.levelId, config.difficulty, roundedB, [], seeds),\n")
twin = twin.replace("    chosenPass = evaluateSinglePass({\n",
  "    chosenPass = evaluateSinglePass({\n      parts: await getParts(config.levelId, config.difficulty, requestedBalanceScale, excludedTypes, seeds),\n")
s = s[:k1] + twin + s[k1:]
open(p, 'w').write(s)
