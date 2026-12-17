#!/bin/bash
# runc.sh FILE.json: coverage score for every candidate in FILE (one process each). ROOT = scratch Studio copy.
F=$1; N=$(python3 -c "import json;print(len(json.load(open('$F'))))")
for i in $(seq 0 $((N-1))); do /home/claude/studio/node_modules/.bin/tsx mapcand.mts $F $i 2>/dev/null | grep '^{'; done
