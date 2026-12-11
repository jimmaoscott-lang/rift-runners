#!/bin/bash
T=/home/claude/tests/node_modules/.bin/tsx
jobs_list=("easy 0.30 all" "normal 0.36 all" "hard 0.30 flame" "hard 0.30 laser" "hard 0.30 rail" "expert 0.31 flame" "expert 0.31 laser" "expert 0.31 rail" "expert 0.31 tesla")
for j in "${jobs_list[@]}"; do
  set -- $j; ex=""; [ "$3" != all ] && ex="$3"
  while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 2; done
  EXCLUDE=$ex CLOSE=1 $T score.mts w4-l2 $1 $2 waves_v2.json > results/b4_$1_$2_$3.json 2>results/b4_$1_$2_$3.err &
done
wait
for f in results/b4_*.json; do python3 -c "
import json;r=json.load(open('$f'));print('$f'.split('/')[-1],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5}, r['plans'])"; done
