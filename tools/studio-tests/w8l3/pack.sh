#!/bin/bash
# Makes studio-code/S-### from two chained copies: edit files for changed files, whole new files, a patch, and the check.
# Usage: pack.sh PREV_COPY THIS_COPY ### [COMMIT]
set -e
P=$1; T=$2; N=$3; C=${4:-7ba812d}; R=$(cd "$(dirname "$0")/../../.." && pwd); D=$R/studio-code/S-$N; mkdir -p $D
rm -f $D/*.edits.txt $D/*.patch
cd $T; for f in $(find src scripts -type f | sort); do
  if [ ! -f $P/$f ]; then cp $f $D/; echo "new $f"
  elif ! cmp -s $P/$f $f; then python3 -I $R/tools/power-plan/round3/make_edits.py $P/$f $T/$f $f "$C plus the prompts before S-$N" $D/$(basename $f).edits.txt >/dev/null; fi; done
(cd /; diff -ru $P/src $T/src | sed "s#^--- $P/#--- a/#; s#^+++ $T/#+++ b/#" > $D/S-$N.patch || true)
python3 -I $R/tools/studio-tests/apply_edits_check.py $D $P $T
