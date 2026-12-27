#!/bin/bash
# chain5.sh: after the wall search: the four closest Rule 3 rows (Gamma Ray, Starfall Array, Frost Totem, Nova Bomb) on the other
# four seeds, so each has all eight. results/r3_all.txt is the final table.
. ./env.sh; export P=3
while [ ! -f results/chain4.done ]; do sleep 5; done
./r3q.sh waves_draft.json results/r3 hard 0.52 < results/r3_jobs_more.txt > results/r3_all.txt 2>&1
echo done > results/chain5.done
