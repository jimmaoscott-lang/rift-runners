# mkmaps3.py: third round (m3.json). The legs come back together: each road walks the top of the frame, crosses the
# beam (the two roads in opposite directions), comes down the far leg, and the two meet at the foot of the frame. One
# road runs from there to the Rift Anchor. So the frame is a box both roads walk round, one each way.
import json, itertools
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for leg, by, fy, drop, tail in itertools.product([0.36, 0.40], [0.34, 0.40], [0.60, 0.66], [0, 1], [1, 2]):
    L, R = leg, 1 - leg
    a = [[0.03, 0.12], [0.20, 0.12], [0.20, 0.20], [L, 0.20], [L, by], [R, by], [R, fy], [0.50, fy]]
    b = [[0.97, 0.12], [0.80, 0.12], [0.80, 0.20], [R, 0.20], [R, by], [L, by], [L, fy], [0.50, fy]]
    if tail == 1: trunk = [[0.50, 0.78], [0.82, 0.78], [0.82, 0.91], [0.60, 0.91]]
    else: trunk = [[0.50, 0.76], [0.70, 0.76], [0.70, 0.84], [0.88, 0.84], [0.88, 0.93], [0.58, 0.93]]
    A = [[round(u, 3), round(v, 3)] for u, v in a + trunk]; B = [[round(u, 3), round(v, 3)] for u, v in b + trunk]
    sky = [rect(0.0, 0.80, 0.30, 1.0, 'open sky: the low corner')]
    if drop: sky.append(rect(L + 0.06, by + 0.09, R - 0.06, fy - 0.09, 'open sky: the drop'))
    cands.append({'name': f'Storm Gantry sketch 3: leg {leg}, beam {by}, foot {fy}, drop {drop}, tail {tail}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [0.50, 0.96], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open('m3.json', 'w')); print(len(cands), 'candidates')
