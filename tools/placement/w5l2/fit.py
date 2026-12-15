"""W5-L2 trace step 2 (Dec 15, 2026): the Lava Steps road from corners measured by hand on the painting.
The painted road has diagonal stair flights between flat steps, so every flight has a corner at its top and its foot.
Each corner becomes two points HELP world px back along its legs (as w5l1/fit.py), so the game's Catmull-Rom curve
turns tightly with no loop. NUDGE=1 nudges each corner toward the pale stone; not used (the warm-lit stone and the stairs drop out of the
mask, so it pulled corners off centre). The hand corners were checked by eye on zoomed overlays. Writes fit_paths.json (uv, pathUv)."""
import json, sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
# corners in painting px: rift, ramp foot, ramp top, then each flight's top and foot, the east turn, the arch door
C0 = [(62, 238), (100, 212), (255, 136), (322, 132), (362, 192), (597, 192), (635, 257), (878, 257), (914, 327),
      (1179, 327), (1179, 457), (1068, 457), (1055, 524), (935, 524), (922, 584), (820, 584), (812, 664), (705, 666)]
img = Image.open(sys.argv[1]).convert('RGB').filter(ImageFilter.GaussianBlur(1.5))
a = np.asarray(img).astype(float); mx = a.max(2); mn = a.min(2); sat = (mx - mn) / (mx + 1)
yy, xx = np.mgrid[0:PH, 0:PW]
hand = np.zeros((PH, PW), bool)
for (x0, y0), (x1, y1) in zip(C0, C0[1:]):
    for t in np.linspace(0, 1, 200): hand[int(y0 + t * (y1 - y0)), int(x0 + t * (x1 - x0))] = True
near = ndi.distance_transform_edt(~hand) < 34
pale = ((mx > 150) & (sat < 0.16)) | ((a[..., 0] > 150) & (a[..., 2] > 170) & (a[..., 1] < 160))   # stone, or the purple ramp
road = ndi.binary_closing(pale & near, iterations=4) & near
np.save('road_px.npy', road); Image.fromarray((road * 255).astype(np.uint8)).save('road_px.png')
# centre of the road: distance to its own edge, peaks on the centre line
inside = ndi.distance_transform_edt(road)
HELP = float(os.environ.get('HELP', 24))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for nb in (P[i - 1], P[i + 1]):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v); pts.append(tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H]))
    pts.append(tuple(P[-1])); return pts
def cost(C):
    c = catmull(build(C), 12); x = np.clip(c[:, 0] * PW / MAP_W, 0, PW - 1).astype(int); y = np.clip(c[:, 1] * PH / MAP_H, 0, PH - 1).astype(int)
    k = int(len(c) * 0.03); d = inside[y, x][k:-k]   # skip the rift mouth and the arch
    return -float(np.mean(np.minimum(d, 22))), d
C = [list(c) for c in C0]; best, _ = cost(C)
for step in ((4, 2, 1) if os.environ.get('NUDGE') else ()):
    imp = True
    while imp:
        imp = False
        for i in range(2, len(C) - 1):
            for k in (0, 1):
                for s in (-step, step):
                    Q = [c[:] for c in C]; Q[i][k] += s
                    if abs(Q[i][k] - C0[i][k]) > 12: continue
                    cc, _ = cost(Q)
                    if cc < best - 1e-6: best, C, imp = cc, Q, True
_, d = cost(C); pts = build(C)
print(len(pts), 'points; mean depth inside the painted road', round(-best, 1), 'px; samples off the road', int((d == 0).sum()), 'of', len(d))
print('corners', C)
json.dump([[[round(u, 4), round(v, 4)] for u, v in pts]], open('fit_paths.json', 'w'), indent=0)
