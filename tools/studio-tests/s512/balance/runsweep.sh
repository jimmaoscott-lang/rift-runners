#!/bin/bash
# runsweep.sh : AFTER copy only, smart plan A, 64 seeds, creature health at 100/95/90/85% of the level's own value.
P=/home/user/rift-runners/tools/power-plan; O=/home/claude/tests/w5rune/out/sweep_after.jsonl; : > $O
for x in "w5-l1 step9w5l1/smart/A_traced.json" "w5-l2 step9w5l2/smart/A_traced.json" "w5-l3 step9w5l3/smart/A_traced.json" "w5-l4 step9w5l4/smart/A_s284.json" "w5-l5 step9w5l5/smart/A_s284.json"; do set -- $x
 for dm in "expert speak" "expert tap" "hard tap"; do echo "$P/$2 $1 $dm"; done; done | xargs -P ${PAR:-1} -L 1 sh -c 'cd /home/claude/scratch && ROOT=/home/claude/scratch TAG=after HMULT=1,0.95,0.9,0.85 npx tsx /home/claude/tests/w5rune/replay.mts $0 $1 $2 $3 64 smartA 2>>/home/claude/tests/w5rune/out/sweep.err >> '$O
