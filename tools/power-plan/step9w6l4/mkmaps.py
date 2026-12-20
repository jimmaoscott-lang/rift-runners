# mkmaps.py: Storm Gantry sketch tries (m1.json). A steel gantry frame over open sky. Rift A top left, rift B top right.
# Each road runs in along the top, comes down to the cross beam in the middle, and BOTH roads walk the cross beam in
# opposite directions. Then each goes down its own leg to the Rift Anchor at the bottom middle, one from each side.
# Variants: where the legs stand (beam length), a jog in each leg, the sky holes (top middle, between the legs, corners).
import json, itertools
def rect(x0, y0, x1, y1, label): return {'points': [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'label': label}
cands = []
for leg, jog, top, mid, by in itertools.product([0.34, 0.38], [0, 1, 2], [0, 1], [0, 1], [0.40, 0.46]):
    L, R = leg, 1 - leg
    ay = 0.88
    a = [[0.03, 0.12], [L, 0.12], [L, by], [R, by]]
    b = [[0.97, 0.12], [R, 0.12], [R, by], [L, by]]
    if jog == 0:
        a += [[R, ay], [0.56, ay]]; b += [[L, ay], [0.44, ay]]
    elif jog == 1:   # each leg steps outward half way down, then back in along the bottom
        a += [[R, 0.64], [R + 0.16, 0.64], [R + 0.16, ay], [0.56, ay]]
        b += [[L, 0.64], [L - 0.0, 0.64], [L, ay], [0.44, ay]]
    else:            # the east leg steps out; the west leg steps in (the Locks bar corner stays clear)
        a += [[R, 0.62], [R + 0.18, 0.62], [R + 0.18, ay], [0.56, ay]]
        b += [[L, 0.66], [L + 0.10, 0.66], [L + 0.10, 0.78], [L, 0.78], [L, ay], [0.44, ay]]
    A = [[round(u, 3), round(v, 3)] for u, v in a]; B = [[round(u, 3), round(v, 3)] for u, v in b]
    B = [p for i, p in enumerate(B) if i == 0 or p != B[i - 1]]
    camp = [0.50, ay]; A.append(camp); B.append(camp)
    sky = [rect(0.0, 0.80, 0.30, 1.0, 'open sky: the low corner')]
    if top: sky.append(rect(0.44, 0.0, 0.56, by - 0.12, 'open sky: the top gap'))
    if mid: sky.append(rect(L + 0.07 + (0.10 if jog == 2 else 0), by + 0.10, R - 0.07, 0.76, 'open sky: the drop'))
    cands.append({'name': f'Storm Gantry sketch: leg {leg}, jog {jog}, top gap {top}, drop {mid}, beam {by}',
                  'pathUv': A, 'extraPathsUv': [B], 'riftUv': A[0], 'extraRiftsUv': [B[0]], 'campUv': camp,
                  'wardenUv': [0.50, 0.96], 'noBuildPolys': sky, 'bridgePolys': []})
json.dump(cands, open('m1.json', 'w')); print(len(cands), 'candidates')
