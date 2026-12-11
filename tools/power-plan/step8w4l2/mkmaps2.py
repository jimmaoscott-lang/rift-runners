# mkmaps2.py OUT: mirrored roads with two pinches in the middle channel and a longer shared trunk.
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
out = []
trunks = {
  'T0': [[0.5, 0.74], [0.5, 0.86]],
  'T1': [[0.5, 0.64], [0.42, 0.74], [0.5, 0.84], [0.60, 0.80], [0.66, 0.88]],
  'T2': [[0.5, 0.60], [0.40, 0.70], [0.46, 0.84], [0.60, 0.84], [0.66, 0.74], [0.78, 0.78]],
}
for g, tk, top in itertools.product([0.44, 0.46, 0.47], ['T0', 'T1', 'T2'], ['hi', 'lo']):
    t = trunks[tk]; jy = t[0][1]
    if top == 'hi':
        a = [[0.04, 0.18], [0.14, 0.30], [0.26, 0.20], [g, 0.22], [g, 0.36], [0.30, 0.42], [0.18, 0.50], [0.30, jy - 0.02], [g, jy - 0.08]]
    else:
        a = [[0.04, 0.40], [0.10, 0.24], [0.24, 0.16], [g, 0.22], [g - 0.02, 0.36], [0.26, 0.40], [0.18, 0.52], [0.32, jy - 0.02]]
    B = [mirror(p) for p in a] + t
    out.append({"name": f"{top}_{tk}_g{g}", "pathUv": a + t, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [min(0.95, t[-1][0] + 0.07), min(0.92, t[-1][1] + 0.03)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
