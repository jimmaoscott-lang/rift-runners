#!/usr/bin/env python3
"""mkmaps5.py OUT: round 5 for Hydra Pools. Round 4's pick had a hairpin where the shore road turned back at the north-east. Here
the shore road leaves the pool at the east end and makes one round bend (an upside-down U) into the way out, which runs south
down the outside of the east shore to the camp. Names: H_rx_ry_a1_w_h (a1 = where the road leaves the shore, w = how far
apart the shore road and the way out are, h = how high the bend goes)."""
import json, sys, itertools
from mkmaps import arc, pool, mk
def hook2(name, cx, cy, rx, ry, a1, w, h, island=None, inset=0.028):
    a = arc(cx, cy, rx, ry, 235, a1); ex, ey = a[-1]
    tail = [[ex - 0.004, ey - h * 0.55], [ex + w * 0.22, ey - h], [ex + w * 0.72, ey - h], [ex + w, ey - h * 0.45], [ex + w + 0.012, cy + 0.06], [ex + w - 0.03, cy + ry + 0.06]]
    path = [[round(a[0][0] - 0.01, 4), 0.09]] + a + tail
    path = [[round(min(0.93, x), 4), round(y, 4)] for x, y in path]
    return mk(name, path, pool(cx, cy, rx, ry, island, inset), warden=[min(0.95, path[-1][0] + 0.07), min(0.92, path[-1][1] + 0.10)])
if __name__ == '__main__':
    out = []
    for rx, ry, a1, w, h in itertools.product([0.25, 0.28], [0.15, 0.17], [-15, -30, -45], [0.10, 0.13], [0.08, 0.12]):
        out.append(hook2('H_%g_%g_%g_%g_%g' % (rx, ry, a1, w, h), 0.45, 0.50, rx, ry, a1, w, h))
    json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
