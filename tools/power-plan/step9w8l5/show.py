# show.py PLAN...: the towers of a plan, short.
import json, sys
from collections import Counter
for p in sys.argv[1:]:
    P = json.load(open(p)); print(p.split('/')[-1], len(P), dict(Counter(t['type'] for t in P).most_common()))
    if len(sys.argv) == 2:
        for t in sorted(P, key=lambda t: t['buyBeforeWave']): print('  W%d' % t['buyBeforeWave'], t['type'], t['position'], ' '.join((u.get('spec') or 'L%d' % u['level']) + '@%d' % u.get('buyBeforeWave', 0) for u in t.get('upgrades') or []))
