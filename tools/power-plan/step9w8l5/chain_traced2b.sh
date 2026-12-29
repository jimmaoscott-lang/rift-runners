#!/bin/bash
# chain_traced2b.sh NAME START "h1 h2" NOT: stage 1b round 2, plan searches on 16 rolls (5000, 5011, ...) instead of 8, because the 8-roll winners
# won 8 of 8 there and only 25 to 32 of 40 fresh ones. Judged later on the 40 rolls of p40.sh.
. ./env_traced.sh; export WAVES=./waves_traced.json; mkdir -p results/traced/opt
SEEDS=$(python3 -c "print(','.join(str(5000+11*i) for i in range(16)))") NOT=$4 SEED=${5:-101}; export SEEDS NOT SEED
cur=$2; for h in $3; do ACC=${ACC:-0.95} ITER=${ITER:-200} $TSX planopt.mts $cur ${DIFF:-expert} $h smart/tries_traced/$1_$h.json > results/traced/opt/$1_$h.log 2>&1; cur=smart/tries_traced/$1_$h.json; done
