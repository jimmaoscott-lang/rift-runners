#!/usr/bin/env python3
"""mkmap.py: writes map.json, the picked sketch ("the hook", from H_0.28_0.17_-30_0.13_0.12 of round 5, with the road joining the
shore a little further along the north-west, A0 = 250). The road comes down from the rift on the north edge, follows the west,
south and east shores of the long pool, leaves the shore at the east end, makes one round bend and runs south down the
outside of the east shore to the camp. The pool reaches to the road's inner edge, so no tower stands inside the ring; the
north shore is open rock. Env A0 (where the road meets the shore), ISLAND=u,v,r, OUT."""
import json, os
from mkmaps import arc, pool, mk
cx, cy, rx, ry, a1, w, h = 0.45, 0.50, 0.28, 0.17, -30, 0.13, 0.12
a = arc(cx, cy, rx, ry, float(os.environ.get('A0', 250)), a1); ex, ey = a[-1]
tail = [[ex - 0.004, ey - h * 0.55], [ex + w * 0.22, ey - h], [ex + w * 0.72, ey - h], [ex + w, ey - h * 0.45], [ex + w + 0.012, cy + 0.06], [ex + w - 0.03, cy + ry + 0.06]]
path = [[round(a[0][0] + 0.01, 4), 0.09]] + a + tail
path = [[round(min(0.93, x), 4), round(y, 4)] for x, y in path]
isl = tuple(map(float, os.environ['ISLAND'].split(','))) if os.environ.get('ISLAND') else None
# the pool also fills the mouth of the ring on the north side up to a straight north shore
m = mk('hook', path, pool(cx, cy, rx, ry, isl, 0.028), warden=[0.88, 0.83])
m['riftUv'] = path[0]; m['campUv'] = path[-1]
json.dump(m, open(os.environ.get('OUT', 'map.json'), 'w')); print(path)
