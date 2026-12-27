#!/bin/bash
# patch_scratch.sh SCRATCH: the one small edit this brief makes to the SCRATCH copy of the Studio (never the Studio itself).
# src/balance/testPlans.ts: Intel lines for the two new creatures, and the Nova Bomb's specialty for the fixed plans.
#   riftleech:  ['nova', 'mortar', 'starfall']          (towers that reach the road from outside the leech's jam range)
#   prismdrake: ['gammaray', 'arclance', 'phasesniper'] (they hit air and are not lasers; the best three per crystal in airtest.mts)
# Nothing else is needed: at Studio 9f75816 the Lab already fights a true-damage blast (the Ember Cannon's code with
# damageType 'true'), the jam rule on any creature that carries `jam` (S-330), laserResist 1 (a laser never aims at it), and it
# reads the level's trapPower rows 'chrono' and 'gammaray'.
S=$1
python3 - "$S" <<'P'
import sys
s=sys.argv[1]
f=s+'/src/balance/testPlans.ts'; t=open(f).read()
if 'riftleech' not in t:
    a="  shadelord: ['radar', 'phasesniper', 'tesla'],\n"; assert a in t
    t=t.replace(a,a+"  riftleech: ['nova', 'mortar', 'starfall'],\n  prismdrake: ['gammaray', 'arclance', 'phasesniper'],\n")
    b="  starfall: 'a',\n"; assert b in t
    t=t.replace(b,b+"  nova: 'a',\n")
    open(f,'w').write(t)
print('patched')
P
