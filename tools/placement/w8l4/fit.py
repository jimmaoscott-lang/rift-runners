"""W8-L4 trace step 1 (Dec 27, 2026): the one Blackout Hollow road. The painted road is straight legs and round bends, so its centre
line is built from the measured legs: x 784, y 201.5, x 1162, y 348, x 251, y 496.5 (middle of the pale band, slope_mask.py) with
bend radii 50, 73 and 74, then checked against the road's own distance map (road.npy: the centre should sit about 17 px in).
Usage: python3 fit.py ROAD.npy   Writes fit_paths.json."""
import json, sys, math, numpy as np
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
def arc(cx, cy, r, a0, a1, n): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
ROAD = [(784, 70), (784, 110)] + arc(834, 151.5, 50, 180, 90, 4) + [(960, 201.5)] + arc(1088.7, 274.75, 73.25, -90, 90, 8) + [(960, 348), (820, 348), (680, 348), (540, 348), (430, 348)] \
     + arc(325, 422.25, 74.25, -90, -270, 8) + [(430, 496.5), (550, 496.5), (666, 498)]
c = catmull([(x / PW, y / PH) for x, y in ROAD], 12); D = np.load(sys.argv[1])
px = np.c_[c[:, 0] * PW / MAP_W, c[:, 1] * PH / MAP_H]; k = (px[:, 1] > 135) & ~((px[:, 0] > 610) & (px[:, 1] > 450))
v = np.array([D[int(round(y)), int(round(x))] for x, y in px[k]]); print('distance to the road edge along the line: min', v.min().round(1), 'mean', v.mean().round(1), 'max', v.max().round(1))
print(len(ROAD), 'points;', round(float(np.sum(np.hypot(*np.diff(px, axis=0).T)))), 'painting px')
json.dump([[[round(x / PW, 4), round(y / PH, 4)] for x, y in ROAD]], open('fit_paths.json', 'w'), indent=0)
