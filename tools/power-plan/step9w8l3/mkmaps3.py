#!/usr/bin/env python3
"""mkmaps3.py OUT: round 3 for Hydra Pools, the hook (family W of mkmaps2.py) with a wider, flatter pool, so the Starfall
Array can fire across the water from the north or south rock. Names: W3_cx_rx_ry_a1_d."""
import json, sys, itertools
from mkmaps import arc, pool, mk
out = []
for cx, rx, ry, a1, d in itertools.product([0.46], [0.22, 0.25, 0.28], [0.15, 0.18, 0.21], [-45, -60], [0.09, 0.12]):
    cy = 0.50
    a = arc(cx, cy, rx, ry, 235, a1)
    ex = cx + rx + d
    path = [[a[0][0] - 0.01, 0.09]] + a + [[min(0.9, ex), cy - ry - 0.03], [min(0.93, ex + 0.03), cy - 0.05], [min(0.93, ex + 0.02), cy + 0.12], [min(0.9, ex - 0.03), cy + ry + 0.04]]
    out.append(mk('W3_%g_%g_%g_%g_%g' % (cx, rx, ry, a1, d), path, pool(cx, cy, rx, ry), warden=[min(0.95, ex + 0.03), min(0.93, cy + ry + 0.13)]))
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
