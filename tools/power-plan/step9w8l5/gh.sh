#!/bin/bash
# gh.sh PLAN OUT [P]: the ground-hold check on every wall, ten walls a process, P side by side. Prints what failed and the top trap share.
mkdir -p $2; ls ${WALLS:-results/gh/walls}/*.json | xargs -P ${3:-2} -n 10 sh -c 'n=$(basename $1 .json); $TSX wrap.mts groundhold w8-l5 $0 "$@" > '$2'/$n.txt 2>&1' $1
cat $2/*.txt | grep -c "^PASS wall"; cat $2/*.txt | grep "FAIL"; cat $2/*.txt | grep "PLAN\|plan" | sort -u | head -3
cat $2/*.txt | grep -o "top trap [a-z]* [0-9]*%" | sort -t' ' -k4 -rn | head -2
