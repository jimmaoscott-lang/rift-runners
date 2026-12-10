#!/bin/bash
cd /home/claude/tests/step8
S=101,202,303,404,505,606,707,808,909,1010,1111,1212,1313,1414,1515,1616
T=/home/claude/studio/node_modules/.bin/tsx
EXCLUDE=archer ROOT=/home/claude/work MAP=built LABSEEDS=$S $T score8.mts w3-l6 hard 0.247 built > out/l80_ctl_hard.json 2>out/l80_ctl.err &
EXCLUDE=rail ROOT=/home/claude/work MAP=built LABSEEDS=$S $T score8.mts w3-l6 hard 0.247 built > out/l80_norail_hard.json 2>out/l80_norail.err &
ROOT=/home/claude/studio MAP=built LABSEEDS=101,202,303,404 $T score8.mts w3-l6 normal 0.315 built > out/tr4_normal_0.315.json 2>/dev/null &
wait; echo done
