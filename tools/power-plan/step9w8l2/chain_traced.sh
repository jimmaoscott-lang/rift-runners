#!/bin/bash
# chain_traced.sh: the long robot runs of stage 1b on the traced map and mix v6 (about 20 minutes on 4 cores).
. ./env.sh; W=./waves_traced.json; O=results/traced
P=4 ./sw.sh $W $O/robot_final "101 202 303 404" "normal:0.38 normal:0.42 easy:0.16 easy:0.20" > $O/robot_ne.txt 2>&1
# Rule 3 at Hard 0.52: control and the three towers in question on 8 seeds, every other tower on 2 seeds with a high control, so a fail can show.
{ for s in 101 202 303 404 505 606 707 808; do for t in none arclance photonspire gammaray; do echo $t $s; done; done
  for t in acid chrono cryo gravity fog frost radar flak photon plasma rail tesla phasesniper lens drone orbital shocktrap spike prism rocket laser sonic ember harpoon mortar foam golem archer flame missile ion; do for s in 202 404; do echo $t $s; done; done; } | P=4 ./r3q.sh $W $O/r3 hard 0.52 > $O/r3.txt 2>&1
echo done > $O/chain.done
