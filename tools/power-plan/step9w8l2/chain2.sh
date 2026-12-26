#!/bin/bash
# chain2.sh: the plan work of the brief, one Lab process at a time (Dec 26). Needs ROOT, TSX, TMPDIR.
export WAVES=./waves_draft.json
EXCLUDE=photonspire ITER=300 SEED=31 $TSX planopt.mts smart/tries/Cg_s22.json expert 0.50 smart/C_draft.json > results/opt/C_draft.log 2>&1
EXCLUDE=gammaray ITER=300 SEED=32 $TSX planopt.mts smart/tries/Eg_s23.json expert 0.50 smart/E_draft.json > results/opt/E_draft.log 2>&1
cp smart/tries/Ag_s21.json smart/A_draft.json
python3 -c "
import json;p=json.load(open('smart/A_draft.json'));json.dump([t for t in p if t['type']!='photonspire'],open('smart/A_nospire.json','w'));json.dump([t for t in p if t['type']!='gammaray'],open('smart/A_nogamma.json','w'))"
W=./waves_draft.json ./fixp.sh smart/B_draft.json smart/zap_only.json smart/beam_only.json smart/zap_beam.json
for p in A_draft C_draft E_draft; do ./p40.sh smart/$p.json expert 0.46,0.48,0.50,0.52,0.54 ./waves_draft.json; done > results/plans40.txt 2>&1
for p in A_nospire A_nogamma B_draft; do ./p40.sh smart/$p.json expert 0.50 ./waves_draft.json; done >> results/plans40.txt 2>&1
for p in A_draft C_draft E_draft B_draft zap_only beam_only zap_beam; do for d in easy:0.50 normal:0.36 hard:0.42; do echo "$p ${d%%:*} $($TSX plan.mts smart/$p.json ${d%%:*} ${d##*:} ./waves_draft.json 2>&1 | grep '"diff"' | cut -c1-420)"; done; done > results/smart_enh.txt 2>&1
N=40 $TSX wrap.mts ../../difficulty/headroom/headroom.mts w8-l2 hard smart/A_draft.json,smart/C_draft.json,smart/E_draft.json > results/headroom.txt 2>&1
LS=101,202 $TSX zapcheck.mts easy 0.50 ./waves_draft.json > results/zapcheck_easy.txt 2>&1
mkdir -p results/gh/walls && cp results/gh/raw/*.json results/gh/walls/ && W=./waves_draft.json ./fixp.sh results/gh/walls/*.json
$TSX wrap.mts groundhold w8-l2 smart/A_draft.json results/gh/walls/*.json > results/gh/gh.txt 2>&1
for d in easy:0.50 normal:0.36 hard:0.42; do $TSX tp_one.mts ./waves_draft.json ${d%%:*} ${d##*:}; done > results/tp.txt 2>&1
echo done > results/chain2.done
