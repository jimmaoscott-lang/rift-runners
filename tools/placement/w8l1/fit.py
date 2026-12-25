"""W8-L1 trace step 1 (Dec 25, 2026): the two Rift Edge roads from corners measured on the painting (centre lines of the pale
dusty lanes, midway between their ink edges; the lanes are about 55 painting px apart with the violet crack between them).
Outside road: north rift x 340, y 204, x 815, y 408, x 1118, y 672, then the lamp. Inside road: west rift y 267, x 758,
y 468, x 1068, y 614, then the lamp. Both end at the lamp's round base. Writes fit_paths.json [outside, inside] and overlay.png."""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '..'); from geom import catmull, MAP_W, MAP_H
PW, PH = 1400, 782
CAMP = (737, 643)
OUT = [(340, 72), (340, 204), (815, 204), (815, 408), (1118, 408), (1118, 672), (860, 672), CAMP]
INN = [(45, 267), (758, 267), (758, 468), (1068, 468), (1068, 614), (830, 614), CAMP]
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
for name, R, col in (('outside', OUT, (255, 40, 40)), ('inside', INN, (20, 90, 255))):
    pts = build(R); c = catmull(pts, 12); out.append([[round(u, 4), round(v, 4)] for u, v in pts])
    print(name, len(pts), 'points;', round(float(np.sum(np.hypot(*np.diff(c, axis=0).T)))), 'world px')
    d.line([(x * PW / MAP_W * S, y * PH / MAP_H * S) for x, y in c], fill=col, width=2)
img.save(os.environ.get('OVERLAY', 'overlay.png')); json.dump(out, open('fit_paths.json', 'w'), indent=0)
