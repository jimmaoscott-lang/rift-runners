# mkmaps3.py OUT: F8 "early merge, long serpentine". Two rifts in the west wall, short feeders meet early,
# then one shared road snakes east around the wreck in vertical folds to the Anchor.
import json, sys, itertools
out = []
for mx, folds, top, bot, ax in itertools.product([0.16, 0.22], [3, 4], [0.12, 0.18], [0.70, 0.78], [0.88, 0.92]):
    A = [[0.04, 0.24], [0.10, 0.32]]; B = [[0.04, 0.72], [0.10, 0.62]]
    M = [mx, 0.46]
    xs = [mx + (ax - mx) * (i + 1) / (folds + 1) for i in range(folds)]
    S = []
    for i, x in enumerate(xs):
        y1, y2 = (top, bot) if i % 2 == 0 else (bot, top)
        S += [[round(x - 0.025, 3), y1], [round(x + 0.025, 3), y1]] if False else [[round(x, 3), y1], [round(x, 3), y2]] if False else []
        S += [[round(x - 0.03, 3), y1], [round(x + 0.03, 3), y1]] if False else []
        S.append([round(x, 3), y1])
    end = [ax, 0.80 if folds % 2 == 1 else 0.20]
    # connect fold tops/bottoms: each fold is an up-or-down run at x, joined by short horizontals
    P = []
    for i, x in enumerate(xs):
        ya, yb = (top, bot) if i % 2 == 0 else (bot, top)
        P += [[round(x - 0.03, 3), ya], [round(x + 0.03, 3), ya]] if False else []
        P += [[round(x, 3), ya], [round(x + 0.0, 3), yb]] if False else []
    # simple version: zigzag through fold extremes
    Z = []
    for i, x in enumerate(xs):
        ya = top if i % 2 == 0 else bot
        Z.append([round(x, 3), ya])
    t = Z + [[ax, 0.62]]
    out.append({"name": f"F8_m{mx}_f{folds}_t{top}_b{bot}_a{ax}", "pathUv": A + [M] + t, "extraPathsUv": [B + [M] + t], "wardenUv": [min(0.95, ax + 0.04), 0.70]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
