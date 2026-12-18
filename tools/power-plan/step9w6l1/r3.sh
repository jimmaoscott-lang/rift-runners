#!/bin/bash
# r3.sh WAVES H OUTDIR [towers...]: rule 3 on Hard: control plus one run per tower left out (4 Lab seeds unless LS is set).
W=$1; H=$2; O=$3; shift 3; mkdir -p $O
T=${TSX:-/home/claude/studio/node_modules/.bin/tsx}
{ echo none; for t in "$@"; do echo $t; done; } | xargs -P ${P:-4} -I{} sh -c "EXCLUDE=\$( [ {} = none ] && echo '' || echo {} ) LABSEEDS=${LS:-101,202,303,404} $T score.mts w6-l1 hard $H $W > $O/{}.out 2>&1"
for f in $O/*.out; do echo "$(basename $f .out) $(grep '^{' $f)"; done
