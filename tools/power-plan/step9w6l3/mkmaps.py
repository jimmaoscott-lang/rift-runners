# mkmaps.py: Cloud Deck sketch tries (m1.json). The top deck of the skyport, a ring of deck around one big open well
# (open sky, no tower of any kind). Rift A is on the north-west edge, rift B on the west edge. Road A runs along the north
# side of the well and down its east side; road B runs down the west side and along the south side. They meet at the
# south-east corner of the ring and one road runs on to the beacon (the Rift Anchor). No spot on the deck sees the whole
# ring, so where the Radar Tower's ring falls is the level's choice. No bridges.
# Variants: well size, how far the roads sit from the well, tail shape, a second small well in a corner.
import json, itertools, os
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for wx, wy, gap, tail, extra in itertools.product([0.10, 0.13, 0.16], [0.12, 0.16], [0.07, 0.10], [1, 2], [0, 1]):
    cx, cy = 0.47, 0.44
    x0, x1, y0, y1 = cx - wx, cx + wx, cy - wy, cy + wy          # the well
    rx0, rx1, ry0, ry1 = x0 - gap, x1 + gap, y0 - gap * 1.6, y1 + gap * 1.6   # the road ring
    J = [rx1, ry1]
    a = [[0.03, ry0], [rx1, ry0], J]
    b = [[0.03, cy + 0.02], [rx0, cy + 0.02], [rx0, ry1], J]
    if tail == 1: trunk = [J, [0.88, ry1], [0.88, 0.90], [0.66, 0.90]]
    else: trunk = [J, [rx1, 0.90], [0.90, 0.90], [0.90, 0.62]]
    A = [[round(u, 3), round(v, 3)] for u, v in a + trunk[1:]]
    B = [[round(u, 3), round(v, 3)] for u, v in b + trunk[1:]]
    sky = [rect(round(x0, 3), round(y0, 3), round(x1, 3), round(y1, 3), 'open sky: the well')]
    if extra: sky.append(rect(0.80, 0.0, 1.0, 0.30, 'open sky: the broken corner'))
    cands.append({'name': f'Cloud Deck sketch: well {wx}x{wy}, gap {gap}, tail {tail}, corner {extra}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [round(A[-1][0] - 0.07, 3), round(min(0.95, A[-1][1] + 0.03), 3)] if tail == 1 else [round(A[-1][0] - 0.07, 3), round(A[-1][1], 3)],
                  'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm1.json'), 'w'))
print(len(cands), 'candidates')
