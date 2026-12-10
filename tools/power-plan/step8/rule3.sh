#!/bin/bash
cd /home/claude/tests/step8
S=$(python3 -c "print(','.join(str(101*i) for i in range(1,17)))")
T=/home/claude/studio/node_modules/.bin/tsx
run() { EXCLUDE=$2 ROOT=/home/claude/studio MAP=built LABSEEDS=$S $T score8.mts w3-l6 $3 $4 built > out/r3_$1_$3.json 2> out/r3_$1_$3.err; }
export -f run; export S T
printf '%s\n' "ctl archer hard 0.247" "noflame flame hard 0.247" "norail rail hard 0.247" "ctl archer expert 0.22" "noflame flame expert 0.22" "norail rail expert 0.22" | xargs -P 3 -I{} bash -c 'run {}'
echo done
