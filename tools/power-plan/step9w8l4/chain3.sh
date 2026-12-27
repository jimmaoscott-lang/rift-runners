#!/bin/bash
# chain3.sh: after the plan searches (chainp.sh): the Test Plans at the draft health (Easy 0.30, Normal 0.40, Hard 0.52), the
# Intel cards plan on Hard by health, and why the fixed plans win or lose.
. ./env.sh; W=./waves_draft.json
while [ ! -f results/chainp.done ]; do sleep 5; done
for d in easy:0.30 normal:0.40 hard:0.52; do $TSX tp_one.mts $W ${d%%:*} ${d##*:}; done > results/tp.txt 2>&1
$TSX intel.mts $W hard 0.30,0.40,0.52 > results/intel_hard.txt 2>&1
$TSX intel.mts $W normal 0.40 >> results/intel_hard.txt 2>&1
(for d in easy:0.30 normal:0.40 hard:0.52; do echo "${d%%:*} ${d##*:}"; $TSX tp_plan.mts $W ${d%%:*} ${d##*:} "Intel cards,One of each"; done) > results/tp_plan.txt 2>&1
echo done > results/chain3.done
