#!/bin/bash
# chain_traced4.sh: the Test Plans and the smart plans at the stage 1b numbers (Easy 0.28, Normal 0.42, Hard 0.56) and their neighbors.
. ./env_traced.sh; export WAVES=./waves_traced.json; O=results/traced
for p in A_traced A_hard_traced C_traced E_traced B_traced; do for d in easy:0.28 easy:0.32 normal:0.42 hard:0.56 hard:0.54; do echo "$p ${d%%:*} $($TSX plan.mts smart/$p.json ${d%%:*} ${d##*:} $WAVES 2>&1 | grep '"diff"' | cut -c1-420)"; done; done > $O/smart_enh.txt 2>&1
./p40.sh smart/B_traced.json expert 0.56 $WAVES >> $O/smart_enh.txt 2>&1
for d in easy:0.28 normal:0.42 hard:0.56 easy:0.32 hard:0.54; do $TSX tp_one.mts $WAVES ${d%%:*} ${d##*:}; done > $O/tp_traced.txt 2>&1
(for d in easy:0.28 normal:0.42 hard:0.56; do echo "${d%%:*} ${d##*:}"; $TSX tp_plan.mts $WAVES ${d%%:*} ${d##*:} "Intel cards,One of each"; done) > $O/tp_plan.txt 2>&1
echo done > $O/chain4.done
