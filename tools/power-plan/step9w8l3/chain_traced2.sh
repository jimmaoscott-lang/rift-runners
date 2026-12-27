#!/bin/bash
# chain_traced2.sh: Rule 3 at Hard 0.56 (stage 1b, Dec 27), after chain_traced.sh: control and the ten named towers on 8 seeds,
# then every other tower on the two seeds where the control is highest. Then the same question at Hard 0.42 on 4 seeds for seven
# towers, where the robot wins about 40% and a missing tower has room to show. (The control at 0.58 was run first: r3_058_control.txt.)
. ./env_traced.sh; W=./waves_traced.json; O=results/traced; S8="101 202 303 404 505 606 707 808"
NAMED="starfall gammaray mortar plasma tesla golem radar flame photon missile"
OTHERS="acid arclance archer chrono cryo drone ember flak foam fog frost gravity harpoon ion laser lens orbital phasesniper photonspire prism rail rocket shocktrap sonic spike"
D=$O/r3_056
for s in $S8; do echo none $s; done | P=4 ./r3q.sh $W $D hard 0.56 > ${D}_control.txt 2>&1
{ for s in $S8; do for t in $NAMED; do echo $t $s; done; done; } | P=4 ./r3q.sh $W $D hard 0.56 > $D.txt 2>&1
echo named > $O/chain2_named.done
TOP=$(python3 -c "
import json,glob,os
c={os.path.basename(f)[5:-4]:json.loads([l for l in open(f) if l.startswith('{')][0])['win'] for f in glob.glob('$D/none_*.out')}
print(' '.join(sorted(c,key=lambda s:-c[s])[:2]))")
echo "seeds for the other towers: $TOP" > ${D}_others.txt
{ for t in $OTHERS; do for s in $TOP; do echo $t $s; done; done; } | P=4 ./r3q.sh $W $D hard 0.56 > $D.txt 2>&1
echo others > $O/chain2_others.done
{ for s in 101 202 303 404; do for t in none starfall gammaray mortar plasma tesla golem radar; do echo $t $s; done; done; } | P=4 ./r3q.sh $W $O/r3_042 hard 0.42 > $O/r3_042.txt 2>&1
echo done > $O/chain2.done
