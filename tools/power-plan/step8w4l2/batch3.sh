#!/bin/bash
T=/home/claude/tests/node_modules/.bin/tsx
jobs_list=("hard 0.30 all v2" "hard 0.30 archer v2" "hard 0.30 tesla v2" "expert 0.31 all v2")
for j in "${jobs_list[@]}"; do
  set -- $j; ex=""; [ "$3" != all ] && ex="$3"
  EXCLUDE=$ex CLOSE=1 LEAK=1 $T score.mts w4-l2 $1 $2 waves_$4.json > results/b3_$1_$2_$3_$4.json 2>results/b3_$1_$2_$3_$4.err &
done
wait
for f in results/b3_*.json; do python3 -c "
import json;r=json.load(open('$f'));print('$f'.split('/')[-1],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5})"; done
