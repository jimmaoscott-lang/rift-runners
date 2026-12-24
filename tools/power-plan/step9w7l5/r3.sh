#!/bin/bash
# r3.sh WAVES OUTDIR DIFF H "SEEDS" "tower ...": Rule 3 rows (the robot's winning plans with one tower taken off the level). "none" is the control.
W=$1; O=$2; D=$3; H=$4; mkdir -p $O
for t in $6; do for s in $5; do echo $t $s; done; done | xargs -P ${P:-4} -L1 sh -c "EXCLUDE=\$([ \$0 = none ] || echo \$0) LABSEEDS=\$1 $TSX score.mts w7-l5 $D $H $W > $O/\$0_\$1.out 2>&1"
python3 - $O <<'P'
import sys,glob,json,collections,os
d=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1]+'/*.out')):
    for l in open(f):
        if l.startswith('{'): d[os.path.basename(f).rsplit('_',1)[0]].append(json.loads(l)['win'])
c=sum(d['none'])/max(1,len(d['none']))
for k,v in sorted(d.items(), key=lambda kv: sum(kv[1])/len(kv[1])): print(k, v, 'avg', round(sum(v)/len(v),1), 'vs control', round(sum(v)/len(v)-c,1))
P
