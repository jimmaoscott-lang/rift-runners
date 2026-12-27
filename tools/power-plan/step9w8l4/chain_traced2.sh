#!/bin/bash
# chain_traced2.sh: stage 1b robot sweeps on the painted map, after the plan searches (draft waves, mix L1).
. ./env_traced.sh; W=./waves_traced.json; O=results/traced; S8="101 202 303 404 505 606 707 808"
while [ ! -f $O/chain1.done ]; do sleep 2; done
mkdir -p $O/robot
./sw.sh $W $O/robot "$S8" "normal:0.40" > $O/robot.txt 2>&1
./sw.sh $W $O/robot "101 202 303 404" "easy:0.28" > $O/robot.txt 2>&1
./sw.sh $W $O/robot "$S8" "normal:0.38 normal:0.42" > $O/robot.txt 2>&1
./sw.sh $W $O/robot "101 202 303 404" "easy:0.30" > $O/robot.txt 2>&1
echo done > $O/chain2.done
