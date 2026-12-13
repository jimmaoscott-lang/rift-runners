#!/bin/bash
# coarse.sh WAVES TAG: 2-seed health sweep on all four difficulties (scratch W4-L5, map.json).
T=/home/claude/tests/node_modules/.bin/tsx; export LABSEEDS=101,202
$T score.mts w4-l5 easy 0.1,0.14,0.18 $1 2>&1 | grep '^{' > results/coarse/$2_easy.out &
$T score.mts w4-l5 normal 0.12,0.16,0.2 $1 2>&1 | grep '^{' > results/coarse/$2_normal.out &
$T score.mts w4-l5 hard 0.1,0.13,0.16 $1 2>&1 | grep '^{' > results/coarse/$2_hard.out &
$T score.mts w4-l5 expert 0.1,0.13,0.16 $1 2>&1 | grep '^{' > results/coarse/$2_expert.out &
wait
