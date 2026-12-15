#!/bin/bash
# batch2.sh: waves v4 (Gull Swarms for Jelly Drifters) at the draft health; rule 3 for Tesla and Cryo on Hard 0.22.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/draft_v4; mkdir -p $O
{ echo "easy 0.05 - e"; echo "normal 0.23 - n"; echo "hard 0.22 - h"; echo "expert 0.24 - x"; echo "hard 0.22 tesla r3_tesla"; echo "hard 0.22 cryo r3_cryo"; } | \
  xargs -P 4 -L 1 sh -c 'if [ "$2" = "-" ]; then E=""; else E="$2"; fi; EXCLUDE=$E '"$T"' score.mts w5-l1 $0 $1 waves_draft.json > '"$O"'/$3.out 2>&1'
grep -H '^{' $O/*.out
