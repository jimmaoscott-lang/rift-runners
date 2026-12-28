#!/bin/bash
# runbots.sh MODE "DIFFS" "LABSEEDS" : robot searches for all five W5 levels on both copies, 4 at a time.
MODE=$1; DIFFS=$2; SEEDS=$3; O=/home/claude/tests/w5rune/out
for lv in w5-l1 w5-l2 w5-l3 w5-l4 w5-l5; do for d in $DIFFS; do for s in $SEEDS; do
  echo "before /home/claude/studio $lv $d $s"; echo "after /home/claude/scratch $lv $d $s"
done; done; done | xargs -P 4 -L 1 sh -c 'cd $1 && ROOT=$1 npx tsx /home/claude/tests/w5rune/bot.mts $2 $3 '$MODE' $4 $0 >> '$O'/bot_'$MODE'.jsonl 2>> '$O'/bot_'$MODE'.err'
