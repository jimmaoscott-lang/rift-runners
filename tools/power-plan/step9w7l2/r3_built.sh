#!/bin/bash
# r3_built.sh TOWER SEED OUTDIR: rule 3 on the built level (four Rift Locks), Hard at its own health, one Lab seed.
# TOWER = none for the control. Env ROOT = scratch Studio with S-381 to S-388 (node_modules linked), TSX = its tsx.
# About 40 s each; run 3 or 4 at a time, for example: xargs -P 3 -L 1 ./r3_built.sh < jobs.txt
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$3"
X=$([ "$1" = none ] && echo '' || echo "$1")
NEW=$ROOT EXCLUDE=$X LABSEEDS=$2 ${TSX:-tsx} "$HERE/../../difficulty/score.mts" w7-l2 hard > "$3/$1.$2.out" 2>&1
