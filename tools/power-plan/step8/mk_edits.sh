#!/bin/bash
# mk_edits.sh FROM_COMMIT TO_COMMIT OUT_DIR TESTED_ON : writes an .edits.txt (FIND and REPLACE) for every changed
# existing file between two commits of the working copy, copies whole new files, and writes the full patch.
set -e
FROM=$1; TO=$2; OUT=$3; ON=$4; W=${W:-/home/claude/work}; M=/home/user/rift-runners/tools/power-plan/round3/make_edits.py
mkdir -p $OUT; cd $W
git diff $FROM $TO -- src > $OUT/$(basename $OUT).patch
for f in $(git diff --name-only --diff-filter=M $FROM $TO -- src); do
  git show $FROM:$f > /tmp/claude-0/s/800103104115/scratchpad/base.tmp; git show $TO:$f > /tmp/claude-0/s/800103104115/scratchpad/new.tmp
  python3 -I $M /tmp/claude-0/s/800103104115/scratchpad/base.tmp /tmp/claude-0/s/800103104115/scratchpad/new.tmp $f "$ON" $OUT/$(basename $f).edits.txt
done
for f in $(git diff --name-only --diff-filter=A $FROM $TO -- src); do git show $TO:$f > $OUT/$(basename $f); echo "new file $f"; done
