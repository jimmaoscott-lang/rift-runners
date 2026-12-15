# mkmap_final.py: the chosen Lava Steps sketch (map.json) and two pool-size tries (map_r70.json, map_r110.json).
# One rift (top left). The road steps down to the right in four steps, turns at the east cliff, and steps back down to
# the left in four steps to the Anchor. A lava fall runs down from the top edge, under one bridge on the third step,
# into a lava pool inside the bend. No tower on lava; no trail defender on the bridge.
import json, math, os
PX, PY = float(os.environ.get("PX", 0.68)), float(os.environ.get("PY", 0.53))
def stairs(p0, p1, n, first='h'):
    (u0, v0), (u1, v1) = p0, p1; du, dv = (u1 - u0) / n, (v1 - v0) / n; pts = [[u0, v0]]; u, v = u0, v0
    for k in range(n):
        if first == 'h': u += du; pts.append([round(u, 4), round(v, 4)]); v += dv; pts.append([round(u, 4), round(v, 4)])
        else: v += dv; pts.append([round(u, 4), round(v, 4)]); u += du; pts.append([round(u, 4), round(v, 4)])
    return pts
road = stairs([0.04, 0.16], [0.84, 0.5], 4) + stairs([0.84, 0.5], [0.5, 0.84], 4, first='v')[1:] + [[0.5, 0.86]]
def ell(cx, cy, r, n=20): return [[round(cx + r / 1600 * math.cos(2 * math.pi * k / n), 4), round(cy + r / 900 * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
for tag, R in [("", 90), ("_r70", 70), ("_r110", 110)]:
    fall = [[0.515, 0.0], [0.555, 0.0], [0.585, 0.30], [0.615, 0.47], [0.575, 0.49], [0.545, 0.31]]
    m = {'name': f'Lava Steps sketch: one rift, two stair flights, lava fall and pool (R {R})', 'pathUv': road, 'riftUv': road[0],
         'campUv': [0.5, 0.86], 'wardenUv': [0.42, 0.8],
         'noBuildPolys': [{'points': fall, 'label': 'lava fall'}, {'points': ell(PX, PY, R), 'label': 'lava pool'}],
         'bridgePolys': [{'points': [[0.53, 0.28], [0.61, 0.28], [0.61, 0.38], [0.53, 0.38]], 'label': 'bridge over the lava fall'}]}
    json.dump(m, open(f'map{tag}.json', 'w'), indent=0)
json.dump([json.load(open(f'map{t}.json')) for t in ['', '_r70', '_r110']], open('mfinal.json', 'w'))
print(road)
