"""Builds each map's open-ground mask from areas.json and the painting, and writes it as TypeScript rows.
Usage: python3 -I compile.py LEVELS.json OUT.ts id [id ...]
Each map is 90 rows of 10 px cells; a row lists [from, to) column spans where a tower base may sit."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom as G
L = G.load_levels(sys.argv[1]); A = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'areas.json')))
def spans(row):
    out = []; i = 0
    while i < len(row):
        if row[i]:
            j = i
            while j < len(row) and row[j]: j += 1
            out += [i, j]; i = j
        else: i += 1
    return out
lines = []
for id_ in sys.argv[3:]:
    lv = L[id_]; g = G.clean_mask(G.ground_mask(lv, A[id_], G.map_image(lv)))
    lines.append(f"  '{id_}': [")
    for r in g: lines.append("    [" + ", ".join(map(str, spans(r))) + "],")
    lines.append("  ],")
    np.save(os.path.join(os.path.dirname(sys.argv[2]) or '.', f"mask_{id_}.npy"), g)
    pads = G.painted_pads(A[id_])
    if pads: print(f"  pads {id_}:", json.dumps(pads))
open(sys.argv[2], 'w').write("\n".join(lines) + "\n")
print(len(lines), 'lines')
