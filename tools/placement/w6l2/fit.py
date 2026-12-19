"""W6-L2 trace step 1 (Dec 19, 2026): the two Hangar Nine roads from corners measured on the painting (centre lines
between the dark edge lines of the pale plank road, measured with brightness profiles: road A top run y 87 to 132,
down run x 422 to 471; road B top run y 148 to 195, down run x 929 to 977; join row y 355 to 399; runway x 674 to 726;
loop top y 558 to 603, east x 956 to 1005, bottom y 683 to 727). Road A: west door, east along the north wall, south,
east to the runway head. Road B: east door, west, south, west to the runway head. Then one road south down the
runway, east, south and west to the radar post (the Rift Anchor). Each corner becomes two points HELP world px back
along its legs (as w6l1/fit.py), plus a guide point 4 HELP back on any leg longer than 10 HELP (without it road A
kinked 244 degrees at its first corner). Writes fit_paths.json [road A, road B] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT_A, RIFT_B, CAMP = (45, 110), (1355, 171), (750, 705)
TRUNK = [(700, 377), (700, 580), (980, 580), (980, 705), CAMP]
A = [RIFT_A, (447, 110), (447, 377)] + TRUNK
B = [RIFT_B, (953, 171), (953, 377)] + TRUNK
HELP = float(os.environ.get('HELP', 30))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for j, nb in enumerate((P[i - 1], P[i + 1])):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v)
            near = tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H])
            far = tuple((c + v / L * 4 * HELP) / [MAP_W, MAP_H]) if L > 10 * HELP else None
            # a long leg gets a guide point 4 HELP back, so the spline does not kink at the corner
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
