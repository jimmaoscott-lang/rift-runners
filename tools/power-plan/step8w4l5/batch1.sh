#!/bin/bash
# batch1.sh: draft health checks (8 seeds Hard and Expert, 4 seeds Easy and Normal), rule 3 on Hard, Golem tests on Expert.
T=/home/claude/tests/node_modules/.bin/tsx; R=results/draft
run() { local tag=$1; shift; env "$@" > /dev/null; }
( $T score.mts w4-l5 hard 0.09,0.1 waves_v6.json 2>&1 | grep '^{' > $R/hard.out
  for x in fog flame laser tesla mortar; do EXCLUDE=$x $T score.mts w4-l5 hard 0.095 waves_v6.json 2>&1 | grep '^{' | sed "s/^/no-$x /" >> $R/rule3.out; done ) &
( $T score.mts w4-l5 expert 0.11,0.12,0.13 waves_v6.json 2>&1 | grep '^{' > $R/expert.out
  EXCLUDE=golem $T score.mts w4-l5 expert 0.12 waves_v6.json 2>&1 | grep '^{' | sed 's/^/leap-nogolem /' >> $R/golem.out ) &
( $T score.mts w4-l5 normal 0.1,0.11,0.12 waves_v7easy.json 2>&1 | grep '^{' > $R/normal.out
  $T score.mts w4-l5 easy 0.05,0.06 waves_v7easy.json 2>&1 | grep '^{' > $R/easy.out ) &
( NO_LEAP=1 $T score.mts w4-l5 expert 0.12 waves_v6.json 2>&1 | grep '^{' | sed 's/^/noleap /' >> $R/golem.out
  NO_LEAP=1 EXCLUDE=golem $T score.mts w4-l5 expert 0.12 waves_v6.json 2>&1 | grep "^{" | sed "s/^/noleap-nogolem /" >> $R/golem.out ) &
wait
