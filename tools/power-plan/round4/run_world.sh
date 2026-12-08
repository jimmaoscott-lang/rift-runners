#!/bin/bash
# Fix round 4 (Dec 7, 2026): one world's Power Plan cells at several Rail damage factors.
# Usage: run_world.sh WORLD [FACTORS] [STUDIO_COMMIT]
#   WORLD    4 to 8
#   FACTORS  default "1.0 0.9 0.85 0.8"
#   STUDIO_COMMIT default 897dc1a (Studio main on Dec 7, S-138 in)
# Makes a scratch folder in $SCRATCH (default /tmp/r4), clones the Studio read only, makes one copy per factor
# (rail_patch.py), bundles pp_par.mts, then for each factor runs tune + no_newest,no_rail,no_flame,control on
# Hard and Expert for the world's five levels. Output: $SCRATCH/res/w${WORLD}_r${F}.jsonl and .log
set -e
W=$1; FACTORS=${2:-"1.0 0.9 0.85 0.8"}; COMMIT=${3:-897dc1a}
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../../.." && pwd)
S=${SCRATCH:-/tmp/r4}; mkdir -p $S/res $S/out; cd $S
if [ ! -d studio ]; then
  git clone -q https://github.com/jimmaoscott-lang/rift-runners-studio.git studio
  (cd studio && git checkout -q $COMMIT && npm install --legacy-peer-deps --no-audit --no-fund > ../npm.log 2>&1)
fi
ln -sfn studio/node_modules node_modules
if [ -n "$CELLS_OVERRIDE" ]; then CELLS=$CELLS_OVERRIDE; else CELLS=""; for L in 1 2 3 4 5; do CELLS="$CELLS,w$W-l$L:hard,w$W-l$L:expert"; done; CELLS=${CELLS#,}; fi
for F in $FACTORS; do
  if [ ! -d r$F ]; then
    git clone -q studio r$F && (cd r$F && git checkout -q $COMMIT) && ln -sfn ../studio/node_modules r$F/node_modules
    python3 -I $REPO/tools/power-plan/round4/rail_patch.py r$F $F
    $REPO/tools/lab-speed/bundle.sh $S/r$F $REPO/tools/power-plan/round3/pp_par.mts out/pp_r$F.mjs
  fi
  echo "$(date -u +%T) start w$W x$F" >> res/w${W}_times.txt
  ROOT=$S/r$F WORKERS=$(nproc) node out/pp_r$F.mjs batch $CELLS >> res/w${W}_r$F.jsonl 2>> res/w${W}_r$F.log
  echo "$(date -u +%T) done w$W x$F" >> res/w${W}_times.txt
done
echo ALLDONE >> res/w${W}_times.txt
