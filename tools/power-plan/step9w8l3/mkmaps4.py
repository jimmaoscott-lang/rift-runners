#!/usr/bin/env python3
"""mkmaps4.py OUT: round 4 for Hydra Pools, the picked hook (W3_0.46_0.28_0.15_-60_0.09 of round 3) with and without a small rock
island in the pool. P1 = no island; P2 = island in the middle; P3 = island in the west third; P4 = island in the east third;
P5, P6 = P1 and P3 with the pool a little taller (ry 0.17)."""
import json, sys
from mkmaps import arc, pool, mk
def hook(name, cx, cy, rx, ry, a1, d, island=None):
    a = arc(cx, cy, rx, ry, 235, a1)
    ex = cx + rx + d
    path = [[a[0][0] - 0.01, 0.09]] + a + [[min(0.9, ex), cy - ry - 0.03], [min(0.93, ex + 0.03), cy - 0.05], [min(0.93, ex + 0.02), cy + 0.12], [min(0.9, ex - 0.03), cy + ry + 0.04]]
    return mk(name, path, pool(cx, cy, rx, ry, island), warden=[min(0.95, ex + 0.03), min(0.93, cy + ry + 0.13)])
out = [hook('P1', 0.46, 0.50, 0.28, 0.15, -60, 0.09), hook('P2', 0.46, 0.50, 0.28, 0.15, -60, 0.09, (0.46, 0.50, 0.028)),
       hook('P3', 0.46, 0.50, 0.28, 0.15, -60, 0.09, (0.33, 0.50, 0.028)), hook('P4', 0.46, 0.50, 0.28, 0.15, -60, 0.09, (0.58, 0.50, 0.028)),
       hook('P5', 0.46, 0.50, 0.28, 0.17, -60, 0.09), hook('P6', 0.46, 0.50, 0.28, 0.17, -60, 0.09, (0.33, 0.50, 0.028))]
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
