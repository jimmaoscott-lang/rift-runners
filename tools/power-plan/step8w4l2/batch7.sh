#!/bin/bash
T=/home/claude/tests/node_modules/.bin/tsx
$T tp.mts waves_mid.json > results/tp_mid.json 2>results/tp_mid.err &
for j in "easy 0.25" "normal 0.33" "hard 0.285" "expert 0.30"; do set -- $j
  CLOSE=1 $T score.mts w4-l2 $1 $2 waves_mid.json > results/b7_$1_$2.json 2>results/b7_$1_$2.err &
done
wait
for f in results/b7_*.json; do python3 -c "
import json;r=json.load(open('$f'));print('$f'.split('/')[-1],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5})"; done
