# mkmaps4.py OUT: fine sweep near the best ridge shape (opposite wiggle, step 0.12): tail length and one bend.
import json, sys, itertools
out = []
for gap, wig, tail, x0, yc in itertools.product([0.12, 0.14, 0.16], [0.12, 0.14], ['S', 'S2', 'S3'], [0.62, 0.66, 0.70], [0.42, 0.46]):
    yA, yB = yc - gap / 2, yc + gap / 2; step = 0.12
    xs = [0.04]
    while xs[-1] + step < x0: xs.append(round(xs[-1] + step, 3))
    A, B = [], []
    for i, x in enumerate(xs):
        s = 0 if i == 0 else (1 if i % 2 else -1)
        A.append([x, round(yA - s * wig, 3)]); B.append([x, round(yB + s * wig, 3)])
    j = [round(xs[-1] + 0.08, 3), yc]
    t = {'S': [[j[0] + 0.06, yc + 0.16], [0.86, yc + 0.30]],
         'S2': [[j[0] + 0.04, yc + 0.12], [j[0] - 0.02, yc + 0.24], [0.86, yc + 0.34]],
         'S3': [[j[0] + 0.10, yc + 0.06], [0.88, yc + 0.30]]}[tail]
    if max(p[1] for p in A + B + t) > 0.93 or min(p[1] for p in A + B) < 0.06: continue
    A += [j] + t; B += [j] + t
    out.append({"name": f"R_g{gap}_w{wig}_{tail}_x{x0}_y{yc}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [min(0.95, t[-1][0] + 0.05), min(0.92, t[-1][1] + 0.05)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
