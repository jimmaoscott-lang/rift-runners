#!/bin/bash
# ladder.sh START OUTPREFIX DIFF ACC "h1 h2 ..." [ITER]: plan search up a ladder of health values. At each step planopt.mts starts
# from the last result; the ladder stops when a step ends under 6 wins of 8 (the plan search is blind at 0 wins). Other env
# (SPOTSET, NOT, MUST, WAVES, SEED) passes through. Writes OUTPREFIX_<h>.json and results/opt/<name>_<h>.log.
. ./env.sh; cur=$1; n=$(basename $2)
for h in $5; do
  ACC=$4 ITER=${6:-200} $TSX planopt.mts $cur $3 $h $2_$h.json > results/opt/${n}_$h.log 2>&1
  b=$(tail -n 1 results/opt/${n}_$h.log | awk '{print $2}'); echo "$n $3 $h best $b"
  cur=$2_$h.json
  python3 -c "import sys; sys.exit(0 if float('$b' or 0) >= 600 else 1)" || break
done
