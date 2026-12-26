"""W8-L2 trace step 1 (Dec 26, 2026): the one Null Field road, which passes over itself, from corners measured on the painting
(centre lines of the pale dusty road, midway between its edges). Rift x 421 down to y 204, first slant to (899, 443), down to
y 534, south road back to x 418, up to y 441, second slant to (890, 204), right to x 1065, then down to the lamp's round base.
The two slants cross at (656, 322). Writes fit_paths.json [road] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
CAMP = (1148, 382)
ROAD = [(421, 70), (421, 204), (899, 443), (899, 534), (418, 534), (418, 441), (890, 204), (1065, 204), CAMP]
HELP = float(os.environ.get('HELP', 30))
def build(C):
    P = [np.array(c, float) / [PW, PH] for c in C]; pts = [tuple(P[0])]
    for i in range(1, len(P) - 1):
        c = P[i] * [MAP_W, MAP_H]
        for j, nb in enumerate((P[i - 1], P[i + 1])):
            v = nb * [MAP_W, MAP_H] - c; L = np.hypot(*v)
            if L < 3 * HELP: continue
            near = tuple((c + v / L * min(HELP, 0.3 * L)) / [MAP_W, MAP_H])
            far = tuple((c + v / L * 4 * HELP) / [MAP_W, MAP_H]) if L > 10 * HELP else None
            pts += ([far, near] if j == 0 else [near, far]) if far else [near]
        if all(np.hypot(*((nb - P[i]) * [MAP_W, MAP_H])) < 3 * HELP for nb in (P[i - 1], P[i + 1])): pts.append(tuple(P[i]))
    pts.append(tuple(P[-1])); out = [pts[0]]
    for a, b in zip(pts, pts[1:]):  # no gap over 300 px, or the curve overshoots where a long gap meets a short one
        n = int(np.hypot((b[0] - a[0]) * MAP_W, (b[1] - a[1]) * MAP_H) // 300)
        out += [(a[0] + (b[0] - a[0]) * k / (n + 1), a[1] + (b[1] - a[1]) * k / (n + 1)) for k in range(1, n + 1)] + [b]
    return out
img = Image.open(sys.argv[1]).convert('RGB'); S = 2; img = img.resize((PW * S, PH * S)); d = ImageDraw.Draw(img); out = []
for name, R, col in (('road', ROAD, (255, 40, 40)),):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W * S, y * PH / MAP_H * S) for x, y in c], fill=col, width=2)
img.save(os.environ.get('OVERLAY', 'overlay.png')); json.dump(out, open('fit_paths.json', 'w'), indent=0)
