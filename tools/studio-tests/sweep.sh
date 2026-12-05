#!/bin/bash
# usage: sweep.sh LEVEL SEEDS bal1 bal2 ...
L=$1; S=$2; shift 2
printf "%s\n" "$@" | xargs -P 2 -I{} ./node_modules/.bin/tsx w3x.ts $L expert {} $S 2>/dev/null
