# mkmaps.py OUT.json: W5-L1 Cinder Gate sketches. The crossing map: road A from the west rift and road B from the east
# rift (mirror images) cross once, on a stone bridge over a lava pool in the middle, then each reaches the Rift Anchor
# (bottom middle) from the other side. No shared road. Lava pool: no towers; bridge: no traps.
import json, math, sys, itertools
def ellipse(cx, cy, rpx, n=24):
    return [[round(cx + rpx / 1600 * math.cos(2 * math.pi * k / n), 4), round(cy + rpx / 900 * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
out = []
for a0, n1, cy, d, post, R, ay in itertools.product([0.24, 0.40], [2, 3], [0.42, 0.48], [0.07, 0.10], ['loop', 'zig'], [60, 95, 130], [0.86]):
    A = [[0.04, a0]]
    us = [0.10 + (0.36 - 0.10) * i / (n1 - 1) for i in range(n1)]
    for i, u in enumerate(us):
        A.append([round(u, 3), 0.14 if (i % 2 == (0 if a0 > 0.3 else 1)) else 0.36])
    A += [[round(0.5 - d * 0.9, 3), round(cy - d * 1.6, 3)], [round(0.5 + d * 0.9, 3), round(cy + d * 1.6, 3)]]
    if post == 'loop':
        A += [[0.70, 0.60], [0.86, 0.56], [0.88, 0.74], [0.70, 0.78], [0.58, 0.80]]
    else:
        A += [[0.68, 0.76], [0.76, 0.56], [0.84, 0.76], [0.90, 0.60], [0.80, 0.84], [0.60, 0.84]]
    A.append([0.5, ay])
    B = [[round(1 - u, 3), v] for u, v in A]
    pool = ellipse(0.5, cy, R)
    out.append({'name': f'X_a{a0}_n{n1}_cy{cy}_d{d}_{post}_R{R}', 'pathUv': A, 'extraPathsUv': [B], 'noBuildPolys': [{'points': pool, 'label': 'lava'}], 'bridgePolys': [{'points': pool}], 'wardenUv': [0.5, 0.78]})
json.dump(out, open(sys.argv[1], 'w'))
print(len(out))
