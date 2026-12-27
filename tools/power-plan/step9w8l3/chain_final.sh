#!/bin/bash
# chain_final.sh: the plan work at the draft numbers on mix h5 (Easy 0.36, Normal 0.40, Hard 0.54, Expert 0.54), one Lab
# process at a time beside the Rule 3 runs (Dec 27). Needs env.sh. The plans were searched first (results/opt/).
. ./env.sh; export WAVES=./waves_draft.json
for p in A_draft C_draft E_draft B_draft zap_only zap_radar; do for d in easy:0.36 easy:0.28 normal:0.40 hard:0.54; do echo "$p ${d%%:*} $($TSX plan.mts smart/$p.json ${d%%:*} ${d##*:} ./waves_draft.json 2>&1 | grep '"diff"' | cut -c1-420)"; done; done > results/smart_enh.txt 2>&1
F40=$(python3 -c "print(','.join(str(3000+7*i) for i in range(40)))")
ACC=0.4 SEEDS=$F40 $TSX plan.mts smart/B_draft.json easy 0.20,0.24,0.28,0.32,0.36,0.40,0.44 ./waves_draft.json 2>&1 | grep '"diff"' | python3 -c "
import sys,json
for l in sys.stdin:
    r=json.loads(l); print('careless plan B, Easy',r['h'],'wins of 40:',r['wins'].split('/')[0],'leaks per battle',{k:round(v*8/40,1) for k,v in list(r['leaksPerRun'].items())[:4]})" > results/careless_easy.txt 2>&1
N=40 $TSX wrap.mts ../../difficulty/headroom/headroom.mts w8-l3 hard smart/A_draft.json,smart/C_draft.json,smart/E_draft.json > results/headroom.txt 2>&1
for h in 0.46 0.50 0.52 0.56 0.58; do N=40 H=$h $TSX wrap.mts ../../difficulty/headroom/headroom.mts w8-l3 hard smart/A_draft.json 2>/dev/null | grep '^{'; done > results/headroom_neighbors.txt 2>&1
mkdir -p results/gh/walls results/gh/search && python3 mkwalls.py && cp results/gh/raw/*.json results/gh/walls/ && W=./waves_draft.json ./fixp.sh results/gh/walls/*.json
$TSX wrap.mts groundhold w8-l3 smart/A_draft.json results/gh/walls/*.json > results/gh/gh.txt 2>&1
# (the Test Plans are in chain_tp.sh)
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
