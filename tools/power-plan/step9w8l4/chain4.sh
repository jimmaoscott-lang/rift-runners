#!/bin/bash
# chain4.sh: after Rule 3 (chain2.sh): the ground-hold wall search (Expert 0.62, 400 tries on each of four walls), then the
# found walls through the ground-hold check.
. ./env.sh; export WAVES=./waves_draft.json; O=results/gh; mkdir -p $O/search
while [ ! -f results/chain2.done ]; do sleep 5; done
for w in nova_rim_radar chrono2_nova2_radar tesla_radar nova2_star2_rim_radar; do echo $w; done | xargs -P 3 -I{} sh -c '
  T=$(python3 -c "
import json;p=json.load(open(\"results/gh/walls/{}.json\"));print(\",\".join(t[\"type\"] for t in p if t[\"type\"] not in (\"spike\",\"fog\",\"shocktrap\")))")
  TOWERS=$T TRAPSET=shocktrap,shocktrap,fog,fog,spike,spike SPECS=shocktrap:b,fog:b,spike:a,nova:a,starfall:a,tesla:a,chrono:b START=results/gh/walls/{}.json '$TSX' wrap.mts search w8-l4 expert 400 results/gh/search/{}.json > results/gh/search/{}.log 2>&1'
$TSX wrap.mts groundhold w8-l4 smart/A_draft.json $O/search/*.json > $O/gh_search.txt 2>&1
echo done > results/chain4.done
