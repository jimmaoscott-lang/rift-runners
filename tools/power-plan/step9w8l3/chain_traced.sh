#!/bin/bash
# chain_traced.sh: the long robot runs of stage 1b on the traced map and the draft waves (mix h5), Dec 27. About 45 minutes on 4 cores.
. ./env_traced.sh; W=./waves_traced.json; O=results/traced; S8="101 202 303 404 505 606 707 808"
# 1. Hard 0.54 control on 8 seeds (also the robot's Hard share).
for s in $S8; do echo none $s; done | P=3 ./r3q.sh $W $O/r3 hard 0.54 > $O/r3_control.txt 2>&1
# 2. Normal at the pick and one step each side, Easy at three healths, the Hard neighbor 0.52 (seeds 101 to 404 at Normal 0.42 and Hard 0.52 were run first, into robot_h5/).
mkdir -p $O/robot; cp $O/robot_h5/*.out $O/robot/ 2>/dev/null
P=3 ./sw.sh $W $O/robot_tmp "505 606 707 808" "normal:0.42 hard:0.52" > /dev/null 2>&1; cp $O/robot_tmp/*.out $O/robot/; rm -r $O/robot_tmp
P=3 ./sw.sh $W $O/robot_tmp "$S8" "normal:0.40 normal:0.44" > /dev/null 2>&1; cp $O/robot_tmp/*.out $O/robot/; rm -r $O/robot_tmp
P=3 ./sw.sh $W $O/robot_tmp "101 202 303 404" "easy:0.28 easy:0.32 easy:0.36" > /dev/null 2>&1; cp $O/robot_tmp/*.out $O/robot/; rm -r $O/robot_tmp
python3 summ.py $O/robot > $O/robot_enh.txt 2>&1
# 3. Rule 3 at Hard 0.54: the ten named towers on 8 seeds.
{ for s in $S8; do for t in starfall gammaray mortar plasma tesla golem radar flame photon missile; do echo $t $s; done; done; } | P=3 ./r3q.sh $W $O/r3 hard 0.54 > $O/r3.txt 2>&1
echo done > $O/chain.done
