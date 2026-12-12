#!/bin/bash
# Dec 12 stage 6: score the synced Siren Reef at other health values. Usage: ROOT=... TSX=... bash tries.sh easy:0.26 expert:0.29 ...
# Env EXCLUDE=tesla etc. for rule 3 (a tag after the second colon: hard:0.285:notesla). Output results/stage6/try_<diff>_<bal>[_tag].json
T=${TSX:-/home/claude/tests/studio/node_modules/.bin/tsx}
export BUILT=1 LABSEEDS=${LABSEEDS:-101,202,303,404}
mkdir -p results/stage6
for a in "$@"; do IFS=: read d b tag <<<"$a"; f=results/stage6/try_${d}_${b}${tag:+_$tag}
  CLOSE=1 $T score.mts w4-l3 $d $b > $f.json 2> $f.err & done; wait
for a in "$@"; do IFS=: read d b tag <<<"$a"; f=results/stage6/try_${d}_${b}${tag:+_$tag}; python3 -c "
import json;r=json.load(open('$f.json'));print('$d',r['bal'],r['s'],r['random'],r['good'],r['best'],{k:v for k,v in r['share'].items() if v>=5})"; done
