# mkmaps2.py OUT: F2 two lanes, tuned: lanes closer, denser zigzags, wiggle in step or opposite, longer shared tail.
import json, sys, itertools
out = []
for gap, wig, phase, step, tail in itertools.product([0.14, 0.18, 0.22], [0.08, 0.12], ['same', 'opp'], [0.10, 0.12], ['S', 'L']):
    yc = 0.44
    yA, yB = yc - gap / 2, yc + gap / 2
    xs = [0.04]; 
    while xs[-1] + step < 0.70: xs.append(round(xs[-1] + step, 3))
    A, B = [], []
    for i, x in enumerate(xs):
        s = 0 if i == 0 else (1 if i % 2 else -1)
        A.append([x, round(yA + s * wig, 3)]); B.append([x, round(yB + (s if phase == 'same' else -s) * wig, 3)])
    j = [round(xs[-1] + 0.08, 3), yc]
    t = [[j[0] + 0.06, yc + 0.16], [0.86, yc + 0.30]] if tail == 'S' else [[j[0] + 0.10, yc + 0.08], [j[0] + 0.02, yc + 0.24], [0.86, yc + 0.36]]
    A += [j] + t; B += [j] + t
    out.append({"name": f"L_g{gap}_w{wig}_{phase}_s{step}_{tail}", "pathUv": A, "extraPathsUv": [B], "wardenUv": [0.93, min(0.92, t[-1][1] + 0.05)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
