#!/usr/bin/env python3
"""mkmaps2.py OUT: round 2 for Hydra Pools, a grid of sizes for three families (see mkmaps.py for the angle rule).
W = "the hook": in from the north edge, down the west shore, round the south and east, nearly closed at the north, then the
    road turns back and runs down the outside of the east shore to the camp (a band of rock between shore road and way out).
O = the omega with its legs pulled in close to the pool.
N = the plain C from round 1 with smaller pools and a tighter gap."""
import json, sys, itertools
from mkmaps import arc, pool, mk
out = []
for cx, rx, ry, a1, d in itertools.product([0.44, 0.48], [0.17, 0.20, 0.23], [0.22, 0.26, 0.30], [-50, -70, -85], [0.07, 0.10, 0.13]):
    cy = 0.52
    a = arc(cx, cy, rx, ry, 240, a1)
    ex = cx + rx + d
    path = [[a[0][0] - 0.01, 0.09]] + a + [[min(0.9, ex), cy - ry - 0.02], [min(0.93, ex + 0.03), cy - 0.05], [min(0.93, ex + 0.02), cy + 0.12], [min(0.9, ex - 0.03), cy + ry + 0.02]]
    out.append(mk('W_%g_%g_%g_%g_%g' % (cx, rx, ry, a1, d), path, pool(cx, cy, rx, ry), warden=[min(0.95, ex + 0.05), min(0.93, cy + ry + 0.08)]))
for cx, rx, ry, half, d in itertools.product([0.50], [0.15, 0.18, 0.21], [0.20, 0.24], [25, 40], [0.08, 0.11]):
    cy = 0.42; vf = cy + ry + d * 1.78 * 0.8
    a = arc(cx, cy, rx, ry, 90 + half, 450 - half)
    wl = cx - rx - d; el = cx + rx + d
    path = [[wl, 0.09], [wl, vf], [a[0][0], vf]] + a + [[a[-1][0], vf], [el, vf], [el, cy]]
    out.append(mk('O_%g_%g_%g_%g' % (rx, ry, half, d), path, pool(cx, cy, rx, ry), warden=[min(0.95, el + 0.06), cy - 0.05]))
for cx, rx, ry, a1 in itertools.product([0.46], [0.15, 0.17, 0.19], [0.20, 0.23, 0.26], [-55, -70, -85]):
    cy = 0.50; a = arc(cx, cy, rx, ry, 245, a1)
    path = [[a[0][0] - 0.01, 0.09]] + a + [[cx + rx + 0.10, cy - ry - 0.03], [cx + rx + 0.20, cy - ry + 0.06], [cx + rx + 0.22, cy]]
    out.append(mk('N_%g_%g_%g' % (rx, ry, a1), path, pool(cx, cy, rx, ry)))
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
