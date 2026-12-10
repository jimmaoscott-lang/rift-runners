#!/bin/bash
# S-145 rule 3 on the scratch copy: each line "DIFF EXCLUDE SEEDS". MAP and ROOT from the caller.
cd "$(dirname "$0")"
xargs -P4 -L1 bash -c 'EXCLUDE=$1 LABSEEDS=$2 ROOT=$ROOT MAP=$MAP /home/claude/studio/node_modules/.bin/tsx score145.mts w3-l5 $0 cur 2>/dev/null'
