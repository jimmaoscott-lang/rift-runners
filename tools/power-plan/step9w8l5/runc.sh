#!/bin/bash
# runc.sh FILE.json [P]: coverage score for every candidate in FILE (one process each, P side by side). ROOT = scratch Studio copy.
F=$1; N=$(python3 -c "import json;print(len(json.load(open('$F'))))")
seq 0 $((N-1)) | xargs -P ${2:-4} -I{} sh -c "$TSX mapcand.mts $F {} 2>/dev/null | grep '^{'"
