#!/bin/bash
# chain_traced3.sh: the ground-hold wall search of stage 1b (Expert 0.56, traced map, 1,000 tries on each of four walls).
. ./env_traced.sh; export WAVES=./waves_traced.json; O=results/traced; mkdir -p $O/search
for w in starfall_radar starfall_north_radar gammaray_radar chrono2_star2_radar; do
  T=$(python3 -c "
import json;p=json.load(open('$O/walls/$w.json'));print(','.join(t['type'] for t in p if t['type'] not in ('spike','fog','shocktrap')))")
  TOWERS=$T TRAPSET=shocktrap,shocktrap,fog,fog,spike,spike SPECS=shocktrap:b,fog:b,spike:a,photonspire:a,starfall:a,gammaray:a,chrono:b,phasesniper:b START=$O/walls/$w.json $TSX wrap.mts search w8-l3 expert 1000 $O/search/$w.json > $O/search/$w.log 2>&1
done
$TSX wrap.mts groundhold w8-l3 smart/A_traced.json $O/search/*.json > $O/gh_search.txt 2>&1
echo done > $O/chain3.done
