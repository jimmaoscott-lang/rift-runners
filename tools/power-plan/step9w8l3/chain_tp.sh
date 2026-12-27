#!/bin/bash
# chain_tp.sh: the Test Plans part of chain_final.sh, run beside it (they are slow).
. ./env.sh; export WAVES=./waves_draft.json
for d in normal:0.42 hard:0.54 normal:0.40 hard:0.42 easy:0.28; do $TSX tp_one.mts ./waves_draft.json ${d%%:*} ${d##*:}; done >> results/tp.txt 2>&1
(for d in easy:0.36 normal:0.42 hard:0.54 hard:0.42; do echo "${d%%:*} ${d##*:}"; $TSX tp_plan.mts ./waves_draft.json ${d%%:*} ${d##*:} "Intel cards,One of each"; done) > results/tp_plan.txt 2>&1
echo done > results/chain_tp.done
