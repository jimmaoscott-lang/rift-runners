# mkmaps4.py OUT: F9 "early merge, U-fold serpentine". Two rifts in the west wall, feeders meet early (M),
# then one shared road folds up and down in flat-bottomed U turns (spacing d) east to the Anchor.
import json, sys, itertools
out = []
for mx, d, top, bot, n in itertools.product([0.14, 0.20], [0.12, 0.15, 0.18], [0.16, 0.22], [0.66, 0.74], [3, 4, 5]):
    A = [[0.04, 0.26], [0.09, 0.36]]; B = [[0.04, 0.70], [0.09, 0.58]]
    M = [mx, 0.46]
    P = []; x = mx + d * 0.7
    for i in range(n):
        ya, yb = (top, bot) if i % 2 == 0 else (bot, top)
        P += [[round(x, 3), ya], [round(x + d * 0.5, 3), ya]]
        x += d
    last = P[-1]
    ax = round(x + 0.02, 3)
    if ax > 0.93: continue
    end = [ax, round((top + bot) / 2 + 0.10, 3)]
    t = P + [end]
    out.append({"name": f"F9_m{mx}_d{d}_t{top}_b{bot}_n{n}", "pathUv": A + [M] + t, "extraPathsUv": [B + [M] + t], "wardenUv": [min(0.95, ax + 0.04), end[1] + 0.06]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
