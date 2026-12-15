# mkmaps2.py OUT.json: shorter crossing sketches. Family X1: one crossing (bridge) in the middle. Family X2 (braid):
# the roads cross twice, on two bridges, and each reaches the Anchor from its own side. Mirror images (fair roads).
import json, math, sys, itertools
def ellipse(cx, cy, rpx, n=24):
    return [[round(cx + rpx / 1600 * math.cos(2 * math.pi * k / n), 4), round(cy + rpx / 900 * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
out = []
# X1: one crossing
for a0, cy, w, low, R in itertools.product([0.20, 0.34], [0.40, 0.46], [0.12, 0.18], [0.66, 0.74], [70, 100]):
    A = [[0.04, a0], [0.15, 0.14 if a0 > 0.3 else 0.36], [0.26, 0.14 if a0 <= 0.3 else 0.36] if True else None,
         [0.5 - w, cy - 0.16], [0.5 + w, cy + 0.16], [0.80, low - 0.10], [0.86, low + 0.08], [0.66, low + 0.10], [0.53, 0.84], [0.5, 0.84]]
    B = [[round(1 - u, 3), v] for u, v in A]
    pool = ellipse(0.5, cy, R)
    out.append({'name': f'X1_a{a0}_cy{cy}_w{w}_low{low}_R{R}', 'pathUv': A, 'extraPathsUv': [B], 'noBuildPolys': [{'points': pool}], 'bridgePolys': [{'points': pool}], 'wardenUv': [0.5, 0.76]})
# X2: braid, crossings at (0.5, c1) and (0.5, c2)
for a0, c1, c2, w, R in itertools.product([0.20, 0.34], [0.26, 0.32], [0.58, 0.64], [0.14, 0.22], [60, 90]):
    A = [[0.04, a0], [0.16, 0.16 if a0 > 0.3 else 0.40], [0.5 - w * 0.8, c1 - 0.10], [0.5 + w * 0.8, c1 + 0.10], [0.5 + w + 0.12, (c1 + c2) / 2],
         [0.5 + w * 0.8, c2 - 0.10], [0.5 - w * 0.8, c2 + 0.10], [0.30, 0.82], [0.44, 0.84], [0.5, 0.84]]
    B = [[round(1 - u, 3), v] for u, v in A]
    pools = [ellipse(0.5, c1, R), ellipse(0.5, c2, R)]
    out.append({'name': f'X2_a{a0}_c{c1}-{c2}_w{w}_R{R}', 'pathUv': A, 'extraPathsUv': [B], 'noBuildPolys': [{'points': p} for p in pools], 'bridgePolys': [{'points': p} for p in pools], 'wardenUv': [0.5, 0.76]})
json.dump(out, open(sys.argv[1], 'w'))
print(len(out))
