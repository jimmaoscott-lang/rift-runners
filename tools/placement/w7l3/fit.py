"""W7-L3 trace step 1 (Dec 23, 2026): the three Gilded Crypt roads from corners measured on the painting (centre lines of
the pale stone road, midway between its ink edges, 28 px apart). West road: door y 235.5, x 224, y 125, x 448, y 345, x 280,
y 470, first join at x 616. North road: x 672, y 250.5, x 840, y 360.5, x 616. East road: door y 235, x 1176, y 125, x 980,
y 360.5, x 1120, y 470, x 896, second join. Last road: y 580, x 1092, y 690, lighthouse. No road crosses another. The rifts
are the swirls in the three doors. Writes fit_paths.json [west road, north road, east road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
DOOR_W, DOOR_N, DOOR_E, CAMP = (42, 235.5), (672, 62), (1358, 235), (843, 690)
LAST = [(1092, 580), (1092, 690), CAMP]
WEST = [DOOR_W, (224, 235.5), (224, 125), (448, 125), (448, 345), (280, 345), (280, 470), (616, 470), (616, 580)] + LAST
NORTH = [DOOR_N, (672, 250.5), (840, 250.5), (840, 360.5), (616, 360.5), (616, 580)] + LAST
EAST = [DOOR_E, (1176, 235), (1176, 125), (980, 125), (980, 360.5), (1120, 360.5), (1120, 470), (896, 470), (896, 580)] + LAST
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
for name, R, col in (('west', WEST, (255, 40, 40)), ('north', NORTH, (40, 90, 255)), ('east', EAST, (20, 160, 40))):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=col, width=2)
img.save('overlay.png'); json.dump(out, open('fit_paths.json', 'w'), indent=0)
