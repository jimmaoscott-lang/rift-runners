"""W5-L4 trace step 1 (Dec 17, 2026): the two Charger Ridge roads from corners measured on the painting
(zoomed 2x with a 20 px grid, and the road's pale stone measured column by column for the long diagonal).
Road A (west rift) runs down from the rift, east along the top bend, down, back west, down the west side, then a long
diagonal into the flare. Road B is its mirror (the painting is mirrored about x = 700 within 2 px).
Each corner becomes two points HELP world px back along its legs (as w5l3/fit.py). Writes fit_paths.json [A, B]."""
import json, sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
CAMP = (700, 704)
A = [(355, 66), (355, 215), (546, 215), (546, 403), (378, 403), (378, 544), (622, 681), CAMP]
B = [(PW - x, y) for x, y in A[:-1]] + [CAMP]
img = Image.open(sys.argv[1]).convert('RGB').filter(ImageFilter.GaussianBlur(2))
a = np.asarray(img).astype(float); mx = a.max(2); mn = a.min(2); sat = (mx - mn) / (mx + 1)
hand = np.zeros((PH, PW), bool)
for C in (A, B):
    for (x0, y0), (x1, y1) in zip(C, C[1:]):
        for t in np.linspace(0, 1, 400): hand[int(y0 + t * (y1 - y0)), int(x0 + t * (x1 - x0))] = True
near = ndi.distance_transform_edt(~hand) < 34
pale = (mx > 120) & (sat < 0.25) | ((a[..., 0] > 140) & (a[..., 2] > 170) & (a[..., 1] < 170))
road = ndi.binary_closing(pale & near, iterations=4) & near
Image.fromarray((road * 255).astype(np.uint8)).save('road_px.png')
inside = ndi.distance_transform_edt(road)
HELP = float(os.environ.get('HELP', 24))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for nb in (P[i - 1], P[i + 1]):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v); pts.append(tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H]))
    pts.append(tuple(P[-1])); return pts
out = []
for name, C in (('A', A), ('B', B)):
    pts = build(C); c = catmull(pts, 12)
    x = np.clip(c[:, 0] * PW / MAP_W, 0, PW - 1).astype(int); y = np.clip(c[:, 1] * PH / MAP_H, 0, PH - 1).astype(int)
    k = int(len(c) * 0.06); d = inside[y, x][k:-k]
    L = float(np.sum(np.hypot(*np.diff(c, axis=0).T)))
    print('road', name, len(pts), 'points;', round(L), 'world px; mean depth inside the painted road', round(float(np.mean(np.minimum(d, 22))), 1),
          'px; samples off the road', int((d == 0).sum()), 'of', len(d))
    out.append([[round(u, 4), round(v, 4)] for u, v in pts])
json.dump(out, open('fit_paths.json', 'w'), indent=0)
