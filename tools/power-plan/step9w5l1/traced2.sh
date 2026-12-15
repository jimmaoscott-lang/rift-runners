#!/bin/bash
# traced2.sh (Dec 15, stage 1b): rule 3 on the traced map, Hard 0.24, 8 seeds; control is results/traced/h.out.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/traced; mkdir -p $O
for ex in tesla cryo harpoon archer mortar flame laser golem; do echo "$ex"; done | \
  xargs -P 4 -I{} sh -c 'MAP=./map_traced.json EXCLUDE={} '"$T"' score.mts w5-l1 hard 0.24 waves_draft.json > '"$O"'/r3_{}.out 2>&1'
grep -H '^{' $O/r3_*.out
