#!/bin/bash
# runc2.sh FILE.json : score every candidate, each in its own process
n=$(python3 -c "import json;print(len(json.load(open('$1'))))")
for i in $(seq 0 $((n-1))); do /home/claude/tests/node_modules/.bin/tsx mapcand2.mts $1 $i 2>&1 | tail -1 & done; wait
