#!/bin/bash
# s2r3.sh NAME... (Dec 15, stage 2): rule 3 on the Tesla for each waves_s2NAME.json, Hard 0.24, 8 seeds, traced map.
# Writes results/s2/NAME_ctl.out and NAME_notesla.out.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/s2; mkdir -p $O; H=${H:-0.24}
for n in "$@"; do echo "$n ctl x"; echo "$n notesla tesla"; done | \
  xargs -P 4 -L 1 sh -c 'MAP=./map_traced.json EXCLUDE=$2 '"$T"' score.mts w5-l1 hard '"$H"' waves_s2$0.json > '"$O"'/$0_$1.out 2>&1'
grep -H '^{' $O/*.out
