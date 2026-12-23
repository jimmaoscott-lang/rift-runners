#!/usr/bin/env python3
"""patch_chrono.py ROOT: run once on the scratch Studio copy (stage 1b, Dec 23, 2026). The Chrono Tower's ring reads the level's
trapPower ('chrono'), so a level can weaken its harm and leave its slow alone. Missing = 1, no change on any older level.
Env DECAY overrides it. This is the draft of the rule stage 2 prewrites for game and Lab."""
import sys
p = sys.argv[1] + '/src/balance/sim.ts'; s = open(p).read()
if "trapPowerFor(this.level, 'chrono')" in s: print('already patched'); sys.exit(0)
a = """              this.damageCreature(cr, st.dps * rateBoost * dt, {
                damageType: 'frost',"""
assert s.count(a) == 1
s = s.replace(a, """              this.damageCreature(cr, st.dps * (def.type === 'chrono' ? Number(process.env.DECAY || trapPowerFor(this.level, 'chrono')) : 1) * rateBoost * dt, {
                damageType: 'frost',""")
open(p, 'w').write(s); print('patched')
