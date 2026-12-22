#!/usr/bin/env python3
"""patch_rune.py ROOT: run once on the scratch Studio copy. Adds the Rune Golem's rune shield to the scratch
src/balance/sim.ts (W7-L2 brief, Dec 22, 2026). While the shield is up, every hit that is not a zap does RUNE_PASS of
its harm (default 0.33, a third; light and blasts too). A zap (electric damage) passes in full and breaks the shield for
RUNE_DOWN seconds (default 4); then it grows back. This is the draft of the rule stage 2 prewrites for game and Lab."""
import sys
p = sys.argv[1] + '/src/balance/sim.ts'
s = open(p).read()
if 'runeShield' in s: print('already patched'); sys.exit(0)
a = "    let typeResist = 0;\n    if (dType === 'fire') {"
assert s.count(a) == 1
s = s.replace(a, """    // W7-L2 brief: the rune shield (Rune Golem). A zap breaks it for a few seconds; any other hit is cut while it is up.
    if ((cfg as any).runeShield) {
      if (dType === 'electric') (cr as any).runeDownUntil = this.simClock + Number(process.env.RUNE_DOWN || 4);
      else if (!((cr as any).runeDownUntil > this.simClock)) dmg = dmg * Number(process.env.RUNE_PASS || 0.33);
    }
""" + a)
open(p, 'w').write(s); print('patched')
