#!/bin/bash
# s2health.sh (Dec 15, stage 2): robot floor check on waves_s2.json (the stage 2 waves), traced map, the scratch copy
# with S-235 and S-236 in (Cryo slow in the Lab). Lines: DIFF HEALTHS NAME EXCLUDE. Output results/s2/final_NAME.out.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/s2; mkdir -p $O
cat <<L | xargs -P 4 -L 1 sh -c 'MAP=./map_traced.json EXCLUDE=$3 '"$T"' score.mts w5-l1 $0 $1 waves_s2.json > '"$O"'/final_$2.out 2>&1'
hard 0.24,0.26 h x
hard 0.24,0.26 h_notesla tesla
normal 0.15,0.16,0.17 n x
expert 0.29 x x
easy 0.08 e x
L
grep -H '^{' $O/final_*.out
