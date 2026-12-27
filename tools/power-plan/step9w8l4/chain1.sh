#!/bin/bash
# chain1.sh: the robot sweeps of the draft (mix L1, jam 4.5/4/2), in the order they were run after results/s1 (Normal 0.30 to 0.38).
. ./env.sh; export P=3
while pgrep -f "sw.sh waves_draft.json results/s1 " > /dev/null; do sleep 5; done
./sw.sh waves_draft.json results/s2 "101 202 303 404 505 606 707 808" "normal:0.42 normal:0.46" > results/s2.txt 2>&1
./sw.sh waves_draft.json results/c1 "101 202 303 404" "easy:0.24 easy:0.30 easy:0.36" > results/c1.txt 2>&1
./sw.sh waves_draft.json results/s3 "101 202 303 404 505 606 707 808" "hard:0.50 hard:0.60" > results/s3.txt 2>&1
echo done > results/chain1.done
