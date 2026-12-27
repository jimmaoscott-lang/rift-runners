#!/bin/bash
# p40.sh PLAN DIFF "h1,h2" WAVES [ACC]: one plan on 40 fresh word rolls (seeds 3000, 3007, ...). Prints wins of 40 and the Anchor left.
F40=$(python3 -c "print(','.join(str(3000+7*i) for i in range(40)))")
ACC=${5:-0.95} SEEDS=$F40 $TSX plan.mts $1 $2 $3 $4 2>&1 | grep '"diff"' | python3 -c "
import sys,json
for l in sys.stdin:
    r=json.loads(l); print('$1','$2',r['h'],'wins of 40:',r['wins'].split('/')[0],'Anchor left',round(r['anchorAvg']*8/40,1),'leaks',{k:round(v*8/40,1) for k,v in list(r['leaksPerRun'].items())[:3]},'dmg',dict(list(r['dmg'].items())[:5]))"
