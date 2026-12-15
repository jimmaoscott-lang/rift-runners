#!/bin/bash
# batch1.sh: draft health (8 seeds Hard and Expert, 4 Easy and Normal) and rule 3 on Hard at 0.24, waves_draft.json.
T=/home/claude/tests/node_modules/.bin/tsx; O=results/draft; mkdir -p $O
{
echo "expert 0.24,0.26 - x"; echo "hard 0.24 - h"; echo "normal 0.23 - n"; echo "easy 0.05 - e"
for ex in archer cryo tesla harpoon mortar flame; do echo "hard 0.24 $ex r3_$ex"; done
} | xargs -P 4 -L 1 sh -c 'if [ "$2" = "-" ]; then E=""; else E="$2"; fi; EXCLUDE=$E '"$T"' score.mts w5-l1 $0 $1 waves_draft.json > '"$O"'/$3.out 2>&1'
grep -H '^{' $O/*.out
