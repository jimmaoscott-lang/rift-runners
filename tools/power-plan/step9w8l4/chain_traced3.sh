#!/bin/bash
# chain_traced3.sh: stage 1b, the robot's Hard share at 0.56 (eight seeds), then Rule 3 at Hard 0.42, where the robot wins often enough for
# a missing tower to show (eight towers on three seeds). At the real Hard number the control is too low to fall 15.
. ./env_traced.sh; W=./waves_traced.json; O=results/traced
for s in 101 202 303 404 505 606 707 808; do echo none $s; done | P=4 ./r3q.sh $W $O/r3_056 hard 0.56 > $O/r3_056_control.txt 2>&1
{ for s in 101 505 606; do for t in none nova chrono tesla starfall gammaray frost mortar golem; do echo $t $s; done; done; } | P=4 ./r3q.sh $W $O/r3_042 hard 0.42 > $O/r3_042.txt 2>&1
echo done > $O/chain3.done
