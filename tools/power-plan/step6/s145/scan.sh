#!/bin/bash
# S-145 health scan: ROOT and MAP set by the caller; lines "DIFF BAL" on stdin; 4 at a time.
cd "$(dirname "$0")"
xargs -P4 -L1 bash -c 'ROOT=$ROOT MAP=$MAP LABSEEDS=${LABSEEDS:-101,202} /home/claude/studio/node_modules/.bin/tsx score145.mts w3-l5 $0 $1 2>/dev/null'
