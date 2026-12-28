#!/bin/bash
# runbots2.sh : the rest of the robot searches (w5-l2..l5, Lab seeds 101 202; w5-l1 already has 101..404), skipping cells already in the output.
O=/home/claude/tests/w5rune/out
for lv in w5-l2 w5-l3 w5-l4 w5-l5; do for d in hard expert; do for s in 101 202; do
  for t in "before /home/claude/studio" "after /home/claude/scratch"; do set -- $t
   grep -q "\"tag\":\"$1\",\"levelId\":\"$lv\",\"diff\":\"$d\",\"mode\":\"speak\",\"acc\":[0-9.]*,\"labSeed\":$s," $O/bot_speak.jsonl || echo "$1 $2 $lv $d $s"; done
done; done; done | xargs -P 4 -L 1 sh -c 'cd $1 && ROOT=$1 npx tsx /home/claude/tests/w5rune/bot.mts $2 $3 speak $4 $0 >> '$O'/bot_speak.jsonl 2>> '$O'/bot_speak.err'
