#!/bin/bash
# chain_traced3.sh: stage 1b checks at the final health (written into waves_traced.json). Four processes at a time.
# Part 1: ground-hold (68 walls) and the wall search on the four best kinds. Part 2: robot. Part 3: Test Plans. Part 4: Rule 3 at Hard R3H.
. ./env_traced.sh; W=./waves_traced.json; O=results/traced; export WAVES=$W; S8="101 202 303 404 505 606 707 808"
EH=$(python3 -c "import json;print(json.load(open('$W'))['balance']['easy'])"); NH=$(python3 -c "import json;print(json.load(open('$W'))['balance']['normal'])"); HH=$(python3 -c "import json;print(json.load(open('$W'))['balance']['hard'])")
WALLS=$O/gh/walls ./gh.sh smart/A_traced.json $O/gh/raw 4 > $O/gh/gh.txt 2>&1
mkdir -p $O/gh/search; for p in ${SEARCH:-chrono2_nova2_west fort_nova2_west chrono2_star2_west fort3_chrono_west}; do echo $p; done | xargs -P4 -I{} sh -c 'START='$O'/gh/walls/{}.json TOWERS=chrono,chrono,nova,nova $TSX wrap.mts search w8-l5 expert 400 '$O'/gh/search/{}.json > '$O'/gh/search/{}.txt 2>&1'
echo done > $O/chain3a.done
printf "easy $EH\nnormal $NH\nhard $HH\n" | xargs -P3 -L1 sh -c '$TSX tp_one.mts ./waves_traced.json $0 $1 > '$O'/tp/$0.txt 2>&1'
echo done > $O/chain3b.done
./sw.sh $W $O/robot "101 202 303 404" "easy:$EH" > $O/robot_final.txt 2>&1
./sw.sh $W $O/robot "$S8" "hard:$HH" > $O/robot_final.txt 2>&1
echo done > $O/chain3c.done
P=4 ./r3q.sh $W $O/r3 hard ${R3H:-0.26} < results/r3_jobs.txt > $O/r3.txt 2>&1
echo done > $O/chain3.done
