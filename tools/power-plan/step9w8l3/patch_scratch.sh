#!/bin/bash
# patch_scratch.sh SCRATCH: the one small edit this brief makes to the SCRATCH copy of the Studio (never the Studio itself).
# src/balance/testPlans.ts: Intel lines for the two new creatures, and the Starfall Array's specialty for the fixed plans.
#   rifthydra: ['starfall', 'mortar', 'photonspire']   (blasts and the photon chain catch the three Null Swarm that come out)
#   shadelord: ['radar', 'phasesniper', 'tesla']       (the Radar shows it, the Phase Sniper sees it alone, a zap passes its shield)
# Nothing else is needed: at Studio 7abc826 the Lab already fights a true-damage blast (the Photon Cannon's code), a split,
# a hidden creature and a shield, and it already reads the level's trapPower rows 'chrono' and 'gammaray'.
S=$1
python3 - "$S" <<'P'
import sys
s=sys.argv[1]
f=s+'/src/balance/testPlans.ts'; t=open(f).read()
if 'rifthydra' not in t:
    a="  mirrorknight: ['photonspire', 'arclance', 'phasesniper'],\n"; assert a in t
    t=t.replace(a,a+"  rifthydra: ['starfall', 'mortar', 'photonspire'],\n  shadelord: ['radar', 'phasesniper', 'tesla'],\n")
    b="  photonspire: 'a',\n"; assert b in t
    t=t.replace(b,b+"  starfall: 'a',\n")
    open(f,'w').write(t)
print('patched')
P
