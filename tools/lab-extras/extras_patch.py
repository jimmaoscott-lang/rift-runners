#!/usr/bin/env python3
"""Apply the S-124 reading extras rule to a SCRATCH copy of the Studio (never the Studio clone).

Usage: python3 -I extras_patch.py /path/to/copy/src/balance/sim.ts
Copies readingExtras.ts (next to this script) into the same folder and patches sim.ts:
  - imports the rule, adds an extras rule, its own random stream and a sealPaid flag,
  - runPreWaveReading pays the gap's battle order or scout report and the Rift Seal after the words,
  - the pay is added to crystals and to crystalsFromReading; levels with extras also get
    crystalsFromExtras on each wave snapshot (levels without extras get no new field, so their
    results, hashes included, stay identical).
Env MEASURE=1 also exports buildContext from powerPlanRunner.ts (measurement only, no number changes).
"""
import os
import shutil
import sys

sim_path = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
shutil.copy(os.path.join(here, 'readingExtras.ts'), os.path.join(os.path.dirname(sim_path), 'readingExtras.ts'))

src = open(sim_path).read()


def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:70]!r}')
    src = src.replace(old, new)


rep("} from '../data/level1';\n",
    "} from '../data/level1';\n"
    "import {\n"
    "  getGapExtra,\n"
    "  getReadingExtrasRule,\n"
    "  ORDER_WORD_EQ,\n"
    "  ReadingExtrasRule,\n"
    "  SCOUT_QUESTION_WORD_EQ,\n"
    "  SCOUT_READ_WORD_EQ,\n"
    "  SEAL_WORD_EQ,\n"
    "} from './readingExtras';\n")

rep("  upgradesBought: number;\n}\n\nexport interface SimResult {",
    "  upgradesBought: number;\n"
    "  /** Lab only (S-124): crystals from battle orders, scout reports and the Rift Seal in this gap.\n"
    "   *  Already included in crystalsFromReading. Present only on levels that have these extras. */\n"
    "  crystalsFromExtras?: number;\n"
    "}\n\nexport interface SimResult {")

rep("  private readonly hpRng: () => number;\n",
    "  private readonly hpRng: () => number;\n"
    "  // Reading extras (S-124): battle orders, scout reports, Rift Seal. Own random stream.\n"
    "  private readonly extras: ReadingExtrasRule | null;\n"
    "  private readonly extrasRng: () => number;\n"
    "  private readonly extrasWaveCount: number;\n"
    "  private sealPaid = false;\n")

rep("    this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);\n",
    "    this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);\n"
    "    this.extras = getReadingExtrasRule(level);\n"
    "    this.extrasRng = createRng((((input.seed ?? 1) ^ 0x2c1b3c6d) >>> 0) || 11);\n"
    "    this.extrasWaveCount = Math.max(getLevelWaves(level, this.difficulty).length, level.minWaves);\n")

rep("  private runPreWaveReading(): { readingCrystals: number; lockCrystals: number } {",
    "  // Reading extras (S-124). Crystals only, counted as word reads. Called after the gap's words.\n"
    "  private runReadingExtras(curAccuracy: number): number {\n"
    "    const rule = this.extras!;\n"
    "    const nextWave = this.wave + 1;\n"
    "    const cleanBase = this.readMode === 'speak' ? FORGE_CONFIG.speak : FORGE_CONFIG.real;\n"
    "    const missBase = FORGE_CONFIG.real * FORGE_CONFIG.helpShare;\n"
    "    const payEq = (eq: number, base: number) => Math.round(eq * base * this.payMult);\n"
    "    let pay = 0;\n"
    "    const kind = getGapExtra(rule, nextWave, this.extrasWaveCount);\n"
    "    if (kind === 'order') {\n"
    "      pay += this.extrasRng() < curAccuracy\n"
    "        ? payEq(ORDER_WORD_EQ, cleanBase)\n"
    "        : payEq(ORDER_WORD_EQ, missBase);\n"
    "    } else if (kind === 'scout') {\n"
    "      pay += payEq(SCOUT_READ_WORD_EQ[rule.worldNum] ?? 3, cleanBase);\n"
    "      pay += this.extrasRng() < curAccuracy\n"
    "        ? payEq(SCOUT_QUESTION_WORD_EQ, FORGE_CONFIG.speak)\n"
    "        : payEq(SCOUT_QUESTION_WORD_EQ, missBase);\n"
    "    }\n"
    "    if (rule.seal && !this.sealPaid && this.locksReady && nextWave >= this.level.minWaves) {\n"
    "      this.sealPaid = true;\n"
    "      pay += payEq(SEAL_WORD_EQ[rule.worldNum] ?? 10, cleanBase);\n"
    "    }\n"
    "    return pay;\n"
    "  }\n\n"
    "  private runPreWaveReading(): { readingCrystals: number; lockCrystals: number; extrasCrystals: number } {")

rep("    return { readingCrystals, lockCrystals };\n",
    "    let extrasCrystals = 0;\n"
    "    if (this.extras && !this.bonusActive) {\n"
    "      extrasCrystals = this.runReadingExtras(curAccuracy);\n"
    "      this.crystals += extrasCrystals;\n"
    "      readingCrystals += extrasCrystals;\n"
    "    }\n\n"
    "    return { readingCrystals, lockCrystals, extrasCrystals };\n")

rep("      const { readingCrystals, lockCrystals } = this.runPreWaveReading();\n",
    "      const { readingCrystals, lockCrystals, extrasCrystals } = this.runPreWaveReading();\n")

rep("        upgradesBought: waveUpgradesBought,\n      });\n",
    "        upgradesBought: waveUpgradesBought,\n"
    "        ...(this.extras ? { crystalsFromExtras: extrasCrystals } : {}),\n"
    "      });\n")

open(sim_path, 'w').write(src)
print('patched', sim_path)

if os.environ.get('MEASURE') == '1':
    ppr = os.path.join(os.path.dirname(sim_path), 'powerPlanRunner.ts')
    t = open(ppr).read()
    if 'export function buildContext(' not in t:
        assert t.count('\nfunction buildContext(') == 1
        t = t.replace('\nfunction buildContext(', '\nexport function buildContext(')
        open(ppr, 'w').write(t)
        print('measure: exported buildContext in', ppr)
