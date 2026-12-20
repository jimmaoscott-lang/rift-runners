"""W6-L4 trace step 1 (Dec 20, 2026): the two Storm Gantry roads from corners measured on the painting (centre lines
of the pale plank road, measured with colour runs across it: west leg x 447 to 474, east leg x 925 to 952, cross beam
y 201 to 229, foot run y 503 to 530, stem x 687 to 713, lower run y 598 to 624, east down x 1135 to 1161, bottom run
y 700 to 726, which ends at the storm rod's base at x 964). Road A: north-west rift, south, east along the cross beam,
south down the east leg, west to the foot. Road B: north-east rift, south, west along the beam, south down the west leg,
east to the foot. Then one road south, east, south and west to the storm rod (the Rift Anchor).
Corner points as w6l3/fit.py. Writes fit_paths.json [road A, road B] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT_A, RIFT_B, CAMP = (460.5, 42), (938.5, 42), (960, 713)
TRUNK = [(700, 516.5), (700, 611), (1148, 611), (1148, 713), CAMP]
A = [RIFT_A, (460.5, 215), (938.5, 215), (938.5, 516.5)] + TRUNK
B = [RIFT_B, (938.5, 215), (460.5, 215), (460.5, 516.5)] + TRUNK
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
out = []; img = Image.open(sys.argv[1]).convert('RGB'); d = ImageDraw.Draw(img)
for name, R, col in (('A', A, (255, 40, 40)), ('B', B, (40, 120, 255))):
    pts = build(R); c = catmull(pts, 12)
    L = float(np.sum(np.hypot(*np.diff(c, axis=0).T)))
    print('road', name, len(pts), 'points;', round(L), 'world px')
    d.line([(x * PW / MAP_W, y * PH / MAP_H) for x, y in c], fill=col, width=2)
    out.append([[round(u, 4), round(v, 4)] for u, v in pts])
img.save('overlay.png')
json.dump(out, open('fit_paths.json', 'w'), indent=0)
