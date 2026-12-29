#!/bin/bash
# p120.sh PLAN DIFF "h1,h2" WAVES ACC: like p40.sh on 120 fresh word rolls (seeds 3000, 3007, ...).
F=$(python3 -c "print(','.join(str(3000+7*i) for i in range(120)))")
ACC=$5 SEEDS=$F $TSX plan.mts $1 $2 $3 $4 2>&1 | grep '"diff"' | python3 -c "
import sys,json
for l in sys.stdin:
    r=json.loads(l); print('$1','$2',r['h'],'wins',r['wins'],'Anchor left',r['anchorAvg'],'leaks',dict(list(r['leaksPerRun'].items())[:3]))"
