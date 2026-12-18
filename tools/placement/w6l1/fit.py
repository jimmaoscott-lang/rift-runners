"""W6-L1 trace step 1 (Dec 18, 2026): the two Skyport Docks roads from corners measured on the painting
(centre lines of the pale plank road and the rope bridges, measured band by band with brightness profiles and checked
on 2x zoomed copies with a 20 px grid). Road A: west rift, east along the west dock, south, the long rope bridge
to the hub. Road B: east rift, west, south, the long rope bridge to the hub. Both then turn south at the hub, cross
the short bridge and zigzag across the south dock to the lighthouse (the Rift Anchor). Each corner becomes two
points HELP world px back along its legs (as w5l5/fit.py). Writes fit_paths.json [road A, road B] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
RIFT_A, RIFT_B, CAMP = (40, 76), (1355, 156), (695, 722)
TRUNK = [(700, 391), (700, 618), (896, 618), (896, 680), (505, 680), (505, 720), CAMP]
A = [RIFT_A, (210, 76), (210, 285), (568, 391)] + TRUNK
B = [RIFT_B, (1190, 156), (1190, 362), (832, 391)] + TRUNK
HELP = float(os.environ.get('HELP', 30))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for nb in (P[i - 1], P[i + 1]):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v); pts.append(tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H]))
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
