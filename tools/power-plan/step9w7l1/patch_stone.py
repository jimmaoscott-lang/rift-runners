#!/usr/bin/env python3
"""patch_stone.py ROOT: run once on the scratch Studio copy. Adds the Vault Guardian's stone rule to the scratch
src/balance/sim.ts: a Rail slug does nothing to a creature marked railProof (as arrows do nothing to a creature with
arrowResist 1). This is the draft of the rule stage 2 prewrites for the game and the Lab. Lab only."""
import sys
p = sys.argv[1] + '/src/balance/sim.ts'
s = open(p).read()
if 'railProof' in s: print('already patched'); sys.exit(0)
a = "    let typeResist = 0;\n    if (dType === 'fire') {"
assert s.count(a) == 1
s = s.replace(a, "    if (dType === 'rail' && (cfg as any).railProof) return; // W7-L1 brief: stone, a Rail slug does nothing\n" + a)
open(p, 'w').write(s); print('patched')
