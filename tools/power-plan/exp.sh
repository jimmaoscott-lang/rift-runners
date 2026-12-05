#!/bin/bash
# one experiment line: LEVEL DIFF BAL EXCLUDE(or -) CRMOD
run() { EX=$4; [ "$EX" = "-" ] && EX=""; FIX=D K=1 EXCLUDE=$EX CRMOD=$5 node_modules/.bin/tsx w4x.ts $1 $2 $3 101,202 | tail -1 | sed "s/^/[$5 ex=$4] /"; }
export -f run
