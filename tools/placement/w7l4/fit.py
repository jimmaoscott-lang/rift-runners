"""W7-L4 trace step 1 (Dec 24, 2026): the two Shifting Sands roads from corners measured on the painting (centre lines of the
pale stone road, midway between its ink edges, 38 px apart). Shared road: door x 280, y 235, x 560, y 126, x 868, fork at
y 361. West road: x 588, y 580.5, x 700.5, y 689, the camp lamp at x 870. East road: x 1176, y 689, the lamp. The rift is the
swirl in the one door. Writes fit_paths.json [west road, east road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
DOOR, FORK, CAMP = (280, 60), (868, 361), (870, 689)
SHARED = [DOOR, (280, 235), (560, 235), (560, 126), (868, 126), FORK]
WEST = SHARED + [(588, 361), (588, 580.5), (700.5, 580.5), (700.5, 689), CAMP]
EAST = SHARED + [(1176, 361), (1176, 689), CAMP]
HELP = float(os.environ.get('HELP', 30))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for j, nb in enumerate((P[i - 1], P[i + 1])):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v)
            near = tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H])
            far = tuple((c + v / L * 4 * HELP) / [MAP_W, MAP_H]) if L > 10 * HELP else None
            pts += ([far, near] if j == 0 else [near, far]) if far else [near]
    pts.append(tuple(P[-1])); return pts
img = Image.open(sys.argv[1]).convert('RGB'); d = ImageDraw.Draw(img); out = []
for name, R, col in (('west', WEST, (255, 40, 40)), ('east', EAST, (20, 90, 255))):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=col, width=2)
img.save(os.environ.get('OVERLAY', 'overlay.png')); json.dump(out, open('fit_paths.json', 'w'), indent=0)
