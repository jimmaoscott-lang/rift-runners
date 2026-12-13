"""Checks every Lab tower spot (spots JSON from s189.test.mts, OUT=) against the Python copy of the rule.
Usage: python3 -I spot_check.py LEVELS.json SPOTS.json MASKDIR"""
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geom as G
L = G.load_levels(sys.argv[1]); S = json.load(open(sys.argv[2])); A = json.load(open(os.path.join(HERE, 'areas.json')))
bad = n = 0
for id_, pts in S.items():
    src = id_  # S-200: Barnacle Wreck has its own ground (was Siren Reef's stand-in)
    g = np.load(os.path.join(sys.argv[3], f'mask_{src}.npy')).astype(bool)
    p = np.array(pts, float); c = G.mask_rule(L[id_], p[:, 0], p[:, 1], g, G.painted_pads(A.get(src)))
    bad += int((c != 0).sum()); n += len(p)
    if (c != 0).any(): print(id_, c[c != 0], p[c != 0])
print('python rejects', bad, 'of', n); sys.exit(1 if bad else 0)
