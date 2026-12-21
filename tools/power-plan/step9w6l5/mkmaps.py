#!/usr/bin/env python3
"""mkmaps.py OUT: Overlord Spire sketches. The spire stands at the top middle; the rift opens at its gate and one road
comes down the spire's terraces as switchbacks (rows that run west and east in turn) to the Rift Anchor at the foot.
Open sky on both sides of the spire at the top. Varies: rows, row gap, side margins, first turn, Anchor end."""
import json, sys, itertools
out = []
import os
R = [int(x) for x in os.environ.get("R", "3,4").split(",")]; G = [float(x) for x in os.environ.get("G", "0.17,0.2,0.23").split(",")]; M = [float(x) for x in os.environ.get("M", "0.08,0.14,0.2").split(",")]
for rows, gap, ml, first, top in itertools.product(R, G, M, ["w"], [0.2, 0.24]):
    y0 = top; ys = [round(y0 + i * gap, 3) for i in range(rows)]
    if ys[-1] > 0.9: continue
    xl, xr = ml, 1 - ml
    pts = [[0.5, 0.1], [0.5, ys[0]]]
    side = first
    for i, y in enumerate(ys):
        x = xl if side == 'w' else xr
        pts.append([x, y])
        if i < rows - 1: pts.append([x, ys[i + 1]])
        side = 'e' if side == 'w' else 'w'
    # end: the last row runs to the middle, then down to the Anchor at the foot
    pts[-1] = [0.5, ys[-1]] if rows % 2 == 0 else pts[-1]
    last = pts[-1]
    anchor = [0.5, min(0.93, ys[-1] + 0.1)]
    if last[0] != 0.5: pts.append([0.5 if False else last[0], anchor[1]]); pts.append([0.5, anchor[1]])
    else: pts.append(anchor)
    nb = [{"label": "open sky: west of the spire", "points": [[0, 0], [0.4, 0], [0.4, top - 0.06], [0, top - 0.06]]},
          {"label": "open sky: east of the spire", "points": [[0.6, 0], [1, 0], [1, top - 0.06], [0.6, top - 0.06]]},
          {"label": "the spire", "points": [[0.44, 0], [0.56, 0], [0.56, 0.08], [0.44, 0.08]]}]
    out.append({"name": f"rows {rows} gap {gap} margin {ml} first {first} top {top}", "pathUv": pts, "noBuildPolys": nb, "wardenUv": [anchor[0] + 0.07, min(0.95, anchor[1] + 0.03)]})
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
