#!/bin/bash
# peak_all.sh OUT : every built level and difficulty, 4 at a time (env passes through, e.g. ACC=1)
T=/home/claude/tests/node_modules/.bin/tsx; cd "$(dirname "$0")"
LEVELS="w1-l1 w1-l2 w1-l3 w1-l4 w1-l5 w2-l1 w2-l2 w2-l3 w2-l4 w2-l5 w3-l1 w3-l2 w3-l3 w3-l4 w3-l5 w3-l6"
for l in $LEVELS; do for d in easy normal hard expert; do echo "$l $d"; done; done | xargs -P 4 -L 1 bash -c 'ROOT=/home/claude/tests/scratch2 '$T' peak.mts $0 $1 2>/dev/null | tail -1' > "$1"
