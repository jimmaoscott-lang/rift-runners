#!/bin/bash
T=/home/claude/tests/node_modules/.bin/tsx
$T tp.mts waves_final.json > results/tp_final.json 2>results/tp_final.err &
for j in "easy 0.30" "normal 0.36" "hard 0.305" "expert 0.32"; do set -- $j
  CLOSE=1 $T score.mts w4-l2 $1 $2 waves_final.json > results/b6_$1_$2.json 2>results/b6_$1_$2.err &
done
wait
for f in results/b6_*.json; do python3 -c "
import json;r=json.load(open('$f'));print('$f'.split('/')[-1],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5})"; done
grep -h closest results/b6_hard*.err results/b6_expert*.err
cat results/tp_final.json | head -60
