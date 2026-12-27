# where.py PLAN.json ...: counts each plan's towers on the floor, on the rim and on the road (road pieces), from map.json's hollowUv.
import json, sys, collections
m = json.load(open('map.json')); H = m['hollowUv']; TRAIL = {'spike', 'golem', 'gravity', 'fog', 'shocktrap', 'sonic'}
def inside(u, v):
    ins = False; j = len(H) - 1
    for i in range(len(H)):
        (xi, yi), (xj, yj) = H[i], H[j]
        if (yi > v) != (yj > v) and u < (xj - xi) * (v - yi) / (yj - yi + 1e-9) + xi: ins = not ins
        j = i
    return ins
for f in sys.argv[1:]:
    p = json.load(open(f)); c = collections.defaultdict(list)
    for t in p: c['road' if t['type'] in TRAIL else 'floor' if inside(t['position']['u'], t['position']['v']) else 'rim'].append(t['type'])
    print(f.split('/')[-1], len(p), 'pieces |', ' | '.join('%s %d: %s' % (k, len(v), ', '.join('%d %s' % (n, t) for t, n in collections.Counter(v).most_common())) for k, v in c.items()))
