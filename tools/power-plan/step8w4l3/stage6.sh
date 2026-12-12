#!/bin/bash
# Dec 12 stage 6: The Mirror Shoals on the traced roads (synced Studio at ROOT), draft health, 4 Lab seeds, plus the Test Plans.
# Usage: ROOT=/path/to/studio bash stage6.sh [BAL_easy BAL_normal BAL_hard BAL_expert] [TAG]
T=${TSX:-/home/claude/jimmaoscott-lang/rift-runners-studio/node_modules/.bin/tsx}
export BUILT=1 LABSEEDS=${LABSEEDS:-101,202,303,404}
B=(${1:-cur} ${2:-cur} ${3:-cur} ${4:-cur}); TAG=${5:-draft}
i=0; for d in easy normal hard expert; do
  CLOSE=1 $T score.mts w4-l3 $d ${B[$i]} > results/stage6/${TAG}_$d.json 2>results/stage6/${TAG}_$d.err & i=$((i+1))
done; wait
for d in easy normal hard expert; do python3 -c "
import json;r=json.load(open('results/stage6/${TAG}_$d.json'));print('$d',r['bal'],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5})"; done
