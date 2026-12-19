# mkmaps.py: Hangar Nine sketch tries (m1.json). One wide hangar deck, mostly tower ground. Rift A is the west hangar door,
# rift B the east door. Each road runs in along the north wall, turns south and meets the other at the head of the runway;
# the runway (one long straight, on purpose: the Sonic Cannon's push needs room) runs south, then bends to the control
# tower (the Rift Anchor). Open launch shafts in the floor are open sky (no tower of any kind). No bridges.
# Variants: door height, where the roads join, runway length, tail bends, shaft layout.
import json, itertools, os
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for xin, jy, tail, shafts, off in itertools.product([0.26, 0.32], [0.40, 0.48], [1, 2], ['mouth', 'bends', 'both'], [0, 0.08]):
    ya, yb = 0.14, 0.14 + off
    a = [[0.03, ya], [xin, ya], [xin, jy], [0.50, jy]]
    b = [[0.97, yb], [1 - xin, yb], [1 - xin, jy], [0.50, jy]]
    if tail == 1: trunk = [[0.50, jy], [0.50, 0.80], [0.74, 0.80], [0.74, 0.92]]
    else: trunk = [[0.50, jy], [0.50, 0.74], [0.70, 0.74], [0.70, 0.90], [0.52, 0.90]]
    A = [[round(u, 3), round(v, 3)] for u, v in a + trunk[1:]]
    B = [[round(u, 3), round(v, 3)] for u, v in b + trunk[1:]]
    sky = []
    if shafts in ('mouth', 'both'): sky.append(rect(xin + 0.07, 0.0, 1 - xin - 0.07, jy - 0.10, 'open sky: hangar mouth'))
    if shafts in ('bends', 'both'):
        sky.append(rect(0.06, ya + 0.09, xin - 0.07, jy + 0.10, 'open sky: west launch shaft'))
        sky.append(rect(1 - xin + 0.07, yb + 0.09, 0.94, jy + 0.10, 'open sky: east launch shaft'))
    cands.append({'name': f'Hangar Nine sketch: turn at {xin}, join y {jy}, tail {tail}, shafts {shafts}, east door {off} lower',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': A[-1],
                  'wardenUv': [round(A[-1][0] + 0.07, 3), round(A[-1][1] + 0.02, 3)], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open(os.environ.get('OUT', 'm1.json'), 'w'))
print(len(cands), 'candidates')
