#!/usr/bin/env python3
"""mkmaps.py OUT [ROUND]: road sketches for Hydra Pools (W8-L3, Dec 27). One rift, one road that runs most of the way round a
wide pool. No tower can stand in the pool. Angles: 0 = east, 90 = south, 180 = west, 270 = north (the screen's y runs down).
Families: O = an omega, the road walks in along the south, goes round the pool and walks out along the south (the two legs
make a neck of rock); C = a C, in at one end and out at the other; N = in from the north edge, round the pool and out to a
camp on the east; an "i" at the end of a name = a small rock island in the pool."""
import json, math, sys
RIFT_N = {"label": "No tower can stand over the rift", "points": [[0, 0], [1, 0], [1, 0.09], [0, 0.09]]}
def arc(cx, cy, rx, ry, a0, a1, step=22.5):
    n = max(2, int(round(abs(a1 - a0) / step)) + 1)
    return [[round(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), 4), round(cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1))), 4)] for i in range(n)]
def pool(cx, cy, rx, ry, island=None, inset=0.035):
    # the pool sits inside the ring, a little in from the road, so road traps still fit on the road
    rx2, ry2 = rx - inset, ry - inset * 1.78
    pts = arc(cx, cy, rx2, ry2, 0, 337.5)
    if island:
        ix, iy, ir = island
        pts = arc(cx, cy, rx2, ry2, 0, 360) + [[ix + ir, iy]] + arc(ix, iy, ir, ir * 1.78, 360, 0)[1:] + [[cx + rx2, cy]]
    return {"label": "No tower can stand in the pool", "points": pts}
def mk(name, path, pl, warden=None, extra=()):
    camp = path[-1]
    return {"name": name, "pathUv": path, "noBuildPolys": [RIFT_N, pl] + list(extra), "wardenUv": warden or [min(0.95, camp[0] + 0.05), min(0.93, camp[1] + 0.08)]}
def omega(name, cx, cy, rx, ry, half, vf, rift, camp, island=None):
    # half = half the open angle of the neck at the south. The west leg comes from the rift, the east leg goes to the camp.
    a = arc(cx, cy, rx, ry, 90 + half, 450 - half)
    return mk(name, rift + [[a[0][0], vf]] + a + [[a[-1][0], vf]] + camp, pool(cx, cy, rx, ry, island))
def cee(name, cx, cy, rx, ry, a0, a1, rift, camp, island=None):
    return mk(name, rift + arc(cx, cy, rx, ry, a0, a1) + camp, pool(cx, cy, rx, ry, island))
R1 = [
 omega('O1', 0.50, 0.44, 0.22, 0.27, 25, 0.84, [[0.03, 0.84]], [[0.86, 0.84]]),
 omega('O2', 0.50, 0.42, 0.20, 0.25, 30, 0.82, [[0.12, 0.09], [0.12, 0.82]], [[0.86, 0.82]]),
 omega('O3', 0.48, 0.42, 0.18, 0.24, 30, 0.80, [[0.14, 0.09], [0.14, 0.80]], [[0.84, 0.80], [0.84, 0.50]]),
 omega('O4', 0.50, 0.40, 0.17, 0.22, 35, 0.76, [[0.16, 0.09], [0.16, 0.76]], [[0.82, 0.76], [0.82, 0.46]]),
 omega('O5', 0.50, 0.40, 0.15, 0.20, 35, 0.74, [[0.20, 0.09], [0.20, 0.74]], [[0.80, 0.74], [0.80, 0.44]]),
 omega('O2i', 0.50, 0.42, 0.20, 0.25, 30, 0.82, [[0.12, 0.09], [0.12, 0.82]], [[0.86, 0.82]], (0.50, 0.42, 0.035)),
 omega('O3i', 0.48, 0.42, 0.18, 0.24, 30, 0.80, [[0.14, 0.09], [0.14, 0.80]], [[0.84, 0.80], [0.84, 0.50]], (0.44, 0.40, 0.03)),
 # N: rift on the north edge, the road comes down the west shore, goes round the south and the east and nearly closes at the north
 cee('N1', 0.50, 0.50, 0.24, 0.30, 250, -40, [[0.42, 0.09]], [[0.80, 0.22], [0.88, 0.30]]),
 cee('N2', 0.48, 0.50, 0.21, 0.28, 245, -55, [[0.39, 0.09]], [[0.74, 0.20], [0.86, 0.26]]),
 cee('N3', 0.46, 0.50, 0.19, 0.26, 240, -70, [[0.36, 0.09]], [[0.66, 0.16], [0.82, 0.20], [0.86, 0.40]]),
 cee('N2i', 0.48, 0.50, 0.21, 0.28, 245, -55, [[0.39, 0.09]], [[0.74, 0.20], [0.86, 0.26]], (0.48, 0.50, 0.035)),
 # C: rift on the west edge, round the north, east and south, then back west under itself to a camp in the south-west
 cee('C1', 0.50, 0.44, 0.22, 0.27, 200, 500, [[0.03, 0.30]], [[0.20, 0.70], [0.12, 0.84]]),
 cee('C2', 0.52, 0.44, 0.20, 0.25, 195, 480, [[0.03, 0.34]], [[0.30, 0.78], [0.14, 0.84]]),
]
if __name__ == '__main__':
    json.dump(R1, open(sys.argv[1], 'w'), indent=0); print(len(R1))
