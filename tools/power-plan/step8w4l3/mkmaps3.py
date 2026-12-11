# mkmaps3.py OUT: two lanes that pinch together (opposite wiggle) at the reef ridge, short or bent shared tail.
import json, sys, itertools
out = []
for gap, wig, step, tail, x0 in itertools.product([0.12, 0.16], [0.10, 0.12, 0.14], [0.12, 0.14], ['S', 'B', 'H'], [0.66, 0.72]):
    yc = 0.44; yA, yB = yc - gap / 2, yc + gap / 2
    xs = [0.04]
    while xs[-1] + step < x0: xs.append(round(xs[-1] + step, 3))
    A, B = [], []
    for i, x in enumerate(xs):
        s = 0 if i == 0 else (1 if i % 2 else -1)
        A.append([x, round(yA - s * wig, 3)]); B.append([x, round(yB + s * wig, 3)])
    j = [round(xs[-1] + 0.08, 3), yc]
    t = {'S': [[j[0] + 0.06, yc + 0.16], [0.86, yc + 0.30]],
         'B': [[j[0] + 0.08, yc + 0.10], [j[0] - 0.02, yc + 0.22], [j[0] + 0.06, yc + 0.34], [0.88, yc + 0.32]],
         'H': [[j[0] + 0.10, yc - 0.10], [0.92, yc + 0.06], [0.88, yc + 0.30]]}[tail]
    A += [j] + t; B += [j] + t
    out.append({"name": f"P_g{gap}_w{wig}_s{step}_{tail}_x{x0}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [min(0.95, t[-1][0] + 0.05), min(0.92, t[-1][1] + 0.05)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
