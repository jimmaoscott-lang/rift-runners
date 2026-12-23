#!/bin/bash
# r3seed.sh WAVES H OUTDIR SEEDS towers...: rule 3 with one Lab seed a run, so runs share four cores evenly.
# "none" is the control. OUTDIR/<tower>_<seed>.out (stage 1b, Dec 23).
W=$1; H=$2; O=$3; S=$4; shift 4; mkdir -p $O
for t in "$@"; do for s in $S; do echo $t $s; done; done | xargs -P ${P:-4} -L1 sh -c "EXCLUDE=\$( [ \$0 = none ] || echo \$0 ) LABSEEDS=\$1 $TSX score.mts w7-l3 hard $H $W > $O/\$0_\$1.out 2>&1"
