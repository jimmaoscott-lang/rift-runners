# mkmaps3.py OUT.json: tighter braids (two crossings on two bridges). Mirror images.
import json, math, sys, itertools
def ellipse(cx, cy, rpx, n=24):
    return [[round(cx + rpx / 1600 * math.cos(2 * math.pi * k / n), 4), round(cy + rpx / 900 * math.sin(2 * math.pi * k / n), 4)] for k in range(n)]
out = []
for a0, c1, gap, w, ob, pre, R in itertools.product([0.30, 0.46], [0.28, 0.34], [0.26, 0.32], [0.08, 0.11], [0.10, 0.16], ['fold', 'flat'], [60]):
    c2 = c1 + gap
    A = [[0.04, a0]]
    if pre == 'fold': A += [[0.12, 0.14], [0.22, 0.40]]
    else: A += [[0.16, 0.20]]
    A += [[0.5 - w, c1 - 0.09], [0.5 + w, c1 + 0.09], [0.5 + w + ob, c1 + 0.02], [0.5 + w + ob, c2 - 0.02], [0.5 + w, c2 - 0.09], [0.5 - w, c2 + 0.09], [0.34, 0.78], [0.44, 0.86], [0.5, 0.86]]
    A = [[round(u, 3), round(v, 3)] for u, v in A]
    B = [[round(1 - u, 3), v] for u, v in A]
    pools = [ellipse(0.5, c1, R), ellipse(0.5, c2, R)]
    out.append({'name': f'B_a{a0}_c{c1}_g{gap}_w{w}_ob{ob}_{pre}', 'pathUv': A, 'extraPathsUv': [B], 'noBuildPolys': [{'points': p} for p in pools], 'bridgePolys': [{'points': p} for p in pools], 'wardenUv': [0.5, 0.77]})
json.dump(out, open(sys.argv[1], 'w'))
print(len(out))
