# mkmaps2.py: second round (m2.json). The best of m1 (a tight ring, tail 1) with a jog in the long north run and in the
# south run so no straight is too long, the north-east corner broken away (open sky) and open sky under the Locks bar.
import json, itertools
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for jog, wy0, sw, ne in itertools.product([0, 1, 2], [0.26, 0.30], [0, 1], [0, 1]):
    J = [0.67, 0.69]
    if jog == 0: a = [[0.03, 0.14], [0.67, 0.14], J]; b = [[0.03, 0.46], [0.27, 0.46], [0.27, 0.69], J]
    elif jog == 1: a = [[0.03, 0.17], [0.38, 0.17], [0.38, 0.10], [0.67, 0.10], J]; b = [[0.03, 0.46], [0.27, 0.46], [0.27, 0.76], [0.47, 0.76], [0.47, 0.69], J]
    else: a = [[0.03, 0.17], [0.24, 0.17], [0.24, 0.10], [0.67, 0.10], J]; b = [[0.03, 0.40], [0.27, 0.40], [0.27, 0.76], [0.52, 0.76], [0.52, 0.69], J]
    trunk = [J, [0.88, 0.69], [0.88, 0.90], [0.66, 0.90]]
    A = a + trunk[1:]; B = b + trunk[1:]
    sky = [rect(0.34, wy0, 0.60, 0.60, 'open sky: the well')]
    if ne: sky.append(rect(0.76, 0.0, 1.0, 0.36, 'open sky: the broken corner'))
    if sw: sky.append(rect(0.0, 0.80, 0.34, 1.0, 'open sky: the low corner'))
    cands.append({'name': f'Cloud Deck sketch 2: jog {jog}, well top {wy0}, low corner {sw}, broken corner {ne}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [0.58, 0.94], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open('m2.json', 'w')); print(len(cands), 'candidates')
