#!/bin/bash
# chain_traced0.sh: stage 1b robot sweeps on the painted map (draft waves, no limit on the Fortress), before the plan searches.
. ./env_traced.sh; W=./waves_traced.json; O=results/traced; S8="101 202 303 404 505 606 707 808"; mkdir -p $O/robot
./sw.sh $W $O/robot "$S8" "normal:0.32" > $O/robot.txt 2>&1
./sw.sh $W $O/robot "101 202 303 404" "easy:0.22 easy:0.25" > $O/robot.txt 2>&1
./sw.sh $W $O/robot "101 202 303 404" "normal:0.30 normal:0.34" > $O/robot.txt 2>&1
echo done > $O/chain0.done
