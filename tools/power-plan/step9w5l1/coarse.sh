#!/bin/bash
# coarse.sh WAVES OUTDIR: 2-seed health sweep on all four difficulties (4 processes at a time).
W=$1; O=$2; mkdir -p $O
T=/home/claude/tests/node_modules/.bin/tsx
{ echo "easy ${EH:-0.08,0.12}"; echo "normal ${NH:-0.16,0.22}"; echo "hard ${HH:-0.16,0.2}"; echo "expert ${XH:-0.18,0.22}"; } | \
  xargs -P 4 -L 1 sh -c "LABSEEDS=101,202 $T score.mts w5-l1 \$0 \$1 $W > $O/\$0.out 2>&1"
cat $O/*.out | grep '^{'
