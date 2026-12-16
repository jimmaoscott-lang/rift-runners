"""W5-L3 trace step 1 (Dec 16, 2026): the two Obsidian Hall roads from corners measured by hand on the painting
(zoomed 2x with a 20 px grid). Road A (west rift) and road B (east rift) each climb a purple ramp or run a purple
stretch from the rift, loop through their gallery and meet at the join; from there both follow the same nave to the throne.
Each corner becomes two points HELP world px back along its legs (as w5l2/fit.py), so the curve turns tightly with no loop.
Writes fit_paths.json [road A, road B] and road_px.png (pale stone near the hand road, for looking only)."""
import json, sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
NAVE = [(702, 266), (702, 346), (488, 346), (488, 501), (912, 501), (912, 615), (712, 617)]
A = [(58, 224), (100, 206), (254, 160), (254, 79), (477, 79), (477, 266)] + NAVE
B = [(1350, 173), (1318, 175), (1152, 175), (1152, 80), (923, 80), (923, 266)] + NAVE
img = Image.open(sys.argv[1]).convert('RGB').filter(ImageFilter.GaussianBlur(1.5))
a = np.asarray(img).astype(float); mx = a.max(2); mn = a.min(2); sat = (mx - mn) / (mx + 1)
hand = np.zeros((PH, PW), bool)
for C in (A, B):
    for (x0, y0), (x1, y1) in zip(C, C[1:]):
        for t in np.linspace(0, 1, 300): hand[int(y0 + t * (y1 - y0)), int(x0 + t * (x1 - x0))] = True
near = ndi.distance_transform_edt(~hand) < 34
pale = ((mx > 150) & (sat < 0.16)) | ((a[..., 0] > 150) & (a[..., 2] > 170) & (a[..., 1] < 160))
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
    k = int(len(c) * 0.03); d = inside[y, x][k:-k]
    print('road', name, len(pts), 'points; mean depth inside the painted road', round(float(np.mean(np.minimum(d, 22))), 1),
          'px; samples off the road', int((d == 0).sum()), 'of', len(d))
    out.append([[round(u, 4), round(v, 4)] for u, v in pts])
json.dump(out, open('fit_paths.json', 'w'), indent=0)
