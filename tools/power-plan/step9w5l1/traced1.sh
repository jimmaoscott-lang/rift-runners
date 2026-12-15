#!/bin/bash
# traced1.sh (Dec 15, stage 1b): the brief's draft health on the traced map (map_traced.json): robot winning plans,
# Easy and Normal 4 seeds, Hard and Expert 8. Then one step up and down on each.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/traced; mkdir -p $O
{ echo "easy 0.08 e"; echo "normal 0.21 n"; echo "hard 0.24 h"; echo "expert 0.26,0.28 x"; } | \
  xargs -P 4 -L 1 sh -c 'MAP=./map_traced.json '"$T"' score.mts w5-l1 $0 $1 waves_draft.json > '"$O"'/$2.out 2>&1'
grep -H '^{' $O/[enhx].out
