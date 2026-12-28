#!/bin/bash
# r3q.sh WAVES OUTDIR DIFF H < "tower seed" lines: Rule 3 rows like r3.sh, but it skips a row that already has a result, so a
# stopped run can go on. "none" is the control. P processes side by side (default 2). Then prints every tower against the
# control on the same seeds.
W=$1; O=$2; D=$3; H=$4; mkdir -p $O
while read t s; do grep -q '^{' $O/${t}_$s.out 2>/dev/null || echo $t $s; done | xargs -P ${P:-2} -L1 sh -c "EXCLUDE=\$([ \$0 = none ] || echo \$0) LABSEEDS=\$1 $TSX score.mts w8-l5 $D $H $W > $O/\$0_\$1.out 2>&1"
python3 - $O <<'P'
import sys,glob,json,collections,os
d=collections.defaultdict(dict)
for f in sorted(glob.glob(sys.argv[1]+'/*.out')):
    for l in open(f):
        if l.startswith('{'):
            t,s=os.path.basename(f)[:-4].rsplit('_',1); d[t][s]=json.loads(l)['win']
c=d['none']; rows=[]
for k,v in d.items():
    cs=[c[s] for s in v if s in c]; a=sum(v.values())/len(v); rows.append((a-(sum(cs)/len(cs) if cs else 0),k,v,a,sum(cs)/len(cs) if cs else None))
for diff,k,v,a,cc in sorted(rows): print(f"{k:12s} {v} avg {a:.1f}  control on the same seeds {cc:.1f}  diff {diff:+.1f}")
P
