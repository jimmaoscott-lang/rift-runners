"""W7-L2 trace step 1 (Dec 22, 2026): the two Rune Hall roads from corners measured on the painting (centre lines of the
pale stone road, midway between its ink edges, 29 px apart). West road: door y 267, x 280, y 203.5, x 811.5, y 345, x 1036,
y 468.5, join at x 811.5. North road: x 588, y 328, x 363, y 468.5. Last road: y 580, x 1091.5, y 689, lighthouse.
The two roads cross at (588, 203.5). The rifts are the swirls in the two doors. Corner points as w7l1/fit.py.
Writes fit_paths.json [west road, north road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
DOOR_W, DOOR_N, CAMP = (42, 267), (588, 62), (843, 689)
TAIL = [(811.5, 580), (1091.5, 580), (1091.5, 689), CAMP]
WEST = [DOOR_W, (280, 267), (280, 203.5), (811.5, 203.5), (811.5, 345), (1036, 345), (1036, 468.5), (811.5, 468.5)] + TAIL
NORTH = [DOOR_N, (588, 328), (363, 328), (363, 468.5), (811.5, 468.5)] + TAIL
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
for name, R, col in (('west', WEST, (255, 40, 40)), ('north', NORTH, (40, 90, 255))):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=col, width=2)
img.save('overlay.png'); json.dump(out, open('fit_paths.json', 'w'), indent=0)
