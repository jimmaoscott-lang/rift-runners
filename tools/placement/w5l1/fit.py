"""W5-L1 trace step 2 (Dec 15, 2026): fit each road to the painted road's centre line.
Free points are the road's corners (from the brief's sketch, map.json). Each corner becomes two points HELP world px
back along its legs (no point on the corner itself), so the game's Catmull-Rom curve turns tightly with no loop or backtrack.
Rift A, the road entry just out of each rift, and the Anchor are fixed. Writes fit_paths.json (uv, as pathUv / extraPathsUv)."""
import json, sys, numpy as np
from scipy import ndimage as ndi
from skimage.morphology import skeletonize
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
road = np.load('road_px.npy'); H, W = road.shape
m = json.load(open('../../power-plan/step9w5l1/map.json'))
sketch = [m['pathUv']] + m['extraPathsUv']
ENTRY = [(0.085, 0.240), (0.915, 0.240)]   # where the painted road leaves each rift's cleft
sk = skeletonize(road); yy, xx = np.mgrid[0:H, 0:W]; near = np.zeros_like(road)
for p in sketch:
    for x, y in catmull(p)[::2]: near |= np.hypot(xx - x * W / MAP_W, yy - y * H / MAP_H) < 45
sk &= near; dist = ndi.distance_transform_edt(~sk)
HELP = float(__import__('os').environ.get('HELP', 24))
def build(start, entry, C, end):
    pts = [start, entry]; full = [entry] + [tuple(c) for c in C] + [end]
    for i in range(1, len(full) - 1):
        c = np.array(full[i]) * [MAP_W, MAP_H]
        for nb, first in ((full[i - 1], True), (full[i + 1], False)):
            v = np.array(nb) * [MAP_W, MAP_H] - c; L = np.hypot(*v); h = c + v / L * min(HELP, 0.3 * L)
            if first: pts.append(tuple(h / [MAP_W, MAP_H]))
        v = np.array(full[i + 1]) * [MAP_W, MAP_H] - c; L = np.hypot(*v); pts.append(tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H]))
    pts.append(end); return pts
def cost(pts):
    c = catmull(pts, 12)
    x = np.clip(c[:, 0] * W / MAP_W, 0, W - 1).astype(int); y = np.clip(c[:, 1] * H / MAP_H, 0, H - 1).astype(int)
    d = dist[y, x]; k = int(len(c) * 0.06)   # skip the leg inside the rift's cleft (no painted road there)
    d = d[k:]; return float(np.mean(np.minimum(d, 25) ** 2)), d
out = []
for p, e in zip(sketch, ENTRY):
    C = np.array(p[1:-1], float); start, end = tuple(p[0]), tuple(p[-1])
    best, _ = cost(build(start, e, C, end))
    for step in (0.008, 0.004, 0.002, 0.001):
        imp = True
        while imp:
            imp = False
            for i in range(len(C)):
                for k in (0, 1):
                    for s in (-step, step):
                        Q = C.copy(); Q[i, k] += s; c, _ = cost(build(start, e, Q, end))
                        if c < best - 1e-6: best, C, imp = c, Q, True
    pts = build(start, e, C, end); c, d = cost(pts)
    print(len(pts), 'points; rms', round(c ** .5, 1), 'p95', round(float(np.percentile(d, 95)), 1), 'max', round(float(d.max()), 1), '(painting px)')
    print(' corners', [[round(a, 3), round(b, 3)] for a, b in C])
    out.append([[round(a, 4), round(b, 4)] for a, b in pts])
json.dump(out, open('fit_paths.json', 'w'), indent=0)
