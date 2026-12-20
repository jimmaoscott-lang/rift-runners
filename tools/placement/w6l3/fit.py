"""W6-L3 trace step 1 (Dec 20, 2026): the two Cloud Deck roads from corners measured on the painting (centre lines of
the pale plank road between its dark edge lines, measured with brightness profiles: road A first run y 120 to 147, up
leg x 321 to 350, north run y 64 to 91, down run x 925 to 952; road B first run y 300 to 326, down run x 365 to 392,
bottom run y 582 to 608, up leg x 715 to 741; shared run y 527 to 553, east down x 1219 to 1245, bottom run y 692 to
718). Road A: west rift, east, north, east along the top, south to the join. Road B: west rift, east, south, east, north,
east to the join. Then one road east, south and west to the beacon (the Rift Anchor), where the painted road ends.
Corner points as w6l2/fit.py. Writes fit_paths.json [road A, road B] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT_A, RIFT_B, CAMP = (45, 133.5), (45, 313), (958, 705)
TRUNK = [(938.5, 540), (1232, 540), (1232, 705), CAMP]
A = [RIFT_A, (335.5, 133.5), (335.5, 77.5), (938.5, 77.5)] + TRUNK
B = [RIFT_B, (378.5, 313), (378.5, 595), (728, 595), (728, 540)] + TRUNK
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
