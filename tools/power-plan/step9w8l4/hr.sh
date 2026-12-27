#!/bin/bash
# hr.sh OUTDIR "h1 h2" PLAN... : Hard headroom (40 rolls, 80% reader), one process per plan and health, P side by side.
. ./env.sh; O=$1; HS=$2; shift 2; mkdir -p $O; export WAVES=${WAVES:-./waves_draft.json}
for h in $HS; do for p in "$@"; do echo $h $p; done; done | xargs -P ${P:-3} -L1 sh -c 'N=${N:-40} H=$0 $TSX wrap.mts ../../difficulty/headroom/headroom.mts w8-l4 hard $1 2>/dev/null | grep "^{" > '$O'/$0_$(basename $1 .json).txt'
cat $O/*.txt | python3 -c "
import sys,json
for l in sys.stdin:
    r=json.loads(l); print(r['own'],r['plan'].split('/')[-1],'headroom',r['half'],'warn',r['warn'],r['row'])"
