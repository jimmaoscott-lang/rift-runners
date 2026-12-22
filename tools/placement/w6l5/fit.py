"""W6-L5 trace step 1 (Dec 22, 2026): the one Overlord Spire road from corners measured on the painting (centre lines
of the pale stone walkway, measured with colour runs across it, inked edges about 26 px apart): stub x 700 out of the
gate, run 1 y 154, west leg 1 x 421 to 418, run 2 y 281, east leg x 977 to 985, run 3 y 407, west leg 2 x 420 to 416,
run 4 y 534.5, which ends at the beacon's lamp (the painted road stops at x 680, behind the lamp). The legs lean out a
little because the painting has some depth. The Rift Anchor is where the road ends, at the lamp (700, 534.5).
Corner points as w6l3/fit.py. Writes fit_paths.json [road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT, CAMP = (700, 88), (700, 534.5)
ROAD = [RIFT, (700, 154), (421, 154), (418, 281), (977, 281), (985, 407), (420, 407), (416, 534.5), CAMP]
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
img = Image.open(sys.argv[1]).convert('RGB'); d = ImageDraw.Draw(img)
pts = build(ROAD); c = catmull(pts, 12)
print('road', len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=(255, 40, 40), width=2)
img.save('overlay.png')
json.dump([[[round(u, 4), round(v, 4)] for u, v in pts]], open('fit_paths.json', 'w'), indent=0)
