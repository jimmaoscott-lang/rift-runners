"""W8-L5 trace step 1 (Dec 28, 2026): the Heart of the Rift roads. The painted road is straight legs with square, slightly rounded bends, so
the centre line is built from the measured legs (road_mask.py): west x 294.5, east x 1106.5, y 164.5, x 700.5, y 258.5, x 433.5, y 477.5,
x 966, y 633.5, the lamp at (630, 633). Every bend is a short arc of radius RAD. Road 0 west, road 1 east, road 2 the Heart's own way: from the
foot of the broken steps in the pit (692, 335) up to the road. Checked against the road's own distance map.
Usage: python3 fit.py ROAD.npy   Writes fit_paths.json."""
import json, sys, math, numpy as np
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH, RAD = 1400, 782, 24
LAST = [(700.5, 258.5), (433.5, 258.5), (433.5, 477.5), (966, 477.5), (966, 633.5), (630, 633)]
LEGS = [[(294.5, 70), (294.5, 164.5), (700.5, 164.5)] + LAST, [(1106.5, 70), (1106.5, 164.5), (700.5, 164.5)] + LAST, [(692, 335), (686, 287), (655, 258.5)] + LAST[1:]]
def build(C):
    pts = [C[0]]; C = [np.array(c, float) for c in C]
    for i in range(1, len(C) - 1):
        a, c, b = C[i - 1], C[i], C[i + 1]; ua, ub = (a - c) / np.hypot(*(a - c)), (b - c) / np.hypot(*(b - c))
        half = math.acos(max(-1, min(1, float(ua @ ub)))) / 2; t = min(RAD / math.tan(half), 0.4 * np.hypot(*(a - c)), 0.4 * np.hypot(*(b - c))); r = t * math.tan(half)
        if t < 16: pts.append(tuple(c)); continue   # a shallow bend: the spline rounds it by itself
        o = c + (ua + ub) / np.hypot(*(ua + ub)) * r / math.sin(half); p0, p1 = c + ua * t, c + ub * t
        for k in range(5):   # the arc, five points
            w = k / 4; v0, v1 = p0 - o, p1 - o; ang = math.acos(max(-1, min(1, float(v0 @ v1) / r / r)))
            pts.append(tuple(o + (math.sin((1 - w) * ang) * v0 + math.sin(w * ang) * v1) / math.sin(ang)))
    pts.append(tuple(C[-1]))
    out = [pts[0]]   # helper points on the long legs, close to each bend, so the spline does not swing out
    for p, q in zip(pts, pts[1:]):
        p, q = np.array(p), np.array(q); L = np.hypot(*(q - p)); u = (q - p) / L
        if L > 42:
            s = [15, 45]; s = [x for x in s if x < L / 2 - 5]; mid = list(np.linspace(s[-1], L - s[-1], max(2, int(round((L - 2 * s[-1]) / 90)) + 1)))[1:-1]
            out += [tuple(p + u * x) for x in s + mid + [L - x for x in reversed(s)]]
        out.append(tuple(q))
    return out
D = np.load(sys.argv[1]); res = []
for C in LEGS:
    P = build(C); c = catmull([(x / PW, y / PH) for x, y in P], 12); px = np.c_[c[:, 0] * PW / MAP_W, c[:, 1] * PH / MAP_H]
    k = (px[:, 1] > 135) & ~((px[:, 0] < 675) & (px[:, 1] > 600)) & ~((px[:, 0] > 640) & (px[:, 1] > 262) & (px[:, 1] < 340))
    v = np.array([D[int(round(y)), int(round(x))] for x, y in px[k]]); print(len(P), 'points;', round(float(np.sum(np.hypot(*np.diff(px, axis=0).T)))), 'painting px; distance in from the road edge: min', round(float(v.min()), 1), 'mean', round(float(v.mean()), 1))
    res.append([[round(x / PW, 4), round(y / PH, 4)] for x, y in P])
json.dump(res, open('fit_paths.json', 'w'), indent=0)
