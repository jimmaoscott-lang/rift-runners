# mkmaps2.py OUT: F7 "the fish". Rift A in the north, rift B in the south. The roads cross once in an X over the wreck,
# swing wide (A along the south, B along the north), and meet again at a junction east, then a short tail to the Anchor.
import json, sys, itertools
out = []
for xc, xj, sw, pre, tail in itertools.product([0.36, 0.42], [0.70, 0.76], [0.30, 0.36], ['none', 'zig'], ['down', 'flat']):
    yc = 0.50
    if pre == 'none':
        A = [[xc - 0.10, 0.06], [xc - 0.06, 0.24]]
        B = [[xc - 0.02, 0.94], [xc - 0.06, 0.76]]
    else:
        A = [[0.06, 0.10], [0.16, 0.24], [xc - 0.14, 0.12], [xc - 0.08, 0.30]]
        B = [[0.40, 0.94], [0.34, 0.80], [xc - 0.14, 0.88], [xc - 0.08, 0.70]]
    X = [xc, yc]
    mid = (xc + xj) / 2
    A += [X, [xc + 0.06, yc + sw * 0.8], [mid, yc + sw], [xj - 0.06, yc + sw * 0.8]]
    B += [X, [xc + 0.06, yc - sw * 0.8], [mid, yc - sw], [xj - 0.06, yc - sw * 0.8]]
    J = [xj, yc]
    t = {'down': [[xj + 0.08, yc + 0.14], [0.90, yc + 0.26]], 'flat': [[xj + 0.10, yc], [0.90, yc + 0.10]]}[tail]
    A += [J] + t; B += [J] + t
    pts = A + B
    if max(p[1] for p in pts) > 0.95 or min(p[1] for p in pts) < 0.05: continue
    if any(p[0] < 0.28 and p[1] > 0.82 for p in pts): continue
    out.append({"name": f"F7_x{xc}_j{xj}_s{sw}_{pre}_{tail}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [min(0.95, t[-1][0] + 0.05), min(0.92, t[-1][1] + 0.05)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
