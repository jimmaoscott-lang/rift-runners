# mkmaps5.py OUT: join, split around a shoal, join again; longer approach roads with a loop each.
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
out = []
pres = {
 'P1': lambda j1: [[0.04, 0.40], [0.10, 0.24], [0.20, 0.14], [0.30, 0.24], [0.24, 0.36], [0.32, 0.44], [0.42, j1 - 0.04]],
 'P2': lambda j1: [[0.04, 0.16], [0.16, 0.24], [0.10, 0.38], [0.20, 0.46], [0.30, 0.34], [0.36, 0.18], [0.44, j1 - 0.08]],
}
for pk, j1, sl, sw in itertools.product(['P1', 'P2'], [0.30, 0.40], [0.06, 0.12], [0.12, 0.16, 0.20]):
    pre = pres[pk](j1)
    shared = [[0.5, j1], [0.5, j1 + sl]]
    s0 = j1 + sl
    side = [[0.5 - sw, s0 + 0.08], [0.5 - sw, s0 + 0.24], [0.5 - sw / 2, s0 + 0.32]]
    j2 = [0.5, s0 + 0.34]
    end = [j2, [0.60, j2[1] + 0.04], [0.72, j2[1] + 0.0]]
    if j2[1] > 0.88: continue
    A = pre + shared + side + end
    B = [mirror(p) for p in pre] + shared + [mirror(p) for p in side] + end
    out.append({"name": f"{pk}_j{j1}_s{sl}_w{sw}", "pathUv": A, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [min(0.95, end[-1][0] + 0.07), min(0.92, end[-1][1] + 0.03)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
