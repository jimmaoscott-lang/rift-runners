"""W7-L1 trace step 1 (Dec 22, 2026): the two Vault Gate roads from corners measured on the painting (centre lines of
the pale stone road, measured between its ink edges, 20 to 21 px apart): out of the gate at x 700.5, fork at y 201, west
road x 308.5, east road x 1092.5, join at y 470, south to y 565.5, east to x 1064, south to y 675, west to the lighthouse.
The rift is the middle of the purple swirl (701, 103). Corner points as w6l5/fit.py.
Writes fit_paths.json [west road, east road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT, CAMP = (701, 103), (701, 675)
TAIL = [(700.5, 565.5), (1064, 565.5), (1064, 675), CAMP]
WEST = [RIFT, (700.5, 201), (308.5, 201), (308.5, 471), (700.5, 471)] + TAIL
EAST = [RIFT, (700.5, 201), (1092.5, 202), (1092.5, 469.5), (700.5, 470)] + TAIL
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
for name, R, col in (('west', WEST, (255, 40, 40)), ('east', EAST, (40, 90, 255))):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=col, width=2)
img.save('overlay.png'); json.dump(out, open('fit_paths.json', 'w'), indent=0)
