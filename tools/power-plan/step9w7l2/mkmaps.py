#!/usr/bin/env python3
"""mkmaps.py OUT: Rune Hall sketches (the crossing family). Two doors: the west door in the west wall (road 0) and the
north door in the north wall (road 1). The west road runs east along the hall; the north road comes down, turns, and
walks straight across the west road at the crossing. Each road then goes its own way round a block of floor and they
join for a short last run to the Rift Anchor. Varies: the row of the west road (YA), where it turns south (XA), the
column of the crossing (XB2), the north door's column (XB1), the join row (YJ), the join column (XM), tail shape (T)."""
import json, sys, itertools, os
F = lambda k, d: [float(x) for x in os.environ.get(k, d).split(',')]
out = []
for ya, xa, xb1, xb2, yj, xm, tail in itertools.product(F('YA', '0.36,0.42'), F('XA', '0.80,0.86'), F('XB1', '0.24,0.30'), F('XB2', '0.50,0.58'), F('YJ', '0.66,0.72'), F('XM', '0.56,0.64'), os.environ.get('T', 'S,L').split(',')):
    y1 = float(os.environ.get('Y1', 0.22)); xb3 = float(os.environ.get('XB3', 0.38)); y2 = ya + float(os.environ.get('DY2', 0.14))
    west = [[0.03, ya], [xa, ya], [xa, yj], [xm, yj]]
    north = [[xb1, 0.07], [xb1, y1], [xb2, y1], [xb2, y2], [xb3, y2], [xb3, yj], [xm, yj]]
    if tail == 'S': t = [[xm, 0.88]]
    else: t = [[xm, yj + 0.10], [xm + 0.16, yj + 0.10], [xm + 0.16, 0.90], [xm, 0.90]] if xm + 0.16 < xa - 0.04 else [[xm, 0.88]]
    nb = [{"label": "the north wall", "points": [[0, 0], [xb1 - 0.07, 0], [xb1 - 0.07, 0.08], [0, 0.08]]},
          {"label": "the north wall", "points": [[xb1 + 0.07, 0], [1, 0], [1, 0.08], [xb1 + 0.07, 0.08]]},
          {"label": "fallen floor under the Rift Locks bar", "points": [[0, 0.8], [0.34, 0.8], [0.34, 1], [0, 1]]}]
    out.append({"name": f"ya {ya} xa {xa} xb1 {xb1} xb2 {xb2} yj {yj} xm {xm} tail {tail}", "pathUv": west + t, "extraPathsUv": [north + t], "noBuildPolys": nb, "wardenUv": [t[-1][0] - 0.08, min(0.95, t[-1][1] + 0.04)]})
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
