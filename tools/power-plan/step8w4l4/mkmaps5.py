# mkmaps5.py OUT: fine sweep near F9_m0.14_d0.15_t0.22_b0.66_n3 that uses the whole width:
# longer feeders (merge mx), fold spacing d, fold width w, and a tail east past the wreck to the Anchor.
import json, sys, itertools
out = []
for mx, d, w, top, bot, tail in itertools.product([0.18, 0.24], [0.15, 0.17], [0.5, 0.7], [0.20, 0.24], [0.64, 0.68], ['flat', 'down', 'up']):
    A = [[0.04, 0.24], [0.10, 0.30], [mx - 0.04, 0.40]]; B = [[0.04, 0.70], [0.10, 0.62], [mx - 0.04, 0.52]]
    M = [mx, 0.46]
    P = []; x = mx + d * 0.7
    for i in range(3):
        ya = top if i % 2 == 0 else bot
        P += [[round(x, 3), ya], [round(x + d * w, 3), ya]]
        x += d
    lx = P[-1][0]
    t = {'flat': [[round(lx + 0.10, 3), 0.42], [0.90, 0.50]], 'down': [[round(lx + 0.08, 3), 0.40], [0.88, 0.70]], 'up': [[round(lx + 0.10, 3), 0.30], [0.90, 0.40]]}[tail]
    if t[0][0] > 0.90: continue
    path = P + t
    out.append({"name": f"F9b_m{mx}_d{d}_w{w}_t{top}_b{bot}_{tail}", "pathUv": A + [M] + path, "extraPathsUv": [B + [M] + path], "wardenUv": [min(0.95, t[-1][0] + 0.04), min(0.92, t[-1][1] + 0.06)]})
json.dump(out, open(sys.argv[1], 'w')); print(len(out))
