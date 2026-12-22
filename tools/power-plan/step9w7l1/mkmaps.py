#!/usr/bin/env python3
"""mkmaps.py OUT: Vault Gate sketches. The great gate (the one rift) stands at the top middle. One road comes down the
gate stair, then splits in two round a sunken court (a flooded floor, no tower of any kind). The west and east roads
join again below the court, and one road runs on to the Rift Anchor. Varies: where the road splits (Y1), how wide the
court is (XW), where the roads join (Y2), the tail (T: 'L' one bend, 'Z' two bends), court margin."""
import json, sys, itertools, os
F = lambda k, d: [float(x) for x in os.environ.get(k, d).split(',')]
out = []
for y1, xw, y2, tail, mg in itertools.product(F('Y1', '0.2,0.26'), F('XW', '0.2,0.26,0.32'), F('Y2', '0.56,0.62'), os.environ.get('T', 'L,Z').split(','), F('MG', '0.07')):
    gate = [0.5, 0.07]; split = [0.5, y1]; join = [0.5, y2]
    west = [gate, split, [xw, y1], [xw, y2], join]
    east = [gate, split, [1 - xw, y1], [1 - xw, y2], join]
    if tail == 'L': t = [[0.5, y2 + 0.14], [0.74, y2 + 0.14], [0.74, 0.9], [0.56, 0.9]]
    else: t = [[0.5, y2 + 0.12], [0.76, y2 + 0.12], [0.76, min(0.9, y2 + 0.26)], [0.5, min(0.9, y2 + 0.26)]]
    nb = [{"label": "sunken floor: the court", "points": [[xw + mg, y1 + mg * 1.78], [1 - xw - mg, y1 + mg * 1.78], [1 - xw - mg, y2 - mg * 1.78], [xw + mg, y2 - mg * 1.78]]},
          {"label": "the gate wall: west", "points": [[0, 0], [0.42, 0], [0.42, 0.09], [0, 0.09]]},
          {"label": "the gate wall: east", "points": [[0.58, 0], [1, 0], [1, 0.09], [0.58, 0.09]]},
          {"label": "sunken floor: under the Rift Locks bar", "points": [[0, 0.8], [0.34, 0.8], [0.34, 1], [0, 1]]}]
    out.append({"name": f"split {y1} court {xw} join {y2} tail {tail} margin {mg}", "pathUv": west + t, "extraPathsUv": [east + t], "noBuildPolys": nb, "wardenUv": [t[-1][0] - 0.08, min(0.95, t[-1][1] + 0.04)]})
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(len(out))
