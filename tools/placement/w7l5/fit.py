"""W7-L5 trace step 1 (Dec 24, 2026): the Keeper Throne road from corners measured on the painting (centre lines of the pale
stone road, midway between its ink edges, about 40 px apart). Door x 700 (the purple carpet down the steps), y 190, x 364,
y 360 (the long stretch), x 1037, y 533, x 783, y 687, the camp lamp at x 950. Writes fit_paths.json [road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
ROAD = [(700, 50), (700, 190), (364, 190), (364, 360), (1037, 360), (1037, 533), (783, 533), (783, 687), (950, 687)]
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
pts = build(ROAD); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
print(len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=(255, 40, 40), width=2)
img.save(os.environ.get('OVERLAY', 'overlay.png')); json.dump(out, open('fit_paths.json', 'w'), indent=0)
