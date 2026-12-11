# mkmaps4.py OUT: the roads meet in the middle (join 1), run together, split around a shoal and meet again (join 2)
# before the Anchor. Road A takes the west side of the shoal, road B the east (mirror).
import json, sys, itertools
def mirror(p): return [round(1 - p[0], 3), p[1]]
out = []
for j1, sl, sw, tail in itertools.product([0.30, 0.36], [0.10, 0.16], [0.10, 0.14], ['short', 'hook']):
    pre = [[0.04, 0.22], [0.13, 0.12], [0.22, 0.24], [0.34, 0.14], [0.42, j1 - 0.06]]
    shared = [[0.5, j1], [0.5, j1 + sl]]
    s0 = j1 + sl
    side = [[0.5 - sw, s0 + 0.08], [0.5 - sw - 0.02, s0 + 0.22], [0.5 - sw / 2, s0 + 0.30]]
    j2 = [0.5, s0 + 0.32]
    end = [j2, [0.5, 0.90]] if tail == 'short' else [j2, [0.60, j2[1] + 0.04], [0.70, j2[1] - 0.02]]
    if end[-1][1] > 0.92 or j2[1] > 0.9: continue
    A = pre + shared + side + end
    B = [mirror(p) for p in pre] + shared + [mirror(p) for p in side] + end
    out.append({"name": f"j{j1}_s{sl}_w{sw}_{tail}", "pathUv": A, "extraPathsUv": [B], "noBuildPolys": [], "wardenUv": [min(0.95, end[-1][0] + 0.07), min(0.92, end[-1][1] + 0.02)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
