# mkmaps4.py: fourth round (m4.json). Round three's roads were too long (2,450 to 2,800 px) for one tower to cover a fair
# share. Here the rifts open at the top of the frame (entry 'top') or come in straight from the sides (entry 'side'),
# and the last road is shorter.
import json, itertools
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for entry, leg, by, fy, tail in itertools.product(['top', 'side'], [0.36, 0.40], [0.30, 0.36], [0.60, 0.66], [1, 3]):
    L, R = leg, 1 - leg
    if entry == 'top': a = [[L, 0.03]]; b = [[R, 0.03]]
    else: a = [[0.03, 0.14], [L, 0.14]]; b = [[0.97, 0.14], [R, 0.14]]
    a += [[L, by], [R, by], [R, fy], [0.50, fy]]; b += [[R, by], [L, by], [L, fy], [0.50, fy]]
    if tail == 1: trunk = [[0.50, 0.78], [0.82, 0.78], [0.82, 0.91], [0.60, 0.91]]
    else: trunk = [[0.50, 0.78], [0.74, 0.78], [0.74, 0.91], [0.56, 0.91]]
    A = [[round(u, 3), round(v, 3)] for u, v in a + trunk]; B = [[round(u, 3), round(v, 3)] for u, v in b + trunk]
    sky = [rect(0.0, 0.80, 0.30, 1.0, 'open sky: the low corner')]
    cands.append({'name': f'Storm Gantry sketch 4: entry {entry}, leg {leg}, beam {by}, foot {fy}, tail {tail}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [0.48, 0.96], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open('m4.json', 'w')); print(len(cands), 'candidates')
