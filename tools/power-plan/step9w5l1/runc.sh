#!/bin/bash
# runc.sh FILE.json : score every candidate, 4 at a time, each in its own process
n=$(python3 -c "import json;print(len(json.load(open('$1'))))")
seq 0 $((n-1)) | xargs -P 4 -I{} sh -c "/home/claude/tests/node_modules/.bin/tsx mapcand.mts $1 {} 2>&1 | tail -1"
