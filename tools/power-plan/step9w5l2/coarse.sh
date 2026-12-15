#!/bin/bash
# coarse.sh WAVES OUTDIR: 2-seed health sweep on all four difficulties (2 processes at a time; the workspace has 2 cores).
W=$1; O=$2; mkdir -p $O
T=/home/claude/tests/studio/node_modules/.bin/tsx
{ echo "easy ${EH:-0.1,0.16}"; echo "normal ${NH:-0.2,0.26}"; echo "hard ${HH:-0.3,0.36}"; echo "expert ${XH:-0.3,0.34}"; } | \
  xargs -P 2 -L 1 sh -c "LABSEEDS=${LS:-101,202} $T score.mts w5-l2 \$0 \$1 $W > $O/\$0.out 2>&1"
cat $O/*.out | grep '^{'
