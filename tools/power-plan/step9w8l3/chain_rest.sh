#!/bin/bash
# chain_rest.sh: chain_final.sh from the solo runs on (used when the first part had already run).
. ./env.sh; export WAVES=./waves_draft.json
(echo "# solo.mts, Normal 0.40, draft waves, ANCHOR=100000 (the camp cannot fall, so every tower meets all seven waves). East band 0.78,0.49"; H=0.40 ANCHOR=100000 $TSX solo.mts 0.78,0.49 starfall starfall:a starfall:b photon:a photon:b photonspire:a photonspire:b gammaray:a gammaray:b tesla:a arclance:b prism:a ion:b phasesniper phasesniper:a plasma mortar mortar:a flame flame:a rocket missile; echo "# north shore 0.52,0.36 (only a long reach sees the road from here)"; H=0.40 ANCHOR=100000 $TSX solo.mts 0.52,0.36 starfall starfall:a starfall:b photon:a photon:b phasesniper phasesniper:a missile; echo "# the same with the camp as it is (a tower alone loses early)"; H=0.40 $TSX solo.mts 0.78,0.49 starfall starfall:a photon:a photonspire:a gammaray:a tesla:a prism:a phasesniper mortar flame missile; H=0.40 $TSX solo.mts 0.52,0.36 starfall starfall:a photon:a phasesniper:a missile) > results/solo.txt 2>&1
(for x in 0.85 0.75; do STAR_JSON="{\"dmgX\":$x}" ./p40.sh smart/A_draft.json expert 0.50,0.54,0.58 waves_draft.json | sed "s/^/Starfall damage x$x: /"; done) > results/star_trim.txt 2>&1
# level-only settings at full power
(for w in waves_draft tries/waves_gamma1 tries/waves_chrono1; do for p in A_draft C_draft E_draft; do ./p40.sh smart/$p.json expert 0.54 ./$w.json | sed "s#^#$w: #"; done; done) > results/fullpower_plans.txt 2>&1
WAVES=./tries/waves_chrono1.json $TSX wrap.mts groundhold w8-l3 smart/A_draft.json results/gh/walls/chrono*.json > results/gh/gh_chrono1.txt 2>&1
WAVES=./tries/waves_gamma1.json $TSX wrap.mts groundhold w8-l3 smart/A_draft.json results/gh/walls/gammaray*.json > results/gh/gh_gamma1.txt 2>&1
for w in starfall_radar starfall_north_radar gammaray_radar chrono2_star2_radar; do
  T=$(python3 -c "
import json;p=json.load(open('results/gh/walls/$w.json'));print(','.join(t['type'] for t in p if t['type'] not in ('spike','fog','shocktrap')))")
  TOWERS=$T TRAPSET=shocktrap,shocktrap,fog,fog,spike,spike SPECS=shocktrap:b,fog:b,spike:a,photonspire:a,starfall:a,gammaray:a,chrono:b,phasesniper:b START=results/gh/walls/$w.json $TSX wrap.mts search w8-l3 expert 1000 results/gh/search/$w.json > results/gh/search/$w.log 2>&1
done
ls results/gh/search/*.json >/dev/null 2>&1 && $TSX wrap.mts groundhold w8-l3 smart/A_draft.json results/gh/search/*.json > results/gh/gh_search.txt 2>&1
LS=101,202 $TSX camocheck.mts easy 0.36 ./waves_draft.json > results/camocheck_easy.txt 2>&1
LS=101 $TSX camocheck.mts normal 0.40 ./waves_draft.json > results/camocheck_normal.txt 2>&1
echo done > results/chain_final.done
