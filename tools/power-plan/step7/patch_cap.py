# Lab-only patch for a SCRATCH sim.ts (Dec 10, 2026, Mr. Scott's crystal limit): records the most crystals held
# at any point (peakCrystals in the result) and, with env CAP=1000, closes the Forge while crystals are at or above it
# (the rest of that reading block is skipped; skipped words counted in capSkips). Run after patch_sim.py.
import sys
p = sys.argv[1]; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
rep("    for (let i = 0; i < wordsCount; i++) {\n      const entry = this.pickSimulatedWord();",
    "    for (let i = 0; i < wordsCount; i++) {\n      if (process.env.CAP && this.crystals >= Number(process.env.CAP)) { (this as any).capSkips = ((this as any).capSkips || 0) + (wordsCount - i); break; }\n      const entry = this.pickSimulatedWord();")
rep("      this.crystals += pay;\n      readingCrystals += pay;",
    "      this.crystals += pay;\n      readingCrystals += pay;\n      (this as any).peak = Math.max((this as any).peak || 0, this.crystals);")
rep("        tickStatus = this.stepWaveTick(this.dt);\n",
    "        tickStatus = this.stepWaveTick(this.dt);\n        (this as any).peak = Math.max((this as any).peak || 0, this.crystals);\n")
rep("      const { readingCrystals, lockCrystals, extrasCrystals } = this.runPreWaveReading();\n",
    "      const { readingCrystals, lockCrystals, extrasCrystals } = this.runPreWaveReading();\n      (this as any).peak = Math.max((this as any).peak || 0, this.crystals);\n")
rep("      finalCrystals: this.crystals,", "      finalCrystals: this.crystals, peakCrystals: Math.max((this as any).peak || 0, this.crystals), capSkips: (this as any).capSkips || 0,")
open(p, 'w').write(s); print('cap patch ok')
