#!/bin/bash
# runsmart.sh : saved smart plans (plan A of each level) on both copies; 8 Lab report seeds and 64 seeds 1001..1064.
P=/home/user/rift-runners/tools/power-plan; O=/home/claude/tests/w5rune/out/smart.jsonl; : > $O
for x in "w5-l1 step9w5l1/smart/A_traced.json" "w5-l2 step9w5l2/smart/A_traced.json" "w5-l3 step9w5l3/smart/A_traced.json" "w5-l4 step9w5l4/smart/A_s284.json" "w5-l5 step9w5l5/smart/A_s284.json"; do set -- $x
 for d in expert hard normal; do for m in speak tap; do for n in 8 64; do
  echo "before /home/claude/studio $P/$2 $1 $d $m $n"; echo "after /home/claude/scratch $P/$2 $1 $d $m $n"
 done; done; done; done | xargs -P ${PAR:-2} -L 1 sh -c 'cd $1 && ROOT=$1 TAG=$0 npx tsx /home/claude/tests/w5rune/replay.mts $2 $3 $4 $5 $6 smartA 2>>/home/claude/tests/w5rune/out/smart.err | tail -1 >> '$O
