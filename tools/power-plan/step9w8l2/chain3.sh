#!/bin/bash
# chain3.sh: the plan work again at the final draft numbers (Easy 0.16 with one wraith, Normal 0.36, Hard 0.46, Expert 0.52),
# one Lab process at a time (Dec 26). Needs ROOT, TSX, TMPDIR.
export WAVES=./waves_draft.json
while [ ! -f results/chain2.done ]; do sleep 5; done
cp smart/A_draft.json smart/tries/A_draft_v1.json
MUST=photonspire ITER=300 SEED=41 $TSX planopt.mts smart/tries/A_draft_v1.json expert 0.52 smart/A_draft.json > results/opt/A_draft.log 2>&1
python3 -c "
import json;p=json.load(open('smart/A_draft.json'));json.dump([t for t in p if t['type']!='photonspire'],open('smart/A_nospire.json','w'));json.dump([t for t in p if t['type']!='gammaray'],open('smart/A_nogamma.json','w'))"
for p in A_draft C_draft E_draft; do ./p40.sh smart/$p.json expert 0.48,0.50,0.52,0.54,0.56 ./waves_draft.json; done > results/plans40.txt 2>&1
for p in A_nospire A_nogamma B_draft; do ./p40.sh smart/$p.json expert 0.52 ./waves_draft.json; done >> results/plans40.txt 2>&1
for p in A_draft C_draft E_draft B_draft zap_only beam_only zap_beam; do for d in easy:0.16 normal:0.36 hard:0.46; do echo "$p ${d%%:*} $($TSX plan.mts smart/$p.json ${d%%:*} ${d##*:} ./waves_draft.json 2>&1 | grep '"diff"' | cut -c1-420)"; done; done > results/smart_enh.txt 2>&1
N=40 $TSX wrap.mts ../../difficulty/headroom/headroom.mts w8-l2 hard smart/A_draft.json,smart/C_draft.json,smart/E_draft.json > results/headroom.txt 2>&1
$TSX wrap.mts groundhold w8-l2 smart/A_draft.json results/gh/walls/*.json > results/gh/gh.txt 2>&1
mkdir -p results/gh/search
for w in photonspire gammaray chrono2_spire2 spire2_arc2; do
  T=$(python3 -c "
import json;p=json.load(open('results/gh/walls/$w.json'));print(','.join(t['type'] for t in p if t['type'] not in ('spike','fog','shocktrap')))")
  TOWERS=$T TRAPSET=shocktrap,shocktrap,fog,fog,spike,spike SPECS=shocktrap:b,fog:b,spike:a,photonspire:a,gammaray:a,chrono:b,arclance:b START=results/gh/walls/$w.json $TSX wrap.mts search w8-l2 expert 1000 results/gh/search/$w.json > results/gh/search/$w.log 2>&1
done
ls results/gh/search/*.json >/dev/null 2>&1 && $TSX wrap.mts groundhold w8-l2 smart/A_draft.json results/gh/search/*.json > results/gh/gh_search.txt 2>&1
for d in easy:0.16 hard:0.46; do $TSX tp_one.mts ./waves_draft.json ${d%%:*} ${d##*:}; done > results/tp_final.txt 2>&1
LS=101,202 $TSX zapcheck.mts easy 0.16 ./waves_draft.json > results/zapcheck_easy.txt 2>&1
WAVES=./waves_draft.json $TSX solo.mts 0.47,0.50 photonspire photonspire:a photonspire:b gammaray:a gammaray:b photon:a photon:b arclance:b tesla:a prism:a ion:b phasesniper plasma mortar flame > results/solo.txt 2>&1
echo done > results/chain3.done
