#!/bin/bash
# sw.sh WAVES OUTDIR "SEEDS" "diff:h ..." : robot sweep, one process a cell and seed, shares four cores evenly. (stage 1b, Dec 24)
W=$1; O=$2; mkdir -p $O
for c in $4; do for s in $3; do echo ${c%%:*} ${c##*:} $s; done; done | xargs -P ${P:-4} -L1 sh -c "LABSEEDS=\$2 $TSX score.mts w7-l5 \$0 \$1 $W > $O/\$0_\$1_\$2.out 2>&1"
python3 - $O <<'P'
import sys,glob,json,collections
d=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1]+'/*.out')):
    r=[json.loads(l) for l in open(f) if l.startswith('{')]
    for x in r: d[x['diff'],x['h']].append((x['win'],x['rnd'],x['best'][0]))
    if not r: print('NO RESULT',f)
for k,v in sorted(d.items()): print(*k,'win',[a[0] for a in v],'avg',round(sum(a[0] for a in v)/len(v),1),'random',round(sum(a[1] for a in v)/len(v),1),'best',[a[2] for a in v])
P
